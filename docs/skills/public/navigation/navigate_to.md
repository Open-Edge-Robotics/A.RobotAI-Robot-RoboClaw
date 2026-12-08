# navigate_to

**카테고리**: `Navigation` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
좌표 또는 장소명으로 목적지 이동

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
{'type': 'object', 'properties': {'target_name': {'type': 'string', 'description': '기억된 장소/객체명'}, 'x': {'type': 'number', 'description': 'map frame x(m)'}, 'y': {'type': 'number', 'description': 'map frame y(m)'}, 'frame_id': {'type': 'string', 'default': 'map'}, 'yaw': {'type': 'number', 'description': '목표 위치 도착 시 heading 각도(rad)'}, 'align_heading_first': {'type': 'boolean', 'default': False, 'description': '이동 전 목표 방향으로 먼저 제자리 회전을 완료할지 여부'}}, 'oneOf': [{'required': ['target_name']}, {'required': ['x', 'y']}], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
