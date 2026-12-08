# adaptive_pick_object

**카테고리**: `Manipulation` | **위험도**: `action` | **백엔드**: `stretch`

## 📝 설명
물체 탐색부터 정렬·파지·복귀까지 수행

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
{'type': 'object', 'properties': {'target_object': {'type': 'string', 'default': 'cup'}, 'max_attempts': {'type': 'integer', 'default': 1, 'minimum': 1}, 'skip_search': {'type': 'boolean', 'default': False}, 'use_head_assist': {'type': 'boolean', 'default': True}, 'use_fixed_pattern_grasp': {'type': 'boolean', 'default': True}, 'restore_head_after': {'type': 'boolean', 'default': True}, 'return_to_start_on_fail': {'type': 'boolean', 'default': False}, 'approach_target_distance_m': {'type': 'number', 'default': 0.42, 'minimum': 0.25}}, 'required': ['target_object'], 'additionalProperties': True}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
