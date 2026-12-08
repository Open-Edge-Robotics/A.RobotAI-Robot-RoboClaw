# cloid_navigation_pose

**카테고리**: `Motion` | **위험도**: `dangerous` | **백엔드**: `CLOiD`

## 📝 설명
주행 전 boxing 자세 prelude(게이트가 베이스 이동 직전 자동 삽입, confirm 없음, cloid_navigation_pose_enabled 필요)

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
{'type': 'object', 'properties': {'timeout_sec': {'type': 'number', 'minimum': 5.0, 'maximum': 180.0}}, 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
