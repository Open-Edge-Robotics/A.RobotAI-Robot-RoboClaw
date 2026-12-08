# find_reachable_places

**카테고리**: `Map` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
도달 가능한 개방 공간 후보 계산

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/map`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'map_topic': {'type': 'string', 'description': '맵 토픽입니다. 생략하거나 공백이면 로봇 설정을 사용합니다.'}, 'max_places': {'type': 'integer', 'default': 5}, 'min_openness_m': {'type': 'number', 'default': 0.3}, 'min_separation_m': {'type': 'number', 'default': 1.5}, 'max_openness_m': {'type': 'number', 'default': 3.0}}, 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
