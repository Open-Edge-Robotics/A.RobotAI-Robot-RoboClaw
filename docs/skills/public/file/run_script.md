# run_script

**카테고리**: `File` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
작업 공간 스크립트 실행

## 📡 ROS 통신 인터페이스
- **스킬 전용 인터페이스**: 
  - `/bin/bash`
  - `/ros2_ws/agent_workspace`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'script_name': {'type': 'string'}, 'args': {'type': 'array', 'items': {'type': 'string'}}, 'timeout_sec': {'type': 'number'}}, 'required': ['script_name'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
