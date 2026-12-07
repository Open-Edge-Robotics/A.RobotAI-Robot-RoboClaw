"""Adapters from FleetControl commands to existing Robo-Claw ROS clients."""

from __future__ import annotations

import json
import logging
import time
from dataclasses import dataclass, field
from typing import Any

logger = logging.getLogger(__name__)

# Preemptive stop skills (they bypass the agent task queue, see task_queue.PREEMPTIVE_SKILLS).
# A running long behavior is stopped by its own stop skill first.
_BEHAVIOR_STOPS = {
    "autonomous_act": "stop_autonomous",
    "patrol": "stop_patrol",
    "explore": "stop_explore",
    "monitor_detection": "stop_monitor",
}
# Generic stops tried for every cancel, when the robot has them: humanoid motion, then
# navigation / cmd_vel (``stop`` cancels the active Nav2 goal and rotation).
_GENERIC_STOPS = ("stop_cloid_motion", "stop")


@dataclass(slots=True)
class _ActiveCommand:
    task_id: str
    kind: str  # "task" | "skill"
    skill_name: str = ""
    goal_handle: Any = None
    cancel_requested: bool = False
    cancel_steps: list[dict[str, Any]] = field(default_factory=list)


class RoboClawCommandHandlers:
    def __init__(self, grpc_node, camera_node=None) -> None:
        self.grpc_node = grpc_node
        self.camera_node = camera_node
        self._active: dict[str, _ActiveCommand] = {}

    async def execute_task(
        self, instruction: str, timeout_sec: float, *, task_id: str = ""
    ) -> dict[str, Any]:
        active = self._begin(task_id, "task")

        def keep_goal(goal_handle) -> None:
            if active is not None:
                active.goal_handle = goal_handle

        try:
            result = await self.grpc_node.call_execute_task(
                instruction, timeout_sec=timeout_sec, on_goal=keep_goal
            )
        finally:
            self._end(task_id, active)
        if result is None:
            return self._finish(
                active, {"success": False, "message": "ExecuteTask returned no result"}
            )
        value = result.result if hasattr(result, "result") else result
        return self._finish(
            active,
            {
                "success": bool(getattr(value, "success", False)),
                "message": str(getattr(value, "result_message", "")),
            },
        )

    async def execute_skill(
        self, name: str, params: dict, timeout_sec: float, *, task_id: str = ""
    ) -> dict[str, Any]:
        active = self._begin(task_id, "skill", name)
        try:
            result = await self.grpc_node.call_execute_skill(name, params, timeout_sec)
        finally:
            self._end(task_id, active)
        if result is None:
            return self._finish(
                active, {"success": False, "message": "ExecuteSkill returned no result"}
            )
        value = getattr(result, "result", result)
        result_json = str(getattr(value, "result_json", "") or "")
        try:
            detail = json.loads(result_json) if result_json else {}
        except json.JSONDecodeError:
            detail = {"raw_result": result_json}
        return self._finish(
            active,
            {
                "success": int(getattr(value, "code", 1)) == 0,
                "message": str(getattr(value, "message", "")),
                "result": detail,
            },
        )

    async def list_skills(self) -> list[dict[str, Any]] | None:
        """Return the agent's registered skills, or None when the agent is not reachable."""
        response = await self.grpc_node.call_query_state()
        if response is None or not getattr(response, "success", False):
            return None
        try:
            state = json.loads(getattr(response, "state_json", "") or "")
        except json.JSONDecodeError:
            return None
        skills = state.get("skills") if isinstance(state, dict) else None
        if not isinstance(skills, list):
            return None
        return [item for item in skills if isinstance(item, dict)]

    async def emergency_stop(self, reason: str) -> dict[str, Any]:
        result = await self.execute_skill("stop", {}, 10.0)
        if reason:
            result.setdefault("reason", reason)
        return result

    async def request_snapshot(self) -> dict[str, Any]:
        if self.camera_node is None:
            return {"success": False, "message": "camera is unavailable"}
        image, image_format, timestamp = self.camera_node.get_latest_image(1)
        return {
            "success": bool(image),
            "message": "snapshot captured" if image else "snapshot unavailable",
            "image_base64": image or "",
            "image_format": image_format or "image/jpeg",
            "timestamp_ms": int((timestamp or time.time()) * 1000),
        }

    async def cancel_task(self, task_id: str) -> dict[str, Any]:
        """Stop the command running ``task_id`` (Maestro behavior-tree halt).

        ``ExecuteTask`` goals are cancelled through the action; ``ExecuteSkill`` is a ROS
        service and cannot be cancelled, so the robot's preemptive stop skills stop the
        motion instead and the running skill ends on its own. The cancel reply says
        whether any step took effect; the cancelled command itself then reports
        ``error_code=CANCELLED``.
        """
        active = self._active.get(task_id)
        if active is None:
            return {
                "success": False,
                "message": f"no running command for task {task_id}",
                "error_code": "TASK_NOT_RUNNING",
            }
        steps: list[dict[str, Any]] = []
        if active.kind == "task" and active.goal_handle is not None:
            accepted = bool(await self.grpc_node.cancel_execute_task_goal(active.goal_handle))
            steps.append({"step": "cancel_execute_task_goal", "success": accepted})
        for skill in await self._stop_skills_for(active):
            outcome = await self.execute_skill(skill, {}, 10.0)
            steps.append(
                {"step": skill, "success": outcome["success"], "message": outcome["message"]}
            )
        effective = any(step["success"] for step in steps)
        active.cancel_requested = active.cancel_requested or effective
        active.cancel_steps = steps
        logger.info("FleetControl cancel task=%s effective=%s steps=%s", task_id, effective, steps)
        return {
            "success": effective,
            "message": (
                f"cancel requested for task {task_id}"
                if effective
                else f"could not stop task {task_id}"
            ),
            "error_code": "" if effective else "CANCEL_FAILED",
            "steps": steps,
        }

    # ----------------------------------------------------------------- helpers
    def _begin(self, task_id: str, kind: str, skill_name: str = "") -> _ActiveCommand | None:
        if not task_id:
            return None
        active = _ActiveCommand(task_id=task_id, kind=kind, skill_name=skill_name)
        self._active[task_id] = active
        return active

    def _end(self, task_id: str, active: _ActiveCommand | None) -> None:
        if active is not None and self._active.get(task_id) is active:
            del self._active[task_id]

    @staticmethod
    def _finish(active: _ActiveCommand | None, result: dict[str, Any]) -> dict[str, Any]:
        if active is not None and active.cancel_requested and not result.get("success"):
            result["error_code"] = "CANCELLED"
            result.setdefault("message", "cancelled by Maestro")
        return result

    async def _stop_skills_for(self, active: _ActiveCommand) -> list[str]:
        wanted = (
            [_BEHAVIOR_STOPS[active.skill_name]] if active.skill_name in _BEHAVIOR_STOPS else []
        )
        wanted += list(_GENERIC_STOPS)
        available = await self.list_skills()
        if available is None:
            # Agent state unknown: try the behavior stop and the generic navigation stop.
            return [name for name in wanted if name != "stop_cloid_motion"]
        names = {str(item.get("name", "")) for item in available}
        return [name for name in wanted if name in names]
