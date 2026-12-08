# delegate_task

**카테고리**: `Collaboration` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
같은 ROS 네트워크 에이전트에 작업 위임

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/execute_task`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'agent_id': {'type': 'string'}, 'instruction': {'type': 'string'}, 'timeout_sec': {'type': 'number', 'minimum': 10.0, 'maximum': 240.0}}, 'required': ['agent_id', 'instruction'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
