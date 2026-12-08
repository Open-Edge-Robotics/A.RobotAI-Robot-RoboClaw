# find_object

**카테고리**: `Perception` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
특정 물체 탐지 및 위치 추정

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/scan`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'target_object': {'type': 'string'}, 'selection': {'type': 'string', 'enum': ['score', 'nearest'], 'default': 'score'}, 'camera': {'type': 'string', 'enum': ['base', 'gripper']}, 'camera_source': {'type': 'string'}, 'timeout_sec': {'type': 'number'}, 'h_fov_deg': {'type': 'number'}, 'image_width': {'type': 'number'}, 'min_score': {'type': 'number'}, 'register_to_map': {'type': 'boolean'}, 'lidar_topic': {'type': 'string'}}, 'required': ['target_object'], 'additionalProperties': True}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
