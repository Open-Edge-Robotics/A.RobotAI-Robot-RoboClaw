# cleanup_demo

**카테고리**: `Collaboration` | **위험도**: `dangerous` | **백엔드**: `CLOi(allowlist 필요)`

## 📝 설명
기본 경로 플래그는 true; 검토된 모션 ID가 없으면 미등록. 기억 장소 이동·재관찰 후 실행 요청. 설정 시 모션 요청 직후 TCP/UDP cue 1회 전송

## 📡 ROS 통신 인터페이스
- **Core 시스템 인터페이스 (C++)**: 
  - `/cmd_vel`
  - `/default_topic`
  - `/imu/data`
  - `/joint_states`
  - `/scan`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'target_location': {'type': 'string', 'minLength': 1, 'maxLength': 80}, 'target_object': {'type': 'string', 'minLength': 1, 'maxLength': 120}, 'scene_summary': {'type': 'string', 'maxLength': 800}, 'request_id': {'type': 'string', 'maxLength': 80}}, 'required': ['request_id', 'target_location', 'target_object', 'scene_summary'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
