# follow_waypoints

**카테고리**: `Navigation` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
여러 waypoint 순차 이동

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
{'type': 'object', 'properties': {'waypoints': {'type': 'array', 'description': '순서대로 이동할 위치 목록', 'items': {'type': 'object', 'properties': {'x': {'type': 'number'}, 'y': {'type': 'number'}, 'target_name': {'type': 'string'}, 'name': {'type': 'string'}}, 'oneOf': [{'required': ['x', 'y']}, {'required': ['target_name']}]}}, 'frame_id': {'type': 'string', 'default': 'map'}}, 'required': ['waypoints'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
