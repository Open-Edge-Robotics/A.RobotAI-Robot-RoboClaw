# get_distance

**카테고리**: `Perception` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
방향별 라이다 거리 조회

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/scan`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'direction': {'type': 'string', 'enum': ['front', 'left', 'right', 'back']}}, 'required': ['direction'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
