# self_localize

**카테고리**: `Navigation` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
AMCL 글로벌 위치 재탐색

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/amcl_pose`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'max_attempts': {'type': 'integer'}, 'xy_std_threshold': {'type': 'number'}, 'yaw_std_threshold': {'type': 'number'}, 'forward_step': {'type': 'number'}}, 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
