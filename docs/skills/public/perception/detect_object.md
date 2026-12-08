# detect_object

**카테고리**: `Perception` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
카메라 객체 감지 상태 확인

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/camera/color/image_raw`
  - `/camera/color/image_raw/compressed`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'camera': {'type': 'string', 'enum': ['base', 'gripper']}, 'camera_source': {'type': 'string'}, 'camera_topic': {'type': 'string'}}, 'additionalProperties': True}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
