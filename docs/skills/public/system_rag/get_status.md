# get_status

**카테고리**: `System/RAG` | **위험도**: `read` | **백엔드**: `공통`

## 📝 설명
배터리·pose·텔레메트리 조회

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/battery_state`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'include_image': {'type': 'boolean', 'default': False, 'description': '실시간 카메라 이미지 포함 여부 (VLM 분석용). 기본값은 false입니다.'}, 'camera_topic': {'type': 'string', 'description': '카메라 ROS 토픽명 (선택)'}}, 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
