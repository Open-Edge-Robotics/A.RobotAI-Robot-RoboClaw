# scan_room

**카테고리**: `Perception` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
방을 360도 스캔하고 객체 등록

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/object_detector_node/detections`
  - `/scan`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'max_turn_deg': {'type': 'number'}, 'step_deg': {'type': 'number'}}, 'additionalProperties': True}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
