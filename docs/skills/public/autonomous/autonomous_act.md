# autonomous_act

**카테고리**: `Autonomous` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
기억된 장소 한 바퀴 순찰 후 자동 종료·제자리 관찰(프론티어 탐험 미수행)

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
{'type': 'object', 'properties': {'mode': {'type': 'string', 'enum': ['patrol', 'goal'], 'default': 'patrol'}, 'goal': {'type': 'string'}, 'min_battery_pct': {'type': 'number', 'default': 20.0}, 'allow_unknown_battery': {'type': 'boolean', 'default': True}, 'check_only_battery': {'type': 'boolean', 'default': True}, 'min_coverage_pct': {'type': 'number', 'default': 40.0, 'deprecated': True, 'description': '호환성 전용이며 자율 순찰에서 사용하지 않습니다.'}, 'exploration_radius': {'type': 'number', 'default': 3.0, 'deprecated': True, 'description': '호환성 전용이며 자율 순찰에서 사용하지 않습니다.'}, 'cycle_interval_sec': {'type': 'number', 'default': 3.0}, 'max_cycles': {'type': 'integer', 'default': 0}, 'has_map': {'type': ['boolean', 'null'], 'default': None, 'deprecated': True, 'description': '호환성 전용이며 자율 순찰에서 사용하지 않습니다.'}}, 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
