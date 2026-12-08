# monitor_detection

**카테고리**: `Perception` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
객체 감지 백그라운드 감시

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/object_detector_node/detections`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'target_object': {'type': 'string'}, 'min_score': {'type': 'number', 'default': 0.5}, 'alert_interval_sec': {'type': 'number', 'default': 30.0}, 'camera': {'type': 'string'}}, 'required': ['target_object'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
