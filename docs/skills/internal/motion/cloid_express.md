# cloid_express

**카테고리**: `Motion` | **위험도**: `action` | **백엔드**: `CLOiD`

## 📝 설명
상황별 표현 모션 자동 재생(태스크당 1회, 주행 태스크·boxing 자세 직후 제외)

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
{'type': 'object', 'properties': {'situation': {'type': 'string', 'enum': list(SITUATION_MOTION_IDS)}}, 'required': ['situation'], 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
