# face_direction

**카테고리**: `Navigation` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
절대 방향·장소·좌표를 바라보기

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
{'type': 'object', 'properties': {'yaw_deg': {'type': 'number', 'description': '절대 yaw(도)'}, 'yaw_rad': {'type': 'number', 'description': '절대 yaw(라디안)'}, 'direction': {'type': 'string', 'enum': ['north', 'east', 'south', 'west', '북쪽', '동쪽', '남쪽', '서쪽']}, 'target_name': {'type': 'string', 'description': '기억된 장소명'}, 'x': {'type': 'number'}, 'y': {'type': 'number'}}, 'oneOf': [{'required': ['yaw_deg']}, {'required': ['yaw_rad']}, {'required': ['direction']}, {'required': ['target_name']}, {'required': ['x', 'y']}], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
