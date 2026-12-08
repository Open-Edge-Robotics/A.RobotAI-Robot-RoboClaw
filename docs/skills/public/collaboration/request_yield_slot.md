# request_yield_slot

**카테고리**: `Collaboration` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
동료에게 목표 지점 자리 양보 요청(수락 시 동료가 실제로 비켜섬)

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
{'type': 'object', 'properties': {'target_place': {'type': 'string'}, 'peer_name': {'type': 'string'}, 'radius_m': {'type': 'number', 'minimum': 0.1, 'maximum': 2.0}, 'max_attempts': {'type': 'integer', 'minimum': 1, 'maximum': 3}}, 'required': ['target_place'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
