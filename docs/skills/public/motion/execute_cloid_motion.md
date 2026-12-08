# execute_cloid_motion

**카테고리**: `Motion` | **위험도**: `dangerous` | **백엔드**: `CLOiD`

## 📝 설명
확인된 CLOi 모션 실행(선행 동작은 확인된 요청에서 10초 간격으로 순차 요청)

## 📡 ROS 통신 인터페이스
- **Topics**: 
  - `/camera_front/camera_front/depth/image_rect_raw`
  - `/chest_imu_broadcaster/imu`
  - `/cmd_vel`
  - `/lio/grid_map`
  - `/odom`
  - `/rgb_cam_head_front_left/image_raw/compressed`
  - `/scan`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'motion_name': {'type': 'string', 'description': '목록에 표시된 정확한 이름'}, 'motion_id': {'type': 'integer', 'minimum': 1}, 'confirm': {'type': 'boolean'}, 'connection_timeout_sec': {'type': 'number', 'minimum': _MIN_CONNECTION_TIMEOUT_SEC, 'maximum': _MAX_CONNECTION_TIMEOUT_SEC}}, 'required': ['motion_name', 'confirm'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
