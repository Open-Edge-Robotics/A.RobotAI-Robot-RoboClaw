# grasp

**카테고리**: `Manipulation` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
pose 또는 물체명 기반 접근·파지·후퇴

## 📡 ROS 통신 인터페이스
- **Core 시스템 인터페이스 (C++)**: 
  - `/cmd_vel`
  - `/default_topic`
  - `/imu/data`
  - `/joint_states`
  - `/scan`
이 스킬은 플랫폼 공통 스킬이며, 필요 시 Core C++ 인터페이스를 통해 동작합니다.

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'object_name': {'type': 'string', 'description': '메모리에 저장된 물체명'}, 'target_pose': {'type': 'object', 'description': 'pose 목표(frame_id, position, orientation)'}, 'x': {'type': 'number'}, 'y': {'type': 'number'}, 'z': {'type': 'number'}, 'frame_id': {'type': 'string', 'default': 'base_link'}, 'approach_distance_m': {'type': 'number'}, 'retreat_distance_m': {'type': 'number'}, 'require_gripper_confirmation': {'type': 'boolean', 'default': True}, 'require_ready': {'type': 'boolean', 'default': True}, 'max_grasp_retries': {'type': 'integer', 'default': 1}}, 'oneOf': [{'required': ['object_name']}, {'required': ['target_pose']}, {'required': ['x', 'y', 'z']}], 'additionalProperties': True}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
