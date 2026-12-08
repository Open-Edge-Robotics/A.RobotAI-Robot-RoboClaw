# rag_delete

**카테고리**: `System/RAG` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
지식 항목 삭제

## 📡 ROS 통신 인터페이스
- **Core 시스템 인터페이스 (C++)**: 
  - `/cmd_vel`
  - `/default_topic`
  - `/imu/data`
  - `/joint_states`
  - `/scan`
이 스킬은 플랫폼 공통 스킬이며, 필요 시 Core C++ 인터페이스를 통해 동작합니다.

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'record_id': {'type': 'string'}, 'source_path': {'type': 'string'}, 'text_exact': {'type': 'string'}}, 'oneOf': [{'required': ['record_id']}, {'required': ['source_path']}, {'required': ['text_exact']}], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
