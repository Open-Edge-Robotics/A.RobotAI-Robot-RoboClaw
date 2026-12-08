# tidy_home

**카테고리**: `Autonomous` | **위험도**: `action` | **백엔드**: `공통`

## 📝 설명
각 장소 4방향 관찰 후 폐기물·수건·쿠션·명확한 빨래 후보 확인, 유형별 승인 목적지 검증, 동료 단발 위임·CLOi 폐기물 시연. Maestro 관제 중(`RC_PEER_HANDOFF_MODE=report`, MAESTRO_IP 설정 시 기본)에는 동료를 직접 부르지 않고 정리를 마친 뒤 peer_requests로 보고(wait_for_completion 기본 true). 집 범위 순회 목록은 같은 위치(0.75m 이내)·로봇 라벨 중복 장소를 한 번만 포함하고 `현재 위치`·`여기` 같은 위치 지시어는 제외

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
{'type': 'object', 'properties': {'scope': {'type': 'string', 'enum': ['room', 'home'], 'default': 'home', 'description': 'room은 target_location 한 곳, home은 기억된 장소를 한 차례씩 순회합니다.'}, 'target_location': {'type': 'string', 'maxLength': 80}, 'max_places': {'type': 'integer', 'default': 0, 'minimum': 0, 'description': '0이면 시맨틱 맵에 저장된 모든 장소를 한 번씩 확인합니다. 값을 주면 그 수만큼만 확인합니다.'}, 'wait_for_completion': {'type': 'boolean', 'description': 'true면 정리를 끝까지 마친 뒤 장소별 결과와 peer_requests를 반환합니다. 생략하면 Maestro 관제 중에는 true, 아니면 false(시작 즉시 반환).'}}, 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
