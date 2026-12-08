# explore

**카테고리**: `Autonomous` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
미탐사 영역 자율 탐험

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/map`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'exploration_radius': {'type': 'number', 'default': 5.0}, 'target_coverage': {'type': 'number', 'default': 80.0, 'minimum': 0.0, 'maximum': 100.0}, 'max_iterations': {'type': 'integer', 'default': 30}, 'map_topic': {'type': 'string', 'description': '맵 토픽입니다. 생략하거나 공백이면 로봇 설정을 사용합니다.'}}, 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
