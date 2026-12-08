# mark_virtual_obstacle

**카테고리**: `Navigation` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
가상 장애물 등록

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/scan`
  - `/virtual_obstacle`
  - `/virtual_obstacles_cloud`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'target_object': {'type': 'string'}, 'x': {'type': 'number'}, 'y': {'type': 'number'}, 'estimated_distance_m': {'type': 'number'}, 'obstacle_radius_m': {'type': 'number', 'default': 0.5}, 'h_fov_deg': {'type': 'number', 'default': 60.0}, 'publish_topic': {'type': 'string'}}, 'required': ['target_object'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
