# set_initial_pose

**카테고리**: `Navigation` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
AMCL 초기 위치 지정(좌표·기억된 장소명·마지막 위치)

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/initialpose`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'target_name': {'type': 'string', 'description': "기억된 장소명(예: '안방', '거실') 또는 '마지막 위치'"}, 'x': {'type': 'number', 'description': 'map frame x(m)'}, 'y': {'type': 'number', 'description': 'map frame y(m)'}, 'yaw': {'type': 'number', 'description': '라디안(선택, 미지정 시 0.0)'}}, 'anyOf': [{'required': ['target_name']}, {'required': ['x', 'y']}], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
