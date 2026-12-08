# 스킬 마스터 레지스트리 (Skill Master Registry)

이 문서는 RoboClaw 에이전트 스킬의 **최종 신뢰 원천(Source of Truth)**으로, 스킬의 기본 정의와 분류를 관리하는 레지스트리 파일입니다.

**주의**: 이 파일의 표 내용은 `scripts/update_skill_wiki.py` 스크립트를 통해 자동 추출되어 **[스킬 위키(docs/skills/README.md)](docs/skills/README.md)**를 생성하는 데 사용됩니다. 따라서 상세한 사용법이나 가이드는 위키에서 확인하시고, 이곳에서는 스킬의 추가/삭제 및 기본 속성(위험도, 백엔드 등)만 관리합니다.

| 카테고리 | 스킬 | 공개 범위 | 위험도 | 백엔드 | 설명 |
| --- | --- | --- | --- | --- | --- |
| Manipulation | `adaptive_pick_object` | Public | action | stretch | 물체 탐색부터 정렬·파지·복귀까지 수행 |
| Manipulation | `align_right_arm_to_front` | Internal | action | 공통 | 오른쪽 팔 작업축을 목표 방향에 정렬 |
| Manipulation | `arm_pose` | Public | action | 공통 | 이름이 지정된 팔 자세로 이동 |
| Manipulation | `close_gripper` | Public | action | 공통 | 그리퍼 닫기 |
| Manipulation | `classify_object_surface` | Internal | action | 공통 | 물체가 바닥 또는 높은 곳에 있는지 판별 |
| Manipulation | `fixed_pattern_grasp` | Internal | action | stretch | 표면 유형별 결정론적 파지 |
| Manipulation | `grasp` | Public | action | 공통 | pose 또는 물체명 기반 접근·파지·후퇴 |
| Manipulation | `head_pan_tilt` | Public | action | 공통 | 헤드 카메라 pan/tilt 제어 |
| Manipulation | `move_joints` | Public | action | 공통 | 개별 조인트 목표 제어 |
| Manipulation | `move_pose` | Public | action | 공통 | end-effector pose 제어 |
| Manipulation | `observe_gripper_target` | Public | action | stretch | 그리퍼 카메라 물체 관측 및 파지 가능성 진단 |
| Manipulation | `observe_head_target` | Public | action | 공통 | 헤드 RGB-D 물체 3D 위치 진단 |
| Manipulation | `open_gripper` | Public | action | 공통 | 그리퍼 열기 |
| Manipulation | `pick_from_right_side_zone` | Public | action | stretch | 오른쪽 작업 구역의 결정론적 물체 집기 |
| Manipulation | `pick_front_object` | Public | action | stretch | 정면 물체 정렬 및 결정론적 집기 |
| Manipulation | `place` | Public | action | 공통 | pose 또는 좌표 기반 접근·배치·후퇴 |
| Manipulation | `prepare_right_side_pick` | Internal | action | stretch | 오른쪽 집기 준비 자세 구성 |
| Manipulation | `search_object` | Public | action | 공통 | 헤드 스윕과 몸통 회전으로 물체 능동 탐색 |
| Manipulation | `servo_gripper_to_object` | Internal | action | stretch | 그리퍼를 목표 물체에 미세 정렬 |
| Manipulation | `stow_for_navigation` | Public | action | stretch | 주행 전 팔·그리퍼 안전 자세 구성 |
| Manipulation | `stretch_navigation_mode` | Public | action | stretch | Stretch 주행 모드 전환 |
| Manipulation | `stretch_position_mode` | Public | action | stretch | Stretch 조작 모드 전환 |
| Manipulation | `switch_stretch_mode` | Public | action | stretch | Stretch 주행·조작 모드 선택 |
| Manipulation | `vla_pick_front_object` | Public | action | stretch | VLA 기반 정면 물체 집기 |
| Manipulation | `vla_pick_gripper_object` | Public | action | stretch | 그리퍼 시야 물체 VLA 집기 |
| Navigation | `approach_object` | Public | action | 공통 | 카메라 물체를 지정 거리까지 접근 |
| Navigation | `clear_virtual_obstacles` | Public | action | 공통 | 가상 장애물 전체 제거 |
| Navigation | `face_direction` | Public | action | 공통 | 절대 방향·장소·좌표를 바라보기 |
| Navigation | `follow_waypoints` | Public | action | 공통 | 여러 waypoint 순차 이동 |
| Navigation | `mark_virtual_obstacle` | Public | action | 공통 | 가상 장애물 등록 |
| Navigation | `move_relative` | Public | action | 공통 | 현재 방향 기준 상대 이동 |
| Navigation | `navigate_to` | Public | action | 공통 | 좌표 또는 장소명으로 목적지 이동 |
| Navigation | `patrol` | Public | action | 공통 | 지정 장소 반복 순찰 |
| Navigation | `rotate` | Public | action | 공통 | 상대 각도 회전 |
| Navigation | `self_localize` | Public | action | 공통 | AMCL 글로벌 위치 재탐색 |
| Navigation | `set_initial_pose` | Public | action | 공통 | AMCL 초기 위치 지정(좌표·기억된 장소명·마지막 위치) |
| Navigation | `stop` | Public | action | 공통 | 현재 이동·회전 작업 취소 |
| Navigation | `stop_patrol` | Public | action | 공통 | 순찰 중단 |
| Perception | `describe_surroundings` | Public | action | 공통 | 센서/VLM 주변 설명, 선택적 4방향 회전 관찰 및 시작 방향 복귀 요청 |
| Perception | `detect_object` | Public | action | 공통 | 카메라 객체 감지 상태 확인 |
| Perception | `estimate_gripper_object_pose` | Public | action | 공통 | 그리퍼 물체 3D pose 추정 및 저장 |
| Perception | `find_object` | Public | action | 공통 | 특정 물체 탐지 및 위치 추정 |
| Perception | `get_detections` | Public | action | 공통 | 최신 ONNX 탐지 결과 조회 |
| Perception | `get_distance` | Public | action | 공통 | 방향별 라이다 거리 조회 |
| Perception | `monitor_detection` | Public | action | 공통 | 객체 감지 백그라운드 감시 |
| Perception | `scan_room` | Public | action | 공통 | 방을 360도 스캔하고 객체 등록 |
| Perception | `stop_monitor` | Public | action | 공통 | 객체 감시 중단 |
| Vision | `analyze_scene` | Public | action | 공통 | 단일 카메라 장면 VLM 분석 |
| Vision | `annotate_image` | Public | action | 공통 | 이미지에 객체·위치 표시 |
| Vision | `capture_camera_image` | Public | action | 공통 | 카메라 이미지 캡처 및 전송 |
| Map | `analyze_map` | Public | action | 공통 | OccupancyGrid 통과 가능성 분석 |
| Map | `annotate_map` | Public | action | 공통 | 지도에 좌표 마커 표시 |
| Map | `capture_map` | Public | action | 공통 | 현재 지도 이미지 캡처 |
| Map | `find_reachable_places` | Public | action | 공통 | 도달 가능한 개방 공간 후보 계산 |
| Map | `get_map_visual` | Public | action | 공통 | 현재 지도 시각화 및 전송 |
| Autonomous | `autonomous_act` | Public | action | 공통 | 기억된 장소 한 바퀴 순찰 후 자동 종료·제자리 관찰(프론티어 탐험 미수행) |
| Autonomous | `tidy_home` | Public | action | 공통 | 각 장소 4방향 관찰 후 폐기물·수건·쿠션·명확한 빨래 후보 확인, 유형별 승인 목적지 검증, 동료 단발 위임·CLOi 폐기물 시연. Maestro 관제 중(`RC_PEER_HANDOFF_MODE=report`, MAESTRO_IP 설정 시 기본)에는 동료를 직접 부르지 않고 정리를 마친 뒤 peer_requests로 보고(wait_for_completion 기본 true). 집 범위 순회 목록은 같은 위치(0.75m 이내)·로봇 라벨 중복 장소를 한 번만 포함하고 `현재 위치`·`여기` 같은 위치 지시어는 제외 |
| Autonomous | `condition_reactive` | Public | action | 공통 | 조건 감지 시 foreground 중단 및 후속 체인 실행 |
| Autonomous | `explore` | Public | action | 공통 | 미탐사 영역 자율 탐험 |
| Autonomous | `reactive_navigate` | Public | action | 공통 | 이동 중 객체 감지 시 반응 행동 |
| Autonomous | `stop_autonomous` | Public | action | 공통 | 자율 행동 루프 중단 |
| Autonomous | `stop_explore` | Public | action | 공통 | 탐험 루프 중단 |
| Motion | `execute_cloid_motion` | Public | dangerous | CLOiD | 확인된 CLOi 모션 실행(선행 동작은 확인된 요청에서 10초 간격으로 순차 요청) |
| Motion | `list_cloid_motions` | Public | read | CLOiD | CLOi ScenarioManager 모션 카탈로그 조회 |
| Motion | `stop_cloid_motion` | Public | dangerous | CLOiD | 확인된 CLOi 모션 정지 요청 |
| Motion | `set_cloid_packing_pose` | Public | dangerous | CLOiD | 포장용 최소 부피 boxing 자세 실행 요청(정지 상태, confirm 필요). 주행 전에는 prelude 스킬이 자동 수행 |
| Motion | `cloid_navigation_pose` | Internal | dangerous | CLOiD | 주행 전 boxing 자세 prelude(게이트가 베이스 이동 직전 자동 삽입, confirm 없음, cloid_navigation_pose_enabled 필요) |
| Motion | `cloid_express` | Internal | action | CLOiD | 상황별 표현 모션 자동 재생(태스크당 1회, 주행 태스크·boxing 자세 직후 제외) |
| Collaboration | `autonomous_cooperate` | Public | action | 공통 | 동료 로봇과 지속적 자연어 협동 |
| Collaboration | `broadcast_to_peers` | Public | action | 공통 | 모든 동료 로봇에 메시지 전송 |
| Collaboration | `call_peer_robot` | Public | action | 공통 | 원격 동료 로봇에 작업 요청 |
| Collaboration | `coordinate_peer_task` | Public | action | 공통 | 동료에게 복합 작업을 순차 위임 |
| Collaboration | `delegate_task` | Public | action | 공통 | 같은 ROS 네트워크 에이전트에 작업 위임 |
| Collaboration | `cleanup_demo` | Restricted | dangerous | CLOi(allowlist 필요) | 기본 경로 플래그는 true; 검토된 모션 ID가 없으면 미등록. 기억 장소 이동·재관찰 후 실행 요청. 설정 시 모션 요청 직후 TCP/UDP cue 1회 전송 |
| Collaboration | `list_peer_robots` | Public | read | 공통 | 연결된 동료 로봇 목록 조회 |
| Collaboration | `query_peer_capabilities` | Public | read | 공통 | 동료 로봇 능력 목록 조회 |
| Collaboration | `query_peer_status` | Public | read | 공통 | 동료 로봇 상태 조회 |
| Collaboration | `request_yield_slot` | Public | action | 공통 | 동료에게 목표 지점 자리 양보 요청(수락 시 동료가 실제로 비켜섬) |
| Collaboration | `stop_autonomous_cooperate` | Public | action | 공통 | 자율 협동 백그라운드 루프 중단 |
| System/RAG | `emergency_stop` | Public | dangerous | 공통 | 모든 동작 중단 및 비상정지 래치 |
| System/RAG | `get_datetime` | Public | read | 공통 | 현재 날짜·시간 조회 |
| System/RAG | `get_location` | Public | read | 공통 | SQL에서 장소명·별칭으로 좌표 정확 조회 |
| System/RAG | `get_status` | Public | read | 공통 | 배터리·pose·텔레메트리 조회 |
| System/RAG | `identify_location` | Public | read | 공통 | 현재 좌표에서 기억된 장소명 역조회 |
| System/RAG | `list_topics` | Public | read | 공통 | ROS 그래프 토픽 목록·메시지 타입 조회 (전체 또는 카메라 범주 필터) |
| System/RAG | `log_observation` | Public | action | 공통 | 위치·객체·장면 관찰 기록 |
| System/RAG | `rag_add` | Public | action | 공통 | 지식 항목 추가 |
| System/RAG | `rag_add_file` | Public | action | 공통 | 파일 청크를 지식 베이스에 적재 |
| System/RAG | `rag_delete` | Public | action | 공통 | 지식 항목 삭제 |
| System/RAG | `rag_list` | Public | read | 공통 | SQL 구조화 데이터와 의미 검색 지식 목록 조회 |
| System/RAG | `rag_reindex` | Public | action | 공통 | RAG 인덱스 재구성 |
| System/RAG | `rag_search` | Public | read | 공통 | 지식 베이스 의미 검색 |
| System/RAG | `rag_status` | Public | read | 공통 | RAG backend 상태 조회 |
| System/RAG | `reflect_skills` | Public | action | 공통 | 스킬 실행 경험에서 교훈 추출 |
| System/RAG | `reset_emergency_stop` | Public | dangerous | 공통 | 확인 후 비상정지 래치 해제 |
| System/RAG | `ros_command` | Public | write | 공통 | 허용된 읽기 전용 ROS2 CLI 실행(위험도 write) |
| File | `analyze_stored_file` | Public | action | 공통 | 저장 파일 내용·이미지 분석 |
| File | `delete_file` | Public | action | 공통 | 작업 공간 파일 삭제 |
| File | `edit_text_file` | Public | action | 공통 | 텍스트 파일 부분 수정 |
| File | `list_files` | Public | action | 공통 | 작업 공간 파일 목록 조회 |
| File | `read_text_file` | Public | action | 공통 | 텍스트 파일 읽기 |
| File | `run_script` | Public | action | 공통 | 작업 공간 스크립트 실행 |
| File | `write_text_file` | Public | action | 공통 | 텍스트 파일 생성·쓰기 |
| HRI | `send_message` | Public | action | 공통 | 텍스트·파일 메시지 전송 |

읽기 전용 스킬은 [태스크 큐](OPERATIONS.md#태스크-큐-순차-실행)를 우회해 즉시 실행될 수 있습니다.
기본 차단 목록은 launch 인자 `http_allowed_skills_json`·`http_blocked_skills_json`으로 조정합니다.
표준 launch는 이를 HTTP 채널과 에이전트 공통 정책(`skill_allowed_json`·`skill_blocked_json`)에 함께 적용합니다.
상세 파라미터와 안전 조건은 시스템 프롬프트의 schema 요약, 각 기능 문서, 그리고 실제 `input_schema`를 기준으로 합니다.
