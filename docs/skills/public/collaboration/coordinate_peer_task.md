# coordinate_peer_task

**카테고리**: `Collaboration` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
동료에게 복합 작업을 순차 위임

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/execute_task`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'peer_name': {'type': 'string'}, 'instruction': {'type': 'string'}, 'timeout_sec': {'type': 'number'}, 'max_retries': {'type': 'integer', 'default': 1, 'minimum': 0, 'maximum': 2}, 'total_budget_sec': {'type': 'number', 'default': 600, 'minimum': 1, 'maximum': 1800}}, 'required': ['peer_name', 'instruction'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
