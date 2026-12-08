# call_peer_robot

**카테고리**: `Collaboration` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
원격 동료 로봇에 작업 요청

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
{'type': 'object', 'properties': {'peer_name': {'type': 'string'}, 'instruction': {'type': 'string'}, 'file_path': {'type': 'string'}, 'wait_for_result': {'type': 'boolean', 'default': True}, 'timeout_sec': {'type': 'number', 'minimum': 10.0, 'maximum': 240.0}}, 'required': ['peer_name'], 'anyOf': [{'required': ['instruction']}, {'required': ['file_path']}], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
