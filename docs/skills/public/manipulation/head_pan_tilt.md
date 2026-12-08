# head_pan_tilt

**카테고리**: `Manipulation` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
헤드 카메라 pan/tilt 제어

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
{'type': 'object', 'properties': {'pan': {'type': 'number'}, 'tilt': {'type': 'number'}, 'pose_name': {'type': 'string'}, 'pan_deg': {'type': 'number'}, 'tilt_deg': {'type': 'number'}}, 'oneOf': [{'required': ['pose_name']}, {'required': ['pan', 'tilt']}, {'required': ['pan_deg', 'tilt_deg']}], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
