# log_observation

**카테고리**: `System/RAG` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
위치·객체·장면 관찰 기록

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/object_detector_node/detections`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'observation': {'type': 'string'}, 'metadata': {'type': 'object'}}, 'additionalProperties': True}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
