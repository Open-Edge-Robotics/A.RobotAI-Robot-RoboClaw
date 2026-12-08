# set_cloid_packing_pose

**카테고리**: `Motion` | **위험도**: `dangerous` | **백엔드**: `CLOiD`

## 📝 설명
포장용 최소 부피 boxing 자세 실행 요청(정지 상태, confirm 필요). 주행 전에는 prelude 스킬이 자동 수행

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
{'type': 'object', 'properties': {'confirm': {'type': 'boolean'}, 'timeout_sec': {'type': 'number', 'minimum': _MIN_TIMEOUT_SEC, 'maximum': _MAX_TIMEOUT_SEC}}, 'required': ['confirm'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
