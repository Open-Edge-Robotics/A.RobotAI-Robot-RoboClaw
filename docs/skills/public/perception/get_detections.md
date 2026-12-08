# get_detections

**카테고리**: `Perception` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
최신 ONNX 탐지 결과 조회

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
{'type': 'object', 'properties': {'detections_topic': {'type': 'string'}, 'timeout_sec': {'type': 'number', 'default': 5.0}, 'camera': {'type': 'string', 'enum': ['base', 'gripper']}, 'camera_source': {'type': 'string'}}, 'additionalProperties': True}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
