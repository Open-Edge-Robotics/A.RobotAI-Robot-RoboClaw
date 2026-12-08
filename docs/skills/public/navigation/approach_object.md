# approach_object

**카테고리**: `Navigation` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
카메라 물체를 지정 거리까지 접근

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/scan`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'target_object': {'type': 'string', 'description': '접근할 객체명'}, 'stop_distance_m': {'type': 'number', 'default': 0.5}, 'h_fov_deg': {'type': 'number', 'default': 60.0}, 'use_depth': {'type': 'boolean', 'default': True}, 'depth_topic': {'type': 'string'}, 'camera_info_topic': {'type': 'string'}, 'depth_window_px': {'type': 'integer', 'default': 5}}, 'required': ['target_object'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
