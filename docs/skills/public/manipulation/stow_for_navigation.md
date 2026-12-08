# stow_for_navigation

**카테고리**: `Manipulation` | **위험도**: `action` | **백엔드**: `stretch`

## 📝 설명
주행 전 팔·그리퍼 안전 자세 구성

## 📡 ROS 통신 인터페이스
- **Topics**: 
  - `/camera/aligned_depth_to_color/camera_info`
  - `/camera/aligned_depth_to_color/image_raw`
  - `/camera/color/image_raw`
  - `/camera/depth/color/points`
  - `/gripper_camera/aligned_depth_to_color/camera_info`
  - `/gripper_camera/aligned_depth_to_color/image_raw`
  - `/gripper_camera/color/image_rect_raw`
  - `/gripper_camera/depth/color/points`
  - `/imu/data`
  - `/object_detector_node/detections`
  - `/odom`
  - `/scan`
  - `/stretch/cmd_vel`
- **백엔드 구현체 직접 참조**: 
  - `/home_the_robot`
  - `/joint_states`
  - `/stow_the_robot`
  - `/stretch_controller/follow_joint_trajectory`
  - `/switch_to_navigation_mode`
  - `/switch_to_position_mode`

## ⚙️ 상세 사양
- **입력 스키마**: 
```python
{'type': 'object', 'properties': {'stow_timeout_sec': {'type': 'number', 'default': 30.0}, 'mode_timeout_sec': {'type': 'number', 'default': 5.0}, 'switch_navigation': {'type': 'boolean', 'default': True}}, 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
