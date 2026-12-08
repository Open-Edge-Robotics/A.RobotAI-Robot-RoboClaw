# list_cloid_motions

**카테고리**: `Motion` | **위험도**: `read` | **백엔드**: `CLOiD`

## 📝 설명
CLOi ScenarioManager 모션 카탈로그 조회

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
{'type': 'object', 'properties': {'timeout_sec': {'type': 'number', 'minimum': 0.1, 'maximum': 10.0}, 'intent_id': {'type': 'string'}, 'search': {'type': 'string', 'maxLength': 80}}, 'additionalProperties': False}
```

## ⚠️ 주의사항 및 팁
내용 없음

## 🔗 관련 스킬
내용 없음
