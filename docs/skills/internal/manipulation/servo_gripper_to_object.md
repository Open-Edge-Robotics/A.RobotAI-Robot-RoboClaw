# servo_gripper_to_object

**카테고리**: `Manipulation` | **위험도**: `action` | **백엔드**: `stretch`

## 📝 설명
그리퍼를 목표 물체에 미세 정렬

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
{'type': 'object', 'properties': {'target_object': {'type': 'string'}, 'max_steps': {'type': 'integer'}, 'center_tolerance_px': {'type': 'number'}, 'lift_tolerance_px': {'type': 'number'}, 'target_depth_m': {'type': 'number'}, 'use_head_assist': {'type': 'boolean', 'default': True}, 'allow_servo_base_rotation': {'type': 'boolean', 'default': False}}, 'required': ['target_object'], 'additionalProperties': True}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
