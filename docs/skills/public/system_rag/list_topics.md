# list_topics

**카테고리**: `System/RAG` | **위험도**: `read` | **백엔드**: `공통`

## 📝 설명
ROS 그래프 토픽 목록·메시지 타입 조회 (전체 또는 카메라 범주 필터)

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
{'type': 'object', 'properties': {'timeout_sec': {'type': 'number', 'default': 3.0}, 'include_hidden': {'type': 'boolean', 'default': False}, 'category': {'type': 'string', 'enum': ['all', 'camera'], 'default': 'all'}}, 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
