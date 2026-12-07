"""FleetControl CancelTask on the robot side.

Maestro halts a running behavior-tree Action and sends ``CancelTaskCommand``. The robot
cancels the ExecuteTask goal (natural-language tasks) and runs the preemptive stop skills
it has (``ExecuteSkill`` is a ROS service and cannot be cancelled itself). The cancelled
command then reports ``error_code=CANCELLED`` so Maestro records the task as CANCELLED.
"""

import asyncio
import json
from pathlib import Path

from robo_claw_grpc.fleet_connector.client import FleetConnector
from robo_claw_grpc.fleet_connector.config import FleetConnectorConfig
from robo_claw_grpc.fleet_connector.handlers import RoboClawCommandHandlers

from robo_claw_grpc import fleet_control_pb2 as pb2


class _Obj:
    def __init__(self, **values):
        self.__dict__.update(values)


def skill_response(code, message):
    return _Obj(result=_Obj(code=code, message=message, result_json=""))


class FakeAgentNode:
    """Stands in for RoboClawGrpcNode; work blocks until a stop skill or a goal cancel."""

    def __init__(self, skills=("stop",), *, stop_works=True, goal_cancel_works=True):
        self.release = asyncio.Event()
        self.skill_calls = []
        self.goal = object()
        self.cancelled_goals = []
        self.skills = skills
        self.stop_works = stop_works
        self.goal_cancel_works = goal_cancel_works

    async def call_execute_skill(self, name, params, timeout_sec=30.0):
        self.skill_calls.append(name)
        if name.startswith("stop"):
            if not self.stop_works:
                return skill_response(1, f"{name} failed")
            self.release.set()
            return skill_response(0, f"{name} ok")
        await self.release.wait()
        return skill_response(1, "Nav2 goal canceled")

    async def call_execute_task(
        self, instruction, context_json="", timeout_sec=300.0, on_goal=None
    ):
        if on_goal is not None:
            on_goal(self.goal)
        await self.release.wait()
        return _Obj(result=_Obj(success=False, result_message="요청이 취소되었습니다."))

    async def cancel_execute_task_goal(self, goal_handle, timeout_sec=5.0):
        self.cancelled_goals.append(goal_handle)
        if self.goal_cancel_works:
            self.release.set()
        return self.goal_cancel_works

    async def call_query_state(self, timeout_sec=5.0):
        if self.skills is None:
            return None
        state = {"skills": [{"name": name} for name in self.skills]}
        return _Obj(success=True, state_json=json.dumps(state))


async def _started(job):
    for _ in range(5):
        await asyncio.sleep(0)
    assert not job.done()


def test_cancel_running_skill_runs_stop_and_reports_cancelled():
    async def scenario():
        node = FakeAgentNode()
        handlers = RoboClawCommandHandlers(node)
        job = asyncio.create_task(
            handlers.execute_skill("navigate_to", {"target_name": "거실"}, 30, task_id="t1")
        )
        await _started(job)

        reply = await handlers.cancel_task("t1")
        final = await job
        return node, reply, final

    node, reply, final = asyncio.run(scenario())

    assert reply["success"] is True
    assert reply["error_code"] == ""
    assert "stop" in node.skill_calls
    assert final["success"] is False
    assert final["error_code"] == "CANCELLED"


def test_cancel_running_task_cancels_the_action_goal_and_stops_motion():
    async def scenario():
        node = FakeAgentNode()
        handlers = RoboClawCommandHandlers(node)
        job = asyncio.create_task(handlers.execute_task("거실 정리해", 60, task_id="t2"))
        await _started(job)

        reply = await handlers.cancel_task("t2")
        final = await job
        return node, reply, final

    node, reply, final = asyncio.run(scenario())

    assert node.cancelled_goals == [node.goal]
    assert "stop" in node.skill_calls
    assert reply["success"] is True
    assert final["error_code"] == "CANCELLED"


def test_cancel_uses_the_stop_skills_the_robot_actually_has():
    async def scenario(skills, running):
        node = FakeAgentNode(skills=skills)
        handlers = RoboClawCommandHandlers(node)
        job = asyncio.create_task(handlers.execute_skill(running, {}, 30, task_id="t3"))
        await _started(job)
        await handlers.cancel_task("t3")
        await job
        return [name for name in node.skill_calls if name.startswith("stop")]

    # A humanoid without Nav2 stop: only its motion stop is used.
    assert asyncio.run(scenario(("stop_cloid_motion",), "cleanup_demo")) == ["stop_cloid_motion"]
    # A long-running behavior uses its own stop skill first.
    assert asyncio.run(scenario(("stop", "stop_patrol"), "patrol")) == ["stop_patrol", "stop"]
    # Unknown skill list (agent not answering): fall back to the generic stop.
    assert asyncio.run(scenario(None, "navigate_to")) == ["stop"]


def test_cancel_without_a_running_command_reports_task_not_running():
    handlers = RoboClawCommandHandlers(FakeAgentNode())

    reply = asyncio.run(handlers.cancel_task("ghost"))

    assert reply["success"] is False
    assert reply["error_code"] == "TASK_NOT_RUNNING"


def test_finished_command_is_no_longer_cancellable():
    async def scenario():
        node = FakeAgentNode()
        node.release.set()
        handlers = RoboClawCommandHandlers(node)
        await handlers.execute_skill("navigate_to", {}, 30, task_id="t4")
        return await handlers.cancel_task("t4")

    assert asyncio.run(scenario())["error_code"] == "TASK_NOT_RUNNING"


def test_failed_cancel_is_reported_and_the_result_is_not_relabelled():
    async def scenario():
        node = FakeAgentNode(stop_works=False)
        handlers = RoboClawCommandHandlers(node)
        job = asyncio.create_task(handlers.execute_skill("navigate_to", {}, 30, task_id="t5"))
        await _started(job)

        reply = await handlers.cancel_task("t5")
        node.release.set()  # the skill finishes on its own
        final = await job
        return reply, final

    reply, final = asyncio.run(scenario())

    assert reply["success"] is False
    assert reply["error_code"] == "CANCEL_FAILED"
    assert final.get("error_code", "") != "CANCELLED"


def _config(tmp_path: Path):
    return FleetConnectorConfig(
        maestro_ip="127.0.0.1",
        robot_port=50053,
        robot_id="robot-1",
        maestro_enabled=True,
        journal_path=str(tmp_path / "commands.db"),
    )


def test_connector_routes_cancel_to_the_running_command(tmp_path):
    async def scenario():
        node = FakeAgentNode()
        connector = FleetConnector(_config(tmp_path), RoboClawCommandHandlers(node), [], dict)
        skill = pb2.MaestroToRobot(
            protocol_version="1",
            command_id="command-1",
            execute_skill=pb2.ExecuteSkillCommand(
                task_id="task-1",
                idempotency_key="key-1",
                skill_name="navigate_to",
                params_json="{}",
                deadline_ms=9999999999999,
            ),
        )
        cancel = pb2.MaestroToRobot(
            protocol_version="1",
            command_id="command-2",
            cancel_task=pb2.CancelTaskCommand(task_id="task-1"),
        )
        running = asyncio.create_task(connector._handle_command(skill))
        await _started(running)
        await connector._handle_command(cancel)
        await running

        updates = []
        while not connector._outbound.empty():
            message = connector._outbound.get_nowait()
            if message.WhichOneof("payload") == "task_update":
                updates.append(message.task_update)
        connector.journal.close()
        return {update.command_id: update for update in updates}

    updates = asyncio.run(scenario())

    assert updates["command-2"].status == "SUCCEEDED"
    assert updates["command-1"].status == "FAILED"
    assert updates["command-1"].error_code == "CANCELLED"
