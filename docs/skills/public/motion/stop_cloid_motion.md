# stop_cloid_motion

**카테고리**: `Motion` | **위험도**: `dangerous` | **백엔드**: `CLOiD`

## 📝 설명
확인된 CLOi 모션 정지 요청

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
{'type': 'object', 'properties': {'confirm': {'type': 'boolean'}, 'connection_timeout_sec': {'type': 'number', 'minimum': _MIN_CONNECTION_TIMEOUT_SEC, 'maximum': _MAX_CONNECTION_TIMEOUT_SEC}}, 'required': ['confirm'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
