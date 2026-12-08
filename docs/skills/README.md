# 🤖 RoboClaw 스킬 위키


RoboClaw 에이전트가 사용하는 모든 스킬의 상세 명세서입니다. 이 문서는 소스 코드와 `docs/SKILLS.md`를 기반으로 **자동 생성**됩니다.


## 📖 스킬 체계 가이드


### 1. 공개 범위 (Visibility)

- **`Public`**: LLM의 도구(Tool)로 노출되어 직접 호출될 수 있는 스킬입니다.

- **`Internal`**: 상위 시퀀스나 특정 내부 로직에서만 사용하는 서브루틴입니다. 일반적인 LLM 호출 대상에서 제외됩니다.


### 2. 위험도 (Risk Level)

스킬의 영향도에 따라 다음과 같이 구분하며, 위험도가 높을수록 실행 전 엄격한 검증과 승인 절차가 필요합니다.

- **`read`**: 시스템 상태 조회 및 단순 정보 획득 (위험 낮음)

- **`action`**: 일반적인 로봇 동작 수행 (주의 필요)

- **`dangerous`**: 물리적 충돌 위험이 크거나 복구 비용이 높은 동작 (명시적 승인 필요)

- **`write`**: 시스템 설정 및 영구 데이터 변경 (관리자 권한 필요)


### 3. 백엔드 (Backend)

- **`공통`**: 로봇 플랫폼에 상관없이 범용적으로 사용 가능한 스킬입니다.

- **`stretch`**: Stretch3 하드웨어 및 전용 드라이버 백엔드가 필요한 스킬입니다.

- **`CLOiD`**: CLOiD 플랫폼 전용 인터페이스 및 모션 플레이어를 사용하는 스킬입니다.


### 4. 카테고리 분류

- **`Manipulation`**: 팔/그리퍼 제어, 물체 파지 및 배치

- **`Navigation`**: 목적지 이동, 순찰, 좌표 기반 주행

- **`Perception`**: 객체 탐지, 거리 측정, 주변 환경 인지

- **`Vision`**: VLM 분석, 이미지 캡처 및 어노테이션

- **`Map`**: 지도 생성, 분석 및 시각화

- **`Autonomous`**: 자율 순찰, 반응형 행동, 탐험 루프

- **`Motion`**: 전용 모션 카탈로그 실행 및 제어

- **`Collaboration`**: 동료 로봇과의 협업, 작업 위임 및 통신

- **`System/RAG`**: 시스템 상태 관리, 지식 베이스(RAG) 조회 및 수정

- **`File`**: 로컬 작업 공간의 파일 조작

- **`HRI`**: 사용자 메시지 전송 및 인터페이스 제어


## 🛡️ 실행 결과와 안전 계약


### 실행 상태 (Status)

모든 스킬은 결과와 함께 다음과 같은 `status` 값을 반환합니다:

- `completed`: 정상적으로 작업 완료

- `started`: 백그라운드 작업 시작 수락

- `failed`: 실행 중 오류 발생

- `timeout`: 제한 시간 내 완료 실패

- `cancelled`: 사용자 또는 시스템에 의해 중단

- `partial`: 일부 단계만 수행됨


### 답변 모드 (Answer Mode)

- **`informational`**: 결과 데이터를 LLM에게 전달하여 최종 답변을 합성하게 합니다. (조회/분석용)

- **`action`**: 실행 결과 메시지를 그대로 보고하며, 추가 LLM 라운드를 제한하여 위험한 연쇄 동작를 방지하기 위함입니다. (물리 동작용)


### Mock Robot 모드

`--mock-robot` 옵션으로 실행 시, 로봇 의존 스킬은 실제 동작 대신 가짜 성공을 반환합니다. 이때 결과 JSON에 `mocked=true`, `executed=false`가 표시됩니다.


## 🔍 위키 읽는 법


각 스킬 페이지는 다음과 같은 구조로 되어 있습니다:

- **기본 정보**: 카테고리, 위험도, 백엔드 표시

- **설명**: 스킬의 목적과 핵심 기능

- **ROS 통신 인터페이스**: 스킬이 사용하는 토픽/서비스/액션 (디버깅 시 유용)

- **상세 사양**: 코드에서 추출한 `input_schema` (파라미터 타입 및 제약 조건)

- **주의사항 및 관련 스킬**: 실무 팁 및 연관된 스킬 링크


--- 


## Autonomous

- [autonomous_act](public/autonomous/autonomous_act.md) (Public)

- [tidy_home](public/autonomous/tidy_home.md) (Public)

- [condition_reactive](public/autonomous/condition_reactive.md) (Public)

- [explore](public/autonomous/explore.md) (Public)

- [reactive_navigate](public/autonomous/reactive_navigate.md) (Public)

- [stop_autonomous](public/autonomous/stop_autonomous.md) (Public)

- [stop_explore](public/autonomous/stop_explore.md) (Public)



## Collaboration

- [autonomous_cooperate](public/collaboration/autonomous_cooperate.md) (Public)

- [broadcast_to_peers](public/collaboration/broadcast_to_peers.md) (Public)

- [call_peer_robot](public/collaboration/call_peer_robot.md) (Public)

- [coordinate_peer_task](public/collaboration/coordinate_peer_task.md) (Public)

- [delegate_task](public/collaboration/delegate_task.md) (Public)

- [cleanup_demo](internal/collaboration/cleanup_demo.md) (Restricted)

- [list_peer_robots](public/collaboration/list_peer_robots.md) (Public)

- [query_peer_capabilities](public/collaboration/query_peer_capabilities.md) (Public)

- [query_peer_status](public/collaboration/query_peer_status.md) (Public)

- [request_yield_slot](public/collaboration/request_yield_slot.md) (Public)

- [stop_autonomous_cooperate](public/collaboration/stop_autonomous_cooperate.md) (Public)



## File

- [analyze_stored_file](public/file/analyze_stored_file.md) (Public)

- [delete_file](public/file/delete_file.md) (Public)

- [edit_text_file](public/file/edit_text_file.md) (Public)

- [list_files](public/file/list_files.md) (Public)

- [read_text_file](public/file/read_text_file.md) (Public)

- [run_script](public/file/run_script.md) (Public)

- [write_text_file](public/file/write_text_file.md) (Public)



## HRI

- [send_message](public/hri/send_message.md) (Public)



## Manipulation

- [adaptive_pick_object](public/manipulation/adaptive_pick_object.md) (Public)

- [align_right_arm_to_front](internal/manipulation/align_right_arm_to_front.md) (Internal)

- [arm_pose](public/manipulation/arm_pose.md) (Public)

- [close_gripper](public/manipulation/close_gripper.md) (Public)

- [classify_object_surface](internal/manipulation/classify_object_surface.md) (Internal)

- [fixed_pattern_grasp](internal/manipulation/fixed_pattern_grasp.md) (Internal)

- [grasp](public/manipulation/grasp.md) (Public)

- [head_pan_tilt](public/manipulation/head_pan_tilt.md) (Public)

- [move_joints](public/manipulation/move_joints.md) (Public)

- [move_pose](public/manipulation/move_pose.md) (Public)

- [observe_gripper_target](public/manipulation/observe_gripper_target.md) (Public)

- [observe_head_target](public/manipulation/observe_head_target.md) (Public)

- [open_gripper](public/manipulation/open_gripper.md) (Public)

- [pick_from_right_side_zone](public/manipulation/pick_from_right_side_zone.md) (Public)

- [pick_front_object](public/manipulation/pick_front_object.md) (Public)

- [place](public/manipulation/place.md) (Public)

- [prepare_right_side_pick](internal/manipulation/prepare_right_side_pick.md) (Internal)

- [search_object](public/manipulation/search_object.md) (Public)

- [servo_gripper_to_object](internal/manipulation/servo_gripper_to_object.md) (Internal)

- [stow_for_navigation](public/manipulation/stow_for_navigation.md) (Public)

- [stretch_navigation_mode](public/manipulation/stretch_navigation_mode.md) (Public)

- [stretch_position_mode](public/manipulation/stretch_position_mode.md) (Public)

- [switch_stretch_mode](public/manipulation/switch_stretch_mode.md) (Public)

- [vla_pick_front_object](public/manipulation/vla_pick_front_object.md) (Public)

- [vla_pick_gripper_object](public/manipulation/vla_pick_gripper_object.md) (Public)



## Map

- [analyze_map](public/map/analyze_map.md) (Public)

- [annotate_map](public/map/annotate_map.md) (Public)

- [capture_map](public/map/capture_map.md) (Public)

- [find_reachable_places](public/map/find_reachable_places.md) (Public)

- [get_map_visual](public/map/get_map_visual.md) (Public)



## Motion

- [execute_cloid_motion](public/motion/execute_cloid_motion.md) (Public)

- [list_cloid_motions](public/motion/list_cloid_motions.md) (Public)

- [stop_cloid_motion](public/motion/stop_cloid_motion.md) (Public)

- [set_cloid_packing_pose](public/motion/set_cloid_packing_pose.md) (Public)

- [cloid_navigation_pose](internal/motion/cloid_navigation_pose.md) (Internal)

- [cloid_express](internal/motion/cloid_express.md) (Internal)



## Navigation

- [approach_object](public/navigation/approach_object.md) (Public)

- [clear_virtual_obstacles](public/navigation/clear_virtual_obstacles.md) (Public)

- [face_direction](public/navigation/face_direction.md) (Public)

- [follow_waypoints](public/navigation/follow_waypoints.md) (Public)

- [mark_virtual_obstacle](public/navigation/mark_virtual_obstacle.md) (Public)

- [move_relative](public/navigation/move_relative.md) (Public)

- [navigate_to](public/navigation/navigate_to.md) (Public)

- [patrol](public/navigation/patrol.md) (Public)

- [rotate](public/navigation/rotate.md) (Public)

- [self_localize](public/navigation/self_localize.md) (Public)

- [set_initial_pose](public/navigation/set_initial_pose.md) (Public)

- [stop](public/navigation/stop.md) (Public)

- [stop_patrol](public/navigation/stop_patrol.md) (Public)



## Perception

- [describe_surroundings](public/perception/describe_surroundings.md) (Public)

- [detect_object](public/perception/detect_object.md) (Public)

- [estimate_gripper_object_pose](public/perception/estimate_gripper_object_pose.md) (Public)

- [find_object](public/perception/find_object.md) (Public)

- [get_detections](public/perception/get_detections.md) (Public)

- [get_distance](public/perception/get_distance.md) (Public)

- [monitor_detection](public/perception/monitor_detection.md) (Public)

- [scan_room](public/perception/scan_room.md) (Public)

- [stop_monitor](public/perception/stop_monitor.md) (Public)



## System/RAG

- [emergency_stop](public/system_rag/emergency_stop.md) (Public)

- [get_datetime](public/system_rag/get_datetime.md) (Public)

- [get_location](public/system_rag/get_location.md) (Public)

- [get_status](public/system_rag/get_status.md) (Public)

- [identify_location](public/system_rag/identify_location.md) (Public)

- [list_topics](public/system_rag/list_topics.md) (Public)

- [log_observation](public/system_rag/log_observation.md) (Public)

- [rag_add](public/system_rag/rag_add.md) (Public)

- [rag_add_file](public/system_rag/rag_add_file.md) (Public)

- [rag_delete](public/system_rag/rag_delete.md) (Public)

- [rag_list](public/system_rag/rag_list.md) (Public)

- [rag_reindex](public/system_rag/rag_reindex.md) (Public)

- [rag_search](public/system_rag/rag_search.md) (Public)

- [rag_status](public/system_rag/rag_status.md) (Public)

- [reflect_skills](public/system_rag/reflect_skills.md) (Public)

- [reset_emergency_stop](public/system_rag/reset_emergency_stop.md) (Public)

- [ros_command](public/system_rag/ros_command.md) (Public)



## Vision

- [analyze_scene](public/vision/analyze_scene.md) (Public)

- [annotate_image](public/vision/annotate_image.md) (Public)

- [capture_camera_image](public/vision/capture_camera_image.md) (Public)


