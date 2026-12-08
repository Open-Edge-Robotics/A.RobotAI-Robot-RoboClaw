# rag_add

**카테고리**: `System/RAG` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
지식 항목 추가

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
{'type': 'object', 'properties': {'text': {'type': 'string', 'description': '저장할 지식 또는 관찰 내용'}, 'metadata': {'type': 'object', 'description': "선택 메타데이터. 장소 기억은 {type:'location', location_name:'안방', x:1.2, y:3.4} 형식으로 전달"}}, 'required': ['text'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
