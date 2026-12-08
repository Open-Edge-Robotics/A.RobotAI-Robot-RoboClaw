# patrol

**카테고리**: `Navigation` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
지정 장소 반복 순찰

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
{'type': 'object', 'properties': {'waypoints': {'type': 'array', 'items': {'type': 'string'}}, 'rounds': {'type': 'integer', 'default': 1, 'minimum': 0, 'description': '0=무제한'}}, 'required': ['waypoints'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
