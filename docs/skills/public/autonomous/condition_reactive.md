# condition_reactive

**카테고리**: `Autonomous` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
조건 감지 시 foreground 중단 및 후속 체인 실행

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
{'type': 'object', 'properties': {'foreground_task': {'type': 'string', 'enum': ['navigate', 'explore']}, 'foreground_params': {'type': 'object'}, 'trigger_object': {'type': 'string'}, 'on_trigger_skills': {'type': 'array', 'items': {'type': 'object'}}, 'min_score': {'type': 'number', 'default': 0.5, 'minimum': 0.0, 'maximum': 1.0}}, 'required': ['foreground_task', 'foreground_params', 'trigger_object', 'on_trigger_skills'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
