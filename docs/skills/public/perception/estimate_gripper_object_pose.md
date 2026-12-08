# estimate_gripper_object_pose

**카테고리**: `Perception` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
그리퍼 물체 3D pose 추정 및 저장

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/gripper_object_detector_node/detections`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'target_object': {'type': 'string'}, 'timeout_sec': {'type': 'number'}}, 'required': ['target_object'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
