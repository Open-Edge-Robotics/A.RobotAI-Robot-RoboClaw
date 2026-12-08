# align_right_arm_to_front

**카테고리**: `Manipulation` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
오른쪽 팔 작업축을 목표 방향에 정렬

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
{'type': 'object', 'properties': {'angle_deg': {'type': 'number', 'default': 90.0}, 'target_pose': {'type': 'object'}, 'object_name': {'type': 'string'}, 'x': {'type': 'number'}, 'y': {'type': 'number'}, 'z': {'type': 'number'}}, 'additionalProperties': True}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
