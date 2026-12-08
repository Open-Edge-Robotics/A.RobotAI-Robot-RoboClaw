# autonomous_cooperate

**카테고리**: `Collaboration` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
동료 로봇과 지속적 자연어 협동

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/battery_state`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'goal': {'type': 'string', 'default': ''}, 'cycle_interval_sec': {'type': 'number', 'default': 5.0}, 'proactive_interval_sec': {'type': 'number', 'default': 30.0}, 'max_cycles': {'type': 'integer', 'default': 0}, 'allow_remote_task_execution': {'type': 'boolean', 'default': False}, 'remote_allowed_skills': {'type': 'array', 'items': {'type': 'string'}, 'default': ['analyze_scene', 'scan_room', 'describe_surroundings', 'detect_object', 'navigate_to', 'adaptive_pick_object', 'grasp', 'place', 'open_gripper', 'close_gripper']}, 'peer_worker_count': {'type': 'integer', 'default': 2}}, 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
