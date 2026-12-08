# describe_surroundings

**카테고리**: `Perception` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
센서/VLM 주변 설명, 선택적 4방향 회전 관찰 및 시작 방향 복귀 요청

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/object_detector_node/detections`
  - `/scan`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'use_vlm': {'type': 'boolean', 'default': True}, 'min_score': {'type': 'number', 'default': 0.4}, 'capture_4way': {'type': 'boolean', 'default': False}, 'observation_prompt': {'type': 'string', 'maxLength': 1200, 'description': '4방향 이미지별 분석에 사용할 관찰 지침입니다.'}, 'return_to_start': {'type': 'boolean', 'default': False, 'description': '4방향 관찰 후 시작 방향으로 복귀합니다.'}}, 'additionalProperties': True}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
