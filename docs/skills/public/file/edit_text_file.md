# edit_text_file

**카테고리**: `File` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
텍스트 파일 부분 수정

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
{'type': 'object', 'properties': {'file_path': {'type': 'string'}, 'target_content': {'type': 'string'}, 'replacement_content': {'type': 'string'}, 'allow_multiple': {'type': 'boolean', 'default': False}}, 'required': ['file_path', 'target_content', 'replacement_content'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
