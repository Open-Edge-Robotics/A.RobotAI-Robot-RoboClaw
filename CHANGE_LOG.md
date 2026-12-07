# RoboClaw 변경 이력 (CHANGE_LOG)

ROS 2 기반 로봇 에이전트 런타임 **RoboClaw**의 변경 이력. 최신 항목이 위에 온다.
각 항목은 커밋 히스토리와 실기 검증 결과를 근거로 정리했다. 실기 검증 리포트 원본은
AGENTS.md §12.1(세션 산출물·점검 보고서 커밋 금지)에 따라 저장소에 두지 않으므로,
아래 항목의 검증 서술은 실행 일자와 결과 수치만 남긴다.

## 2026-12-07 — FleetControl 원격 Task 취소

- **Added**: FleetControl `CancelTaskCommand`가 실행 중인 명령을 task_id로 찾아 중단합니다. 자연어 `ExecuteTask`는 action goal을 cancel하고(`RoboClawGrpcNode.cancel_execute_task_goal`), 서비스라 취소할 수 없는 `ExecuteSkill`은 로봇에 있는 선점 정지 스킬로 동작을 멈춥니다. 실행 중 행동별 정지(`autonomous_act`→`stop_autonomous`, `patrol`→`stop_patrol`, `explore`→`stop_explore`, `monitor_detection`→`stop_monitor`), `stop_cloid_motion`, `stop` 순서이며 `query_state` 스킬 목록에 있는 것만 실행합니다. 목록을 모르면 행동별 정지와 `stop`만 시도합니다.
- **Changed**: 한 단계라도 효과가 있으면 취소 응답이 성공이고, 취소된 명령의 최종 결과에 `error_code=CANCELLED`를 붙여 Maestro가 Task를 `CANCELLED`로 기록합니다. 실행 중인 명령이 없으면 `TASK_NOT_RUNNING`, 아무 단계도 효과가 없으면 `CANCEL_FAILED`를 반환하고 결과를 바꾸지 않습니다. 커넥터는 `execute_task`·`execute_skill` handler에 task_id를 전달하고, `call_execute_task`는 수락된 goal handle을 `on_goal`로 넘깁니다.
- **제한**: 정지 스킬이 없는 동작(매니퓰레이션 등)은 끝날 때까지 기다립니다. 실행 중인 스킬 스레드 자체는 강제 종료하지 않으며, 정지 스킬로 하위 Nav2 goal·회전·모션이 끝나야 결과가 돌아옵니다. pause·resume은 지원하지 않습니다.
- **검증**: `robo_claw_grpc` 커넥터 테스트 34개(신규 취소 테스트 7개, upstream 병합 후)를 생성된 `fleet_control_pb2` 임시 복사본에서 검증합니다. ROS 워크스페이스가 빌드되지 않아 `task unit-test`와 실제 ROS action cancel·실기 정지는 미검증입니다. Maestro 쪽 BT halt·원격 취소 연동은 Maestro 저장소 `docs/BT_STAGE1_REACTIVE_CHANGES.md`에 정리했습니다.

## 2026-12-07 — 문서 현행화와 분산 문서 통합(AGENTS.md §12)

- **Removed**: 루트 `commit.md`(AI 세션 변경 노트)를 삭제했습니다. 내용이 이 파일의 일별 항목(2026-09-14·10-08·10-24)에 이미 기록되어 있어 §12.1 금지 유형(세션 노트)에 해당합니다.
- **Removed(통합)**: `docs/SYSTEM1_FAST_ROUTER_DESIGN.md`·`docs/SYSTEM1_LAYA_REQUEST_FLOW_ANALYSIS.md`를 `docs/SYSTEM1_FAST_ROUTER.md` 10장(구현 구조와 요청 흐름)으로 통합했습니다(구현된 설계안의 설계안 단독 문서 남기지 않는 §12.1, 주제당 파일 1개 §12.2). `docs/RESET_ROBOT_STATE_SERVER_DB.md`를 `docs/RESET_ROBOT_STATE.md`로, `api-reference/API-reference.md`를 `docs/HTTP_API.md`(시나리오 호출 예시)로 통합하고 `api-reference/` 디렉터리를 삭제했습니다.
- **Changed**: README 상세 가이드 표에 `docs/CLOiD_OLLAMA_GUIDE.md` 행을 추가했습니다(추가 시 누락되었던 것). README 시뮬레이션 예시에서 `--nav2`/`--slam`을 내리고 stub 엔진에서 무시된다는 설명과 시각화 예시를 추가했습니다. README·AGENTS.md 패키지 표에 `task_manager_msgs`·`tofu_msgs`·`lio_fr_system_msgs`를 추가하고 `task_manager_msgs` 설명을 실제 내용(`MotionCmd.msg`)에 맞게 고쳤습니다.
- **Changed**: `docs/SIMULATION.md` — `detect_basic` 시나리오 행 추가, 2.4~2.6 절 번호 순서 정리, MuJoCo 백엔드의 카메라 RGB-D 렌더·조작 파지 판정과 모순되던 오래된 서술("아직 하지 않는 것: 카메라 렌더…"·"파지용 관절/그리퍼 모델은 아직 넣지 않았습니다"·"T2(Gazebo)")를 수정했습니다. `docs/TECHNICAL_DOCUMENT.md` — 기준 커밋을 `62cac17`(2026-11-25)로, 공통 설정 계약 버전을 2.14.0으로 갱신했고 Gazebo 시뮬레이션 서술을 수정했습니다.
- **Changed**: `docs/CLOiD_OLLAMA_GUIDE.md`의 `ollama` 패키지 고정 설명을 `>=0.1.0`(pyproject.toml·Dockerfile 실제 값)으로 수정했습니다. `docs/SKILL_MANAGER_AND_TOOLS.md`의 전체 스킬 수를 106→104(Butler 스킬 제거 전 카운트)로 수정했습니다. `docs/CLOiD_GUIDE.md`에 `scripts/cloi.sh`가 CLOi 측(`cloid_entropos`) 스크립트임을 명확히 하고 CLOiD_OLLAMA_GUIDE 상호 링크를 추가했습니다. `docs/CONFIGURATION_GUIDE.md`의 `--mock-robot` 안내에서 제거된 Gazebo 옵션 언급을 삭제했습니다. `former/former0045/README.md`에 `last_pose.yaml` 초기 위치 반영 설명을 추가했습니다(0047에는 있었음). `robo_claw_cli/README.md`에 미문서화 명령 `config-effective`·`status`·`skills`·`task`를 추가했습니다.
- **Changed**: 소스의 문서 참조 주석 3건(`agent_node/system1_router.py`·`agent_node/fast_router.py` 독스트링, `robo_claw_cli/cmd/run.go` 주석)을 갱신해 삭제/통합된 문서를 가리키지 않게 했습니다.
- **검증**: `python3 scripts/validate_skill_catalog.py --strict-docs` — 소스 스킬 104개 = 문서 등재 104개 일치. 저장소 전체 마크다운 상대 링크 검사 — 남은 참조는 이 파일의 과거 항목뿐이며 이력 보존 원칙대로 원문을 유지합니다. 수정한 Python 2파일 `python3 -m py_compile` 통과. 이 호스트에는 `task`·`go`·`node` 도구가 없어 `task verify`/`task unit-test`/`task lint` 게이트는 실행하지 못했습니다(문서·주석 변경만 포함, 실행 동작 변경 없음).

## 2026-11-20 — Ollama 클라우드 모델에서 `num_predict: -1` 이 400 오류로 거부되던 문제 수정

- **Fixed**: `RC_OLLAMA_OPTIONS_JSON` 의 `num_predict: -1`(로컬 추론에서 "무제한")을 `gemma4:31b-cloud` 같은 클라우드 모델에 그대로 보내면 요청이 ollama.com 프록시로 전달되며 `max_tokens` 로 변환되고, `max_tokens must be positive, got: -1`(HTTP 400)로 거부되어 `Failed to obtain LLM plan` 으로 에이전트가 응답하지 못했습니다. 같은 옵션에서 `num_predict` 만 빼면 정상 응답하는 것을 `POST /api/chat` 으로 확인했습니다.
- **Changed**: `OllamaBridge` 가 옵션을 정규화합니다. 대상이 클라우드(`*:cloud`·`*-cloud` 태그 또는 `base_url` 이 `ollama.com`)일 때만 0 이하 `num_predict` 를 제거하고 서버 기본값을 쓰며, 로컬 모델의 `-1`(무제한)은 그대로 전달합니다. 클라우드 판정·정규화는 `ollama.py` 의 `_is_cloud_target`/`_sanitize_options` 로 분리했습니다.
- **Docs**: `.env.example` 의 `num_predict` 설명에 클라우드 모델 제약(400 오류, 자동 제거, 상한이 필요하면 양수 사용)을 추가했습니다.
- **검증**: 신규 `test_llm_bridge.py` 5건(클라우드 태그별 제거, 양수 유지, 로컬 `-1` 유지, `ollama.com` base_url, 클라이언트 전달 옵션)과 파일 전체 32건 통과. `src/robo_claw_agent/tests/` 2261건 통과(2 skip·136 deselected), `ruff check`·`ruff format --check` 통과. 로컬 데몬을 통한 `gemma4:31b-cloud` 실호출(`chat`, `chat_with_tools`)이 HTTP 200 으로 응답함을 확인했습니다. `task unit-test` 는 이 호스트에서 `.venv` 에 `lark` 가 없어 bringup 테스트 collection 단계에서 실패하며(변경과 무관한 환경 문제), 실기 로봇 검증은 **미실시**입니다.

## 2026-11-20 — Butler 로봇 프로필과 전용 스크립트 스킬 제거

- **Removed**: Butler 로봇을 더 이상 운용하지 않으므로 로봇 프로필(`butler_config.yaml`, `ROBOT_LIMITS.butler.json`, `SKILLS.butler.md`)을 삭제했습니다. `robot_config` 선택지에서도 빠지므로 launch 와 `rclaw` 는 `stretch3`·`former`·`former_arm`·`cloid`·`sim` 만 받습니다.
- **Removed**: Butler 전용 스킬 모듈(`butler_skill.py`)과 `list_butler_scripts`·`run_butler_script` 를 삭제했습니다. 스킬 카탈로그, 읽기 전용/종결 스킬 목록, 프롬프트 스킬 안내, 태스크 큐 분류에서도 함께 빠집니다. `tidy_home` 은 Butler 정리 스크립트 대신 기억된 장소 기반 순회만 사용합니다.
- **Removed**: `butler_script_dir` 파라미터와 launch 인자, 스크립트 폴더 `SKILLS.md` 자동 주입(`load_script_skills_guide`), 파일 경로 허용 목록의 Butler 스크립트 폴더 조건을 제거했습니다. 파일 스킬의 허용 경로는 `/tmp` 와 `agent_workspace_dir` 뿐입니다.
- **Removed**: Docker 실행 경로의 Butler 마운트(`RC_BUTLER_SCRIPTS_DIR`, `RC_BUTLER_SOURCE_DIR`, `--butler-scripts`, `--butler-source`)와 `rclaw` 의 Butler 스크립트/소스 경로 해석·설정 요약 행을 제거했습니다.
- **Changed**: 문서와 예시에서 `butler` 프로필 예시를 기존 프로필(`former`, `former_arm`)로 바꿨습니다. 동료 로봇 예시 이름도 같은 규칙을 따릅니다.
- **검증**: `task lint`(ruff check/format, 스킬 카탈로그, 프롬프트 톤, Dockerfile 의존성, `go vet`) 통과, `task unit-test` 3613건 통과(5 skip·177 deselected), `task test-cli` Go 테스트 통과, `task contract-check` 통과. 빌드는 `task build` 로 13개 패키지를 재생성했습니다. `colcon test`(bringup/agent) 는 이 개발 호스트의 빌드 설정에서 install PYTHONPATH 가 테스트 환경에 포함되지 않아 ROS 마커 테스트가 collection skip 되었으므로 **실기·ROS 2 통합 검증은 미실시**입니다.

## 2026-11-20 — 마지막 위치를 RAG 대신 파일로 저장하고 former nav2 초기 위치로 자동 반영

- **Changed**: 에이전트의 마지막 위치(x, y, yaw)를 RAG 레코드(`type=last_pose`) 대신 메모리 디렉터리의 `last_pose.yaml` 로 저장합니다(컨테이너 `/ros2_ws/memory`, rclaw CLI 가 이미 rw 로 마운트하는 경로라 새 마운트 없음). 임베딩 호출·전체 스캔이 없어지고, `enable_rag=false` 여도 재기동 후 남습니다. 임시 파일 → fsync → rename 으로 원자적으로 씁니다.
- **Added**: former nav2 기동 스크립트(`former/former0045`, `former/former0047` 의 `run_former_env.sh nav2`)가 `last_pose.yaml` 을 AMCL 초기 위치로 씁니다. 저장 당시 맵이 기동 맵과 다르거나 값이 깨졌으면 기존 `initpose.md` 로 폴백합니다. `RC_INITPOSE_SOURCE`(`auto`/`last_pose`/`initpose`/`none`), `RC_LAST_POSE_FILE`, `RC_LAST_POSE_MAX_AGE_H` 로 제어하며, systemd nav unit 에 `RC_LAST_POSE_FILE` 을 넣습니다(`install_autostart.sh`).
- **Changed**: `/amcl_pose` 공분산이 수렴(위치 σ ≤ 0.5 m, 방향 σ ≤ 0.5 rad)했을 때만 저장하고, 미수렴 pose 는 메모리 최신값으로도 쓰지 않습니다. 맵 이름은 `/map_server` `yaml_filename` 으로 기록합니다. 정지 중에는 시간이 흘러도 다시 쓰지 않습니다(이동·회전 임계 + 최소 15초 간격).
- **Removed**: `remember_last_pose`/`read_last_pose`(RAG) 경로. 기존 DB 에 남은 `last_pose` 레코드는 장소 검색 제외 목록에 그대로 두어 영향이 없습니다.
- **검증**: ROS 2 jazzy 컨테이너에서 `test_last_pose_memory.py`·`test_navigation_lifecycle_and_safety.py`·`test_planner_location_routing.py`·신규 `test_former_nav_initpose.py`(가짜 docker 로 0045/0047 스크립트의 params 주입 확인) 통과. **former 실기에서 nav 재기동 후 `/amcl_pose` 가 저장값과 일치하는지는 미검증**입니다(로봇 외부 반출 중).

## 2026-11-19 — 대시보드 메시지 전송이 동작하지 않던 문제(웹 리소스 404) 수정

- **Fixed**: 대시보드 웹 UI 에서 에이전트 메시지 전송이 전혀 동작하지 않던 문제를 수정했습니다. 원인은 코드가 아니라 **설치본이 오래된 것**이었습니다. `install/robo_claw_dashboard/share/robo_claw_dashboard/web/assets/` 가 2026-11-18 빌드 시점의 symlink 트리로 남아 이후 추가된 `chat_view.js` · `localization.js` 가 설치되지 않았고, 브라우저는 `/assets/chat_view.js` 404 를 받아 `window.RcChatView` 가 `undefined` 가 되었습니다. 그 상태에서 `app.js` 의 submit 핸들러가 `view.pendingView()` 를 호출해 `TypeError: Cannot read properties of undefined (reading 'pendingView')` 로 죽어 HTTP 요청 자체가 나가지 않았습니다(`fetchJson` 호출 전 예외).
- **Changed**: 채팅 전송 배선을 `web/assets/chat_view.js` 의 `bindSubmit` 으로 옮겨 폼·입력·결과 노드와 fetch 구현을 주입받게 했습니다. 전송 중에는 결과 영역에 `전송 중…` 을 표시하고 **전송 버튼을 비활성**해 중복 전송을 막고, 빈 입력은 HTTP 요청 없이 경고만 표시하며, 접수(성공·미확인) 시 입력창을 비우고 실패 시에는 재전송할 수 있도록 입력을 보존합니다.
- **Fixed**: `RcChatView` 를 사용할 수 없으면 전송 영역에 사유와 조치(`chat_view.js` 로드 실패 → 패키지 재빌드 후 새로고침)를 남깁니다. 조용한 `TypeError` 대신 화면에서 원인을 알 수 있습니다.
- **Added**: `domain/paths.py` 에 `referenced_web_assets` · `missing_web_assets` 를 두고, `index.html` 이 참조하는 `/assets/*` 중 설치본에 없는 항목을 대시보드 노드가 기동 시 `WARN` 으로 남깁니다. 같은 유형(설치 누락 → 404 → 패널만 조용히 고장)을 브라우저 콘솔 없이도 알 수 있습니다.
- **검증**: 설치본에 `chat_view.js`·`localization.js` 가 포함되도록 `colcon build --symlink-install --packages-up-to robo_claw_dashboard` 를 실행했고, 설치된 정적 루트로 실제 `ThreadingHTTPServer` 를 띄워 `GET /assets/chat_view.js` → 200(`application/javascript`), `GET /assets/localization.js` → 200, `POST /api/chat`(control 토큰) → 200 `{"success": true, ...}`, 토큰 없음 → 401 을 확인했습니다. 테스트는 대시보드 `test_paths.py`/`test_chat_send_js.py`/`test_chat_view_js.py`/`test_cooperation_dom.py` 68건 통과, 신규 `test_chat_send_js.py` 9건과 웹 리소스 누락 점검 5건을 추가했습니다. `ruff check`·`ruff format --check` 통과. 실기(cloid2 등) 브라우저에서 새 이미지로 전송이 되는 것은 **미검증**입니다.

## 2026-11-19 — 로봇별 초기 위치 방식 분리(AMCL·CLOiD)와 화면 구분

- **Fixed**: former 로봇(AMCL)에서 대시보드 초기 위치 설정이 실패하던 회귀를 수정했습니다. 직전 변경이 “LIO 상태 토픽 이름이 있고 `lio_fr_system_msgs` 가 빌드되었으면 LIO” 로 판단했는데, 대시보드 노드 기본 파라미터에 `/lio_node/status` 가 들어 있고 인터페이스 패키지도 모든 로봇 워크스페이스에 빌드되어 **AMCL 로봇도 LIO 로 오인**해 `/switch_mode` 시드 경로로 빠졌습니다(서비스가 없어 503/409).
- **Changed**: 초기 위치 적용 경로를 설정으로 정합니다. 새 파라미터 `initial_pose_mode`(기본 `auto`)를 추가하고, `auto` 는 `robot_config` 프로필로 `cloid` → `lio`, 그 외(former·butler·stretch 등) → `amcl` 을 고릅니다. `cloid_config.yaml` 은 `initial_pose_mode: "lio"` 를 명시했습니다. 알 수 없는 값은 `auto` 로 처리하고 기동 시 경고를 남깁니다.
- **Changed**: `GET /api/localization` 이 `initial_pose_source`(`lio`|`amcl`)를 함께 돌려주고, 웹 UI 가 이 값으로 화면을 나눕니다. 지도 카드 헤더의 위치추정 방식 배지(AMCL/LIO), AMCL 로봇에서 LIO 지도 카드 숨김(사용할 수 없는 제어와 "상태 미수신" 표시 제거), 초기 위치 확인 대화상자·결과 문구(AMCL "설정", LIO "시드 전송/위치추정 재시작")를 분리했습니다.
- **Verification**: 대시보드 테스트 995건 통과(신규: 초기 위치 모드 해석·스냅샷 `initial_pose_source`·JS 소스 해석과 배지/카드 숨김 배선), `ruff check`/`ruff format --check` 통과. former0047 실기에서 `/switch_mode` 서비스 부재와 `lio_node` 부재를 확인해 원인을 확정했으며, **수정 이미지로 former 실기에서 초기 위치 설정이 되는지는 미검증**입니다(재배포 필요).

## 2026-11-19 — CLOiD 대시보드 초기 위치 설정이 적용되지 않던 문제 수정

- **Fixed**: CLOiD 에서 대시보드 `초기 위치 설정`(지도 클릭)이 적용되지 않던 문제를 수정했습니다. 실기(cloid2, 2026-11-19)에서 `/initialpose` 를 발행하면 `lio_node` 가 `/lio_node/status` 를 `relocalizing_pose` 로 바꾸기만 하고 재위치추정을 완료하지 않아 **`ready` 로 돌아오지 않고 위치도 바뀌지 않았습니다**(같은 시드를 다시 보내도 동일, 3분 이상 유지). 반면 `/switch_mode`(`mode=localization`, `set_initial_pose=true`, `initial_pose`)는 즉시 `relocalizeFromGuess success` 로 끝나는 것을 확인했습니다.
- **Changed**: 대시보드는 LIO 로봇(`lio_status_topic` + `lio_fr_system_msgs` `/switch_mode` 가 모두 구성된 경우, `RosBackend.initial_pose_semantics() == "lio"`)에서 `POST /api/initial_pose` 를 **현재 적용된 지도 + 시드 좌표의 `/switch_mode`** 로 처리하고 **202 접수**를 돌려줍니다. `LocalizationSwitchService.submit_initial_pose` 가 기존 단일 워커 큐(지도 전환과 동시 1건)를 그대로 쓰므로 지도 전환과 초기 위치 시드가 겹치지 않습니다. AMCL 로봇은 기존처럼 `/initialpose` 발행 + 200 응답입니다.
- **Changed**: 적용된 지도를 알 수 없으면(대시보드 재시작 후 등) `/initialpose` 를 발행하지 않고 409로 거부합니다. 지도 없이 토픽만 보내면 상태만 `relocalizing_pose` 로 남아 이후 주행이 막히기 때문입니다. 성공한 localization 전환의 지도는 서비스가 기억해(`current_map` 도 그 값을 우선) 재사용하고, 매핑 모드로 전환하면 지웁니다.
- **Changed**: 웹 UI 는 202 접수를 `접수됨(202)` 으로 표시하고 "완료는 지도 패널의 위치추정 상태로 확인"하도록 안내합니다(접수 ≠ 적용 완료, 시드는 LIO 스캔 정합으로 보정될 수 있음).
- **검증**: cloid2 실기에서 `/initialpose` 발행 → `[InitialPoseCallback]` 로그 + `status -> relocalizing_pose` 후 완료 없음(3분 이상), `/switch_mode` 시드 주입 → `relocalizeFromGuess success` + `ready` 복귀를 확인했습니다. 대시보드 테스트 968건 통과(신규 10건: 시드 검증·지도 요구·lease/busy 차단·202 라우팅·LIO 경로 라우팅), `ruff check`/`ruff format --check` 통과. **신규 코드가 탑재된 대시보드 이미지로 실기에서 버튼을 눌러 적용되는 것은 미검증**입니다(로봇은 기존 이미지로 기동 중).


## 2026-11-19 — 대시보드 메시지 실행 예산과 응답 상한 분리

- **Fixed**: 대시보드 메시지창의 `ExecuteTask` goal 에 RPC 상한인 `request_timeout_sec`(기본 30초)이 **작업 예산으로 전달**되던 문제를 수정했습니다. 에이전트는 `goal.timeout_sec` 을 작업 예산으로 쓰므로(`agent_node/execution.py`), LLM 계획 기본 120초·지도 이동 180초보다 짧은 30초에서 에이전트가 "시간 초과"로 abort 될 수 있었습니다. 이제 일반 채팅은 `chat_task_timeout_sec`(기본 600.0, 에이전트 기본값과 동일)을 예산으로 보내고, HTTP 응답 대기 상한은 `chat_result_wait_sec`(기본 60.0)으로 따로 둡니다. `request_timeout_sec` 은 action 서버 연결·goal 응답 대기 같은 조회/RPC 상한으로만 남습니다.
- **Changed**: `RosBackend.send_chat` 은 `timeout_sec` 을 주지 않은 일반 채팅에만 분리된 두 값을 쓰고, 지도 이동은 호출자가 준 180초를 예산·대기 상한에 그대로 사용합니다(기존 계약 유지). 대기 상한을 넘기면 goal 을 취소하지 않고 `unknown: true` 로 돌려주는 동작은 그대로입니다.
- **Changed**: `cloid_config.yaml` 의 `robo_claw_dashboard_node` 섹션에 두 값을 명시하고, `docs/DASHBOARD.md` 메시지 전송 절에 용도별 표(`request_timeout_sec`/`chat_task_timeout_sec`/`chat_result_wait_sec`)를 추가했습니다.
- **검증**: `task verify` 통과(3579 passed), `task lint`·`task contract-check` 통과. 어댑터 테스트에 `test_legacy_chat_sends_task_budget_not_rpc_timeout`(예산 600초 전달, 대기 상한 초과 시 미확인·goal 미취소) 추가, 지도 이동 테스트에 예산 전달 단언을 보강했습니다. 기존 레거시 테스트가 30초를 실제로 기다리던 시간도 0.1초로 줄었습니다(테스트 31.4s → 1.4s). 실기에서 30초를 넘는 작업이 600초 예산으로 끝까지 수행되는지는 **미검증**입니다.

## 2026-11-19 — 대시보드 메시지 전송 결과 미확인 표기

- **Fixed**: 대시보드 메시지창(`POST /api/chat`)이 결과 대기 상한(기본 30초)을 넘기면 웹 UI 에 `실패: 태스크 결과 대기 타임아웃` 만 남아, 에이전트가 계속 동작하는 동안에도 실패로 보이던 문제를 수정했습니다. 이 경로는 goal 을 취소하지 않으므로(`ros_adapter.send_chat` 의 `on_event is None` 분기) 반환 dict 에 `unknown: true` 를 함께 싣고, `DashboardService.send_message` 가 같은 키를 그대로 전달합니다. 웹은 이를 "결과 미확인" 경고로 표시하고 에이전트 상태·현재 스킬·로그에서 확인하도록 안내합니다(신규 `web/assets/chat_view.js`).
- **Changed**: 채팅 결과 문구를 `chat_view.js` 의 순수 함수(`resultView`, `pendingView`)로 분리해 node 테스트로 고정했습니다. 성공/실패 접두어와 클래스는 유지하고, 미확인 응답만 `text-warning` 으로 구분합니다. `index.html` 에 해당 스크립트를 추가했습니다.
- **Changed**: `docs/DASHBOARD.md` 메시지 전송 절에 `unknown` 계약(미확인 ≠ 실패, 자동 재전송 금지, 최종 판단은 이후 관측)을 추가했습니다.
- **검증**: `task verify` 통과(3579 passed), `task lint`·`task contract-check` 통과. 신규 JS 테스트 `test_chat_view_js.py` 7건, 서비스 테스트 2건 추가, 어댑터 기존 계약 테스트 1건 갱신. 에이전트가 30초를 넘겨 실제로 계속 실행되는 상황의 실기 확인은 **미검증**입니다.

## 2026-11-19 — 정리 시연 STOP 누락 경로 보강(joint 제어 복귀 보장)

- **Fixed**: 시연 모션 뒤 `MotionCmd STOP` 이 발행되지 않아 tofu `joint_motion_controller` 가 active 로 남던 잔여 경로를 막았습니다. `publish_motion_stop` 은 Motion Player 구독자를 확인하지 못해도(디스커버리 지연·QoS 불일치·vendor 재시작) STOP 을 **best-effort 로 발행**하고, 전달 미확인은 발행 실패와 구분해 `demo_stop.note=motion_player_unconfirmed` 로 남깁니다(종전에는 `motion_player_unavailable` 로 보고하고 발행하지 않았습니다).
- **Fixed**: `execute_cloid_motion` 이 거부·예외·타임아웃으로 끝난 경우에도 `MotionCmd START` 가 이미 발행됐을 수 있으므로 시연 세 경로(`cleanup_demo`, `tidy_home` 로컬 시연, `tidy_home` LLM 결정 분기)가 **대기 없이(`wait_sec=0`) STOP 을 1회 발행**합니다. 이 경로에서는 cue 를 보내지 않고, 실패 결과에 `demo_stop` 을 함께 싣습니다. `tidy_home` 은 `_stop_demo_motion` 헬퍼로 관측 문구까지 통일했습니다.
- **Changed**: `stop_after_demo` 반환 dict 에 전달 미확인 안내용 `note`(선택)를 추가하고 `docs/CLOiD_GUIDE.md` 에 STOP 보장 계약(성공·실패 경로, cue 미전송 조건)을 반영했습니다.
- **검증**: `test_cloid_motion_skill.py`(구독자 미확인 시 STOP 발행 2건), `test_cleanup_demo_stop.py`(note 전달, `cleanup_demo` 실패·예외 시 STOP 2건), `test_tidy_home_demo_signal.py`(로컬 시연 실패·예외, LLM 결정 분기 실패 시 STOP 3건) 신규 7건을 포함해 시연·정리·자율 관련 505건 통과, `ruff check`·`ruff format --check` 통과. 실기에서 STOP 이 vendor hold 컨트롤러로 복귀하는지와 구독자 미확인 상황의 실제 발행 도달은 **미검증**입니다.

## 2026-11-19 — Langfuse 병행 트레이싱 지원, 계약 2.14.0 동기화

- **Added**: LLM 트레이싱 계층을 facade + 백엔드 구조로 분리하고 **Langfuse(2.x)** 백엔드를 추가했습니다. `tracing.py` 는 공개 API(`traceable`, `wrap_openai_client`, `record_generation_usage`, `current_trace_ids`, `init_tracing`, `flush_tracing`, `redact_trace_data`)와 공통 redaction 만 담당하고, 백엔드는 `tracing_backends/{base,langsmith_backend,langfuse_backend}.py` 에 격리했습니다. 두 백엔드는 독립 컨텍스트 스택을 쓰므로 `LANGSMITH_TRACING` 과 `LANGFUSE_TRACING` 을 동시에 켜면 한 번의 LLM 호출이 양쪽에 각각 기록됩니다.
- **Changed**: Langfuse 는 `langfuse.openai` 로 `openai` 모듈을 전역 monkeypatch 하지 않고, 브리지 메서드에 이미 적용된 `traceable` 계측을 `observe(as_type="generation")` 으로 매핑하며 토큰 사용량은 `record_generation_usage` 로 `usage_details` 에 기록합니다. 사내 서버가 **Langfuse 2.95.11(v2)** 이고 v2 에는 OTEL 수집 엔드포인트가 없으므로 SDK 를 `langfuse>=2.60,<3`(`Dockerfile` 은 `==2.60.10`)으로 고정했습니다. v3 서버로 이전할 때는 `langfuse_backend.py` 한 파일만 교체합니다.
- **Changed**: `LANGFUSE_TRACING=true` 이고 `LANGFUSE_PUBLIC_KEY`/`LANGFUSE_SECRET_KEY` 가 모두 있을 때만 계측을 겁니다. 키가 없으면 2.x 클라이언트가 비활성 상태로 매 호출 ERROR 로그를 남기기 때문입니다. Langfuse 에는 프로젝트 이름 환경변수가 없고 **API 키가 프로젝트를 결정**하며, 자체 서버는 `LANGFUSE_HOST` 로 지정합니다.
- **Changed**: 공유 contract 를 **2.14.0** 으로 동기화했습니다. registry 에 `langfuse.tracing`(boolean, `LANGFUSE_TRACING`), `langfuse.public_key`(secret, `LANGFUSE_PUBLIC_KEY`), `langfuse.secret_key`(secret, `LANGFUSE_SECRET_KEY`), `langfuse.host`(`LANGFUSE_HOST`)가 추가되어 `contracts/*`·`config-schema/generated/*`·`robo_claw_cli/contract/runtime_config_generated.go`·`src/robo_claw_bringup/launch/_generated_runtime_config.py` 를 CLI 로 재생성했습니다. 네 필드 모두 launch 인자·ROS 파라미터 없이 환경변수로만 전달됩니다.
- **Changed**: `.env.example` 에 Langfuse 섹션(게이트·키·`LANGFUSE_HOST`, SDK 자체 변수 주석)을 추가하고, `docs/LANGSMITH_INTEGRATION.md` 를 `docs/LLM_TRACING.md` 로 이름을 바꿔 LangSmith·Langfuse 통합 문서로 재작성했습니다. `README.md`·`docs/TECHNICAL_DOCUMENT.md`·`docs/CLEANUP_RUN_METRICS.md`·`docs/SYSTEM1_FAST_ROUTER_DESIGN.md` 의 참조를 갱신했습니다.
- **Changed**: `robo_claw_cli` 가 Langfuse 값을 소비합니다. `RoboClawConfig` 에 `langfuse_tracing`/`langfuse_public_key`/`langfuse_secret_key`/`langfuse_host` 를 추가하고, `buildMergedEnv` 는 LangSmith 와 같은 규칙(artifact `.env` 우선, config JSON 은 fallback, 마스킹된 `********` 값은 주입 금지)으로 `LANGFUSE_*` 를 `ros2 launch` 프로세스 환경으로 넘깁니다. `./rclaw config-effective` 는 `LANGFUSE_PUBLIC_KEY`/`LANGFUSE_SECRET_KEY` 를 시크릿으로 마스킹하고, 설정 요약에 “Langfuse 트레이싱 / 프로젝트(host)” 행을 표시합니다.
- **검증**: `./rclaw contract check`(lock 2.14.0·`.env.example` 문서화·생성물 drift) 통과, `go vet ./...`/`go test ./...` 통과, 변경한 Go 파일의 `gofmt -l` 클린, `ruff check src/` 통과. Langfuse 2.95.11 서버로의 실제 업로드와 실기 로봇 검증은 미실시입니다.

## 2026-11-18 — 대시보드에서 CLOiD 저장 지도 적용과 위치추정 시작

- **Added**: 대시보드 지도 패널에 지도 목록·`지도 적용 / 위치추정 시작`·`현재 위치로 초기 위치 설정`을 추가하고, `GET /api/localization`·`POST /api/localization/switch` API 를 추가했습니다. 전환은 202 로 접수하고 단일 워커 스레드가 `/switch_mode`(`lio_fr_system_msgs/srv/SwitchMode`)를 호출하며, 3D 맵 로드까지의 진행은 `/lio_node/status`(`loading_map`→`relocalizing_pose`→`loading_grid_map`→`ready`)로 표시합니다.
- **Added**: `src/lio_fr_system_msgs`(upstream `lio_fr_system_msgs` 와 와이어 호환 서브셋, `SwitchMode.srv` only)를 추가했습니다. `task_manager_msgs`·`tofu_msgs` 와 같은 vendored 인터페이스 방식이며, 필드 구성이 달라지면 type hash 불일치로 서비스 연결이 거부됩니다.
- **Changed**: 대시보드 노드에 `lio_status_topic`·`switch_mode_service`·`localization_map_dir`·`localization_map_names_json`·`switch_mode_timeout_sec`·`initialpose_covariance` 파라미터를 추가하고, launch 가 로봇 프로필(`<robot>_config.yaml`)의 `robo_claw_dashboard_node` 섹션을 대시보드 노드에도 전달하도록 했습니다. `cloid_config.yaml` 에 해당 섹션을 추가했습니다.
- **Changed**: `POST /api/initial_pose` 는 `/lio_node/status` 가 `mapping` 이면 발행 전에 거부합니다(CLOiD LIO 는 localization 모드에서만 `/initialpose` 를 소비). 공분산은 `initialpose_covariance`(기본 0.05)로 조정할 수 있습니다.
- **Changed**: 지도 이름은 `localization_map_names_json` allowlist(또는 `localization_map_dir` 하위 디렉터리)에 있는 값만 허용하고, 경로 구분자·`..`·공백이 들어간 이름은 거부합니다. `confirm=true` 없는 요청, 지도 목표 이동 lease 보유 중 요청, 이미 진행 중인 요청은 접수하지 않습니다.
- **검증**: `task lint` 통과. 신규 테스트는 도메인 `test_localization_mode.py` 47건, 서비스 `test_localization_switch_service.py` 11건·`test_localization_service.py` 9건, HTTP `test_localization_http.py` 9건, 디렉터리 스캔 `test_localization_map_dir.py` 3건, JS `test_localization_js.py` 18건이며, 대시보드 기존 테스트(`test_localization.py`·`test_service.py`·`test_http_router.py`·`test_http_handlers.py`·`test_map_goal_http.py`)와 함께 204건 통과했습니다. cloid2 실기에서 `/switch_mode` 호출·맵 교체 표시는 **미검증**이며, `lio_fr_system_msgs` 빌드와 지도 디렉터리 마운트가 배포 선행 조건입니다.

## 2026-11-18 — 정리 시연 모션 요청 직후 TCP/UDP cue 전송

- **Added**: 시연 모션 명령이 실제로 발행된 직후 설정된 외부 장비로 UTF-8 바이트를 **1회** 전송합니다(`cloid_demo_signal_*` 파라미터). `cleanup_demo`(모션 요청 직후)와 `tidy_home` 로컬 시연(`demo_motion_executed` 직후)이 같은 cue 를 쓰며, 목적지와 payload 는 로봇 프로필 값만 사용하고 LLM/요청 메시지로 바꿀 수 없습니다. 기본값은 **활성**이며 목적지는 시연 장비 `192.168.50.86:5005`, payload 는 `shoe pick`(개행 없음)입니다. `cloid_config.yaml` 에 같은 값을 명시해 두었고, 끄려면 `cloid_demo_signal_enabled: false` 로 둡니다.
- **Changed**: cue 전송·관측·로그 처리를 `skills/cleanup/signal.py`(`emit_demo_signal`)로 모아 두 경로가 같은 형식을 쓰도록 했습니다.
- **Fixed**: `tidy_home`의 `demo_motion_executed`가 `_PROCESSED_PLACE_STATUSES`에 없어 시연 실행이 `status=failed`로 표시되던 문제를 수정했습니다(처리 완료로 보고하고 "실제 물체 정리 완료 아님" 문구 유지).
- **Added**: 신발·신발장(`신발`, `신발장`, `shoe` 등) 시연 요청은 **모션 전에 지정한 절대 방위로 정렬**합니다(`cloid_demo_shoe_heading_deg`, map 프레임 기준 기본 **64.2°**, 빈 값이면 회전 안 함). 현재 yaw 와의 최단 차이를 계산해 Nav2 Spin 으로 회전하며, 현재 자세를 읽을 수 없으면 회전만 생략합니다. Nav2 `/spin` + 안전 게이트를 사용하고(CLOiD 는 직접 `/cmd_vel` Twist 미적용), 회전 실패 시 모션을 실행하지 않습니다(`demo_turn_failed`). 세 시연 경로(`cleanup_demo`, `tidy_home` 로컬 시연 도착 직후 실행, `tidy_home` LLM 결정 분기)가 같은 `cleanup/demo_pose.apply_before_demo` 진입점으로 동작·관측 문구가 동일합니다.
- **Fixed**: 시연 모션만 요청하고 끝나 tofu 의 `joint_motion_controller` 가 active 로 남아 다른 프로그램이 joint 를 제어하지 못하던 문제를 수정했습니다. 모션 길이만큼 기다린 뒤(`cloid_demo_stop_after_sec`, 기본 8.0초) `MotionCmd STOP` 을 1회 발행해 vendor 가 hold 컨트롤러로 복귀하도록 하고, **STOP 이후에 시연 cue(`shoe pick`)를 전송**합니다. 두 시연 경로(`cleanup_demo`, `tidy_home` 로컬 시연) 공통이며, STOP 실패는 시연 결과를 바꾸지 않고 `demo_stop` 결과·`demo_stop` 관측 단계로만 남깁니다.
- **Changed**: 동료·Maestro 시연 요청(`cleanup_demo`)도 장소 도착 후 사방 재관찰(`describe_surroundings` `capture_4way`)과 대상 재확인 게이트를 수행하지 않고, 검토된 시연 모션을 바로 요청합니다(신발·신발장은 90° 회전 후). 모션 목록·allowlist 검증, 안전 게이트, cue 전송은 그대로 유지합니다.
- **Changed**: 시연 allowlist와 `cleanup_demo`·`execute_cloid_motion` 스킬을 가진 로컬 시연 개체는 **장소 도착 직후 사방 회전 관찰과 정리 대상 확인을 건너뛰고 검토된 시연 모션을 바로 요청**합니다(관측 단계 `demo_motion`, cue 1회). 모션 목록·allowlist 에 실행 가능한 모션이 없으면 실행하지 않습니다. 일반 정리 로봇은 기존 4방향 관찰과 `needs_clarification`/`no_target` 판정을 유지합니다.
- **Added**: `skills/demo_signal/`(`protocol.py` 순수 설정·바이트 계약, `sender.py` 소켓 어댑터)를 추가했습니다. TCP 기본·UDP 선택, 개행은 `none`/`lf`/`crlf` 로만 붙이며 기본은 개행 없음입니다.
- **Changed**: `cleanup_demo` 결과에 `demo_signal`(`status`/`reason`/`bytes`/`protocol`/`host`/`port`)을 추가하고, 관측 패널에 `demo_signal` 단계를 기록합니다. 전송 실패·타임아웃은 시연 결과(`motion_requested`)를 바꾸지 않으며 재시도하지 않습니다. payload 원문과 서버 응답은 로그·결과에 남기지 않습니다.
- **Changed**: `cloid_config.yaml` 에 파라미터를 선언하고 주석 예시(`192.168.50.86:5005`, `shoe pick`, 개행 없음)를 추가했습니다. `docs/CLOiD_GUIDE.md`·`docs/SKILLS.md`·`docs/CLEANUP_EXPERIMENT_RUNBOOK.md` 에 설정·동작 계약과 도달성 점검 절차를 반영했습니다.
- **검증**: `test_demo_signal_protocol.py` 34건, `test_demo_signal_sender.py` 6건(loopback TCP/UDP 실제 바이트), `test_cleanup_demo_signal.py` 5건, `test_tidy_home_demo_signal.py` 8건(즉시 실행 3건·게이팅 1건·cue 2건·4방향 유지 1건·상태 매핑 1건), `test_demo_signal_sender.py` 기본값 활성/명시적 비활성 2건, `test_cleanup_demo_pose.py` 20건(매칭·절대 방위/최단 회전 계산·pose 없음 생략·회전 실패 fail-closed·두 경로 연동), 기존 `test_cleanup_demo_skill.py`·`test_tidy_home_*`·`test_cloid_motion_skill.py`·bringup 113건 통과. 실기 cue 수신과 로봇 컨테이너 도달성은 미검증입니다.

## 2026-11-18 — 지도 목표 진행률이 도착 후에도 갱신되지 않던 문제 수정

- **Fixed**: 지도 목표 이동이 성공했는데도 대시보드 진행률이 `20%`에 멈추고, 새로고침 후에만 `100%`로 바뀌던 문제를 수정했습니다. 에이전트가 `reached`를 먼저 보고한 시점(진행률 없음)과 대시보드 워커가 결과를 확정하기 전 기록(`running`, `progress=20`)이 병합되어 `reached + 20%` 기록이 만들어지고, 프런트가 그 종료 기록을 retire 하면서 뒤에 온 확정 기록(`progress=100`)을 버렸습니다(폴링 3초 주기에서 재현 확률이 높음).
- **Changed**: `agent_node/map_goal/tracker.py`는 `reached` 전이에서 진행률을 항상 `100`으로 고정합니다(증거에 부분 진행률이 적혀 있어도 동일).
- **Changed**: `domain/map_goal_records.py`의 `merge_records`는 진행률을 단조 증가로 병합하고, 결과가 `reached`면 `100`으로 확정합니다(로컬/에이전트 도착 순서와 무관).
- **Changed**: `web/assets/goal_picker.js`는 retire 를 "다른 요청의 재채택 차단"에만 쓰고, 표시 중인 같은 요청은 `updated_at` 최신성·신원(로봇/프레임/지도/좌표) 검사를 통과하면 계속 갱신합니다. `reached`는 진행률 값과 무관하게 100%로 표시합니다.
- **검증**: `task verify` 통과(unit-test 3334 passed, 3 skipped, 177 deselected; ruff check·format 통과). 신규 회귀 테스트는 agent `test_map_goal_lease_safety.py` 2건, dashboard `test_map_goal_domain.py` 3건, JS 러너 `goal_picker.js` 1건(41 checks)이며 로봇 재배포 후 실기 재검증은 미실시입니다.

## 2026-11-18 — ONNX Runtime 다운로드 404 대응, vendor 사본 보관

- **Fixed**: `docker build` 4단계(ONNX Runtime C++ SDK)가 `wget exit 8`(HTTP 404)로 실패하던 문제를 수정했습니다. 업스트림 `microsoft/onnxruntime` 릴리스 자산이 사라져 v1.19.2·v1.23.2의 x64/aarch64 tarball이 모두 404였습니다(DNS·프록시 문제 아님, 같은 시점 다른 GitHub 릴리스 자산은 200).
- **Added**: `vendor/onnxruntime-linux-x64-1.19.2.tgz`, `vendor/onnxruntime-linux-aarch64-1.19.2.tgz`를 저장소에 보관합니다. Dockerfile 4단계와 `scripts/setup_deps.sh`는 사본이 있으면 네트워크 없이 사용하고, 없을 때만 GitHub에서 받습니다.
- **Changed**: `docs/BUILD_TROUBLESHOOTING.md`에 다운로드 실패 진단·복구 절차(기존 이미지에서 SDK 추출, vendor 배치)를 추가하고, `docs/DOCKER_GUIDE.md`의 arm64 빌드 소요 설명을 사본 사용 기준으로 수정했습니다.
- **Fixed**: 7단계 rosdep 사전 COPY 목록에서 빠져 있던 `src/robo_claw_sim/package.xml`을 추가했습니다. 그동안 이 단계는 ONNX 단계 실패로 가려져 있었고, ONNX를 고치자 `robo_claw_bringup: Cannot locate rosdep definition for [robo_claw_sim]` 로 드러났습니다.
- **검증**: `former0045`(aarch64)에서 `task docker-build-native` 통과(로그 `ERROR` 0건, 이미지 `robo-claw:9a29e8a`/`:latest` 2.47GB 생성). 4단계 로그는 `Using vendored ONNX Runtime 1.19.2 (aarch64)` 이고, `install/robo_claw_vision/lib/robo_claw_vision/object_detector_node`의 `ldd` 결과가 `/usr/local/onnxruntime-linux-aarch64-1.19.2/lib/libonnxruntime.so.1` 을 가리킵니다.

## 2026-11-17 — 시뮬레이터 내비게이션 서버 토글, Nav2 병행 절차 문서화

- **Added**: 런치 인자 `serve_navigation`(기본 true)을 추가해 시뮬레이터 내장 내비게이션 액션 서버를 끌 수 있게 했습니다. 실제 Nav2를 붙일 때 액션 서버 이름 충돌(`/navigate_to_pose` 중복)을 피하기 위한 것입니다.
- **Added**: `docs/SIMULATION.md` §2.6 에 Nav2 병행 절차(내장 서버 off → nav2_bringup → 서버 1개 확인, `use_sim_time:=false`)를 정리했습니다.
- **검증**: `uv run pytest src/robo_claw_bringup/tests` 통과. 실제 Nav2 기동은 이 환경에서 미검증입니다.

## 2026-11-17 — MuJoCo 뷰어 기동 오류 수정, 시뮬 카메라 배선

- **Fixed**: `--viewer` 실행 시 `AttributeError: module 'mujoco' has no attribute 'viewer'` 로 죽던 문제를 수정했습니다. `mujoco.viewer` 는 하위 모듈이라 명시적으로 import 해야 하며, 이제 안내 메시지도 import 실패와 DISPLAY 실패를 구분합니다. 별도 설치(pip/apt)는 필요 없습니다(`mujoco` 패키지에 포함, glfw 사용).
- **Changed**: 런치에서 시뮬 카메라를 배선했습니다. `sim_publish_camera:=true` 면 시뮬레이터가 `camera_topic`(기본 `/sim/camera/image_raw`)으로 RGB를, `/sim/camera/depth/image_raw` 로 depth를 발행합니다. 내장 `object_detector_node` 가 구독하는 토픽과 일치합니다.
- **검증**: `from mujoco import viewer` import 확인, `uv run pytest src/robo_claw_sim/tests src/robo_claw_bringup/tests` 207 passed, `go build` 통과. 뷰어 실제 창과 카메라 표시는 디스플레이 세션에서 확인이 필요합니다.

## 2026-11-17 — rclaw·Taskfile 중복 정리

- **Removed**: `task sim-test-mujoco` 를 제거하고 `task sim-test -- --backend mujoco [경로]` 로 통합했습니다. 두 태스크가 같은 `sim_runner` 호출에서 `--backend` 유무만 달랐습니다.
- **Changed**: `task sim-check`/`sim-test` 설명을 현행 동작(백엔드 passthrough, Gazebo 불필요 점검)으로 수정했습니다.
- **Changed**: `rclaw sim|launch --engine` 도움말에 "Gazebo 제거로 auto/stub 동일(하위 호환용)"임을 명시했습니다. 플래그는 기존 스크립트 호환을 위해 유지합니다.
- **유지(의도적 중복)**: `sim_runner` 하네스(`task sim-test`)와 전체 스택(`rclaw sim`)은 대상이 다르고, `sim-check`/`sim-compare`/`sim-view` 태스크는 각각 단일 스크립트를 감싸는 얇은 래퍼라 중복이 아닙니다. `scripts/run_robo_claw_docker.sh` 와 `rclaw launch --docker` 는 CI 수동 실행용과 표준 경로로 역할이 달라 이번 범위에서 손대지 않았습니다.
- **검증**: `task --list` 로 태스크 4종(sim-check/sim-test/sim-compare/sim-view) 확인, `task sim-test -- --backend mujoco <시나리오>` 실행 시 `passed: true`, `go build`/`go test ./...` 통과.

## 2026-11-17 — 시뮬레이션 변경에 따른 기존 스크립트·런치 정합성 점검

- **Fixed**: `docs/SIMULATION.md` 의 `check_sim_deps.sh --engine stub` 안내를 제거했습니다(스크립트가 더 이상 `--engine` 을 받지 않음). `task sim-check` 설명도 Gazebo 대신 `nav2_msgs`·`vision_msgs`·`tf2_ros`·`robo_claw_sim` 점검으로 수정했습니다.
- **Changed**: `robo_claw_sim.launch.py` 상단 주석을 Gazebo 경로 제거 기준으로 정리하고, 런치 구조 테스트가 제거된 엔진명(`classic`)이 아니라 실제 거부 대상(`gz`)을 검증하도록 갱신했습니다.
- **점검 결과**: `sim/run_sim.sh`·`sim/common_env.sh`·`sim/jazzy`·`sim/humble`·`sim_engine:=gz` 참조는 저장소 전체에 남아 있지 않습니다. `scripts/`(preflight·docker·contract)·`Taskfile`·`validation/`·`robo_claw_cli/README.md` 에도 변경이 필요한 참조가 없음을 확인했습니다.
- **검증**: `uv run pytest src/robo_claw_bringup/tests` 113 passed, `ruff` 통과.

## 2026-11-17 — rclaw 시뮬레이션 시각화 플래그

- **Added**: `rclaw sim` 에 `--sim-backend kinematic|mujoco`, `--viz`, `--viewer` 플래그를 추가했습니다. 각각 `sim_backend`/`sim_viz`/`sim_viewer` 런치 인자로 전달되며, `--viewer` 는 `--sim-backend mujoco` 없이 쓰면 사용 오류로 중단합니다.
- **Added**: `launcher.NormalizeSimBackend` 와 단위 테스트(정규화·미지원 값 거부).
- **검증**: `go build`/`go vet`/`go test ./launcher ./cmd` 통과, `./rclaw sim --help` 에 세 플래그 노출, `./rclaw sim --viewer` 가 안내 오류로 중단됨을 확인했습니다. RViz 실제 화면은 디스플레이 세션에서 미검증입니다.

## 2026-11-17 — 시뮬레이터 시각화(RViz 마커·MuJoCo 뷰어)

- **Added**: `robo_claw_sim/viz.py`(순수 파이썬 마커 스펙)와 `sim_viz` 파라미터로 `/sim/world_markers`(`visualization_msgs/MarkerArray`)를 발행합니다. 로봇 footprint·장애물·객체를 RViz에서 바로 볼 수 있습니다.
- **Added**: RViz 설정 `src/robo_claw_bringup/config/sim.rviz`(Map/LaserScan/TF/MarkerArray/Camera/Depth), `scripts/sim_view.sh`, `task sim-view`. 시뮬레이터를 백그라운드로 띄우고 RViz를 엽니다(kinematic/mujoco 공통).
- **Added**: `viewer` 노드 파라미터 + `sim_viewer` 런치 인자로 MuJoCo 대화형 뷰어(`mujoco.viewer.launch_passive`)를 지원합니다. 매 물리 스텝마다 `sync()` 하며, DISPLAY가 없으면 안내와 함께 기동 시 오류를 냅니다.
- **Added**: `docs/SIMULATION.md` §2.5 시각화 절(RViz·MuJoCo 뷰어·Foxglove 안내).
- **Added**: `tests/test_viz.py`(마커 스펙).
- **검증**: `uv run pytest src/robo_claw_sim/tests src/robo_claw_bringup/tests` 207 passed, `ruff` 통과. RViz/MuJoCo 뷰어 실화면 확인은 디스플레이가 있는 세션에서 미검증입니다.

## 2026-11-17 — 검출 판정 종단 검증(Phase 3b 완료)

- **Fixed**: `sim_runner` 가 검출 결과를 판정에 반영하지 못하던 문제를 수정했습니다. 노드 속성(`last_detected_objects`)을 읽는 방식이 타이밍에 따라 빈 값이 되어, 러너가 `/object_detector_node/detections` 를 직접 구독해 클래스 ID를 수집하도록 바꿨습니다. `detect_seed`·`detect_false_negative_rate` 등 발행 조건과 무관하게 동작합니다.
- **Added**: 시나리오 `detect_basic.yaml`(정면 1.5m 이동 중 객체 검출 1건 기대). 목표가 시작 위치와 같으면 실행이 30ms 만에 끝나 tick 이 한 번도 돌지 않아 검출이 비는 것을 확인하고, 이동이 있는 목표로 바꿔 회귀 게이트에 넣었습니다.
- **검증**: `ros2 run robo_claw_sim sim_runner src/robo_claw_sim/scenarios/detect_basic.yaml` → `passed: true`, `elapsed_sec: 3.344`, `detected_objects: ["cup"]`. 노드 단독 확인에서도 `navigate_basic.yaml` 로드 시 `cup`·`bottle` Detection2D가 발행됨을 확인했습니다.
- **미착수**: 실제 ONNX 검출기(`robo_claw_vision`) 폐루프는 onnxruntime·YOLO 모델·C++ 노드 빌드와 GPU/CI skip 정책이 필요해 별도 작업으로 남깁니다.

## 2026-11-17 — 검출 판정 계약 추가(Phase 3b 기반)

- **Added**: 시나리오 `expect.detected_objects` 와 `RunResult.detected_objects`, `evaluate` 검출 실패 사유를 추가했습니다. 시뮬레이터가 마지막 tick 에 발행한 검출 클래스(`node.last_detected_objects`)를 판정에 반영합니다.
- **Added**: 테스트 2건(검출 실패/성공 판정, metrics 노출).
- **미해결**: 시뮬레이터의 정답 기반 검출 발행으로 기대 객체가 실제로 잡히도록 하는 카메라 FOV/가시성 튜닝이 남았습니다(객체를 3.2m 전방에 둔 시도에서 검출 0건). 실제 ONNX 검출기(`robo_claw_vision`) 폐루프는 onnxruntime·모델·C++ 노드 빌드가 필요해 미착수입니다.

## 2026-11-17 — Gazebo 시뮬레이션 경로 제거

- **Removed**: Gazebo 경로(`sim_engine:=gz`, turtlebot4/ros_gz)를 제거했습니다. 시뮬레이터는 Gazebo 없이 도는 `robo_claw_sim`(`sim_engine:=stub`)만 사용합니다. 런치의 Gazebo 분기와 `robot_model` 기반 TB4 include, `sim/jazzy` 런처·`sim/run_sim.sh`·`sim/common_env.sh`, `rclaw` 의 `gz` 엔진·Gazebo 전용 환경변수 주입(`applyGazeboSimEnv`), `rclaw kill` 의 `gz sim` 회수를 삭제했습니다.
- **Changed**: `sim_engine` 기본값을 `stub` 으로 바꾸고, `gz`/`classic`/`gazebo` 를 주면 안내 메시지와 함께 거부합니다. `--engine` 도움말은 `auto | stub` 로 줄었습니다.
- **Changed**: `scripts/check_sim_deps.sh` 는 Gazebo 패키지 대신 `nav2_msgs`·`vision_msgs`·`tf2_ros`·`robo_claw_sim` 존재만 점검합니다.
- **Changed**: README·`docs/SIMULATION.md`에서 Gazebo/T2 서술과 Gazebo 트러블슈팅(§7)을 삭제하고, Gazebo 제거 사실과 stub 단일 엔진 기준으로 정리했습니다.
- **검증**: `uv run pytest src/robo_claw_bringup/tests src/robo_claw_sim/tests` 203 passed, `robo_claw_cli` `go vet`/`go test ./...` 통과. Gazebo 실기동 검증은 대상 자체가 제거되어 수행하지 않았습니다.

## 2026-11-17 — MuJoCo 헤드 카메라 RGB-D 렌더(Phase 3)

- **Added**: 장면에 로봇 헤드 카메라(`head_cam`)를 추가하고, `MujocoBackend.render_camera()`로 RGB(uint8 HxWx3)와 depth(float32 HxW)를 오프스크린 렌더합니다. `MUJOCO_GL=egl`(GPU) 또는 `osmesa`(CPU)가 필요하며, 렌더러 생성 실패 시 안내 메시지와 함께 예외를 올립니다.
- **Added**: 시뮬레이터 노드 파라미터 `publish_camera`, `camera_topic`, `camera_depth_topic`, `camera_publish_every_n_ticks`. 렌더 실패 시 한 번 경고하고 카메라 발행만 끄며 시뮬레이션은 계속합니다. kinematic 백엔드에서 켜면 경고 후 무시합니다.
- **Added**: `tests/test_mujoco_camera.py` 4건(형상/타입, 장면 기하·깊이 유효성, 렌더러 재사용, kinematic 미지원). GL 백엔드가 없는 환경은 skip 합니다.
- **검증**: `MUJOCO_GL=egl` 로 노드를 띄워 `/camera/color/image_raw` 640x480, `/camera/depth/image_raw` 인코딩 `32FC1` 수신을 확인했습니다. `uv run pytest src/robo_claw_sim/tests` 90 passed. ONNX 검출기 폐루프 시나리오(검출 정확도 비교)는 다음 단계입니다.

## 2026-11-17 — 조작 액션 서버와 시나리오 파지 판정(Phase 2b)

- **Added**: `nodes/manipulation_servers.py` — `control_msgs/FollowJointTrajectory` 액션 서버. 궤적을 시뮬레이션 시간으로 샘플링해 백엔드 관절 목표로 넘기고, 종료 후 goal tolerance 를 검사해 성공/실패를 반환합니다. 조작 중 파지 성공 물체를 수집합니다. 노드 파라미터 `serve_manipulation`, `manipulation_action_name`(기본 `/sim_arm_controller/follow_joint_trajectory`), `manipulation_timeout_sec` 로 켭니다.
- **Added**: 시나리오 스키마에 `manipulation.points`(관절 목표 시퀀스)와 `expect.grasped_objects` 를 추가했습니다. `sim_runner` 가 궤적 goal 을 보내고 실행 후 노드의 파지 결과를 판정에 반영합니다. 조작 시나리오는 `serve_manipulation` 을 자동으로 켭니다.
- **Added**: 시나리오 `grasp_basic.yaml`(접근→폐합→들어올리기, `grasped_objects: [cup_1]`). `task sim-compare` 는 조작 시나리오를 기본 비교에서 제외합니다(kinematic 미지원).
- **Added**: 테스트 4건(조작 궤적 파싱, 파지 실패/성공 판정, points 정렬 검증).
- **검증**: `ros2 run robo_claw_sim sim_runner --backend mujoco .../grasp_basic.yaml` → `passed: true`, `grasped_objects: ["cup_1"]`, 충돌 0. `uv run pytest src/robo_claw_sim/tests` 86 passed. 실기 파지와의 상관 및 실제 조작 스택(스킬) 연동은 미검증입니다.

## 2026-11-17 — MuJoCo 백엔드 조작·파지 판정 기반(Phase 2a)

- **Added**: `backends/manipulation.py`에 3축 직교 슬라이더 팔(`arm_x`/`arm_y`/`arm_z`)과 평행 조 그리퍼(`gripper_joint`) 모델, `GraspState`, MJCF 조각 생성을 추가했습니다. 시나리오의 `objects`가 free body로 장면에 들어가 실제 접촉 대상이 됩니다.
- **Added**: `MujocoBackend`에 `set_joint_targets`/`joint_positions`/`grasp_state`/`object_pose`를 추가했습니다. 파지는 양쪽 조 접촉 + 조 간격 ≤ 물체 지름일 때 성립하고, 성립 후에는 조가 열릴 때까지 유지(히스테리시스)하며 물체를 말단에 붙여 운반하는 부착 근사(kinematic attach)를 씁니다.
- **Changed**: 관절 목표는 즉시 대입하지 않고 스텝당 0.02m씩 이동(위치 서보 근사)하도록 해 접촉이 순간적으로 소멸하지 않게 했습니다. 평면 주행 모델의 베이스 높이도 고정해 조작 기준 높이가 중력으로 흘러내리지 않게 했습니다.
- **Changed**: `kinematic` 백엔드에 조작 설정을 넘기면 지원하지 않는다는 오류로 중단합니다(조용히 무시하지 않음).
- **Added**: `tests/test_mujoco_manipulation.py` 8건(장면 구성, 초기 자세, 한계 포화, 파지 성공/실패 3종, 운반, 해제).
- **검증**: `uv run pytest src/robo_claw_sim/tests` 81 passed(조작 8건 포함). 조작 대상 관절·부착 근사는 백엔드 단위 테스트로만 검증했고, 실기 파지와의 상관 및 `FollowJointTrajectory` 액션 서버 연동은 미검증입니다.

## 2026-11-17 — 시뮬레이터 백엔드 판정 일치 검증(Phase 1)

- **Added**: 시나리오 5개(`navigate_three_goals`, `navigate_corridor`, `navigate_obstacle_field`, `navigate_small_room`, `navigate_scan_drop`)를 추가해 저장소 시나리오를 7개로 늘렸습니다. 목표 3개 연속 수행, 좁은 복도, 장애물 필드, 좁은 방 근접 주행, `/scan` 발행 중단 주입을 각각 다룹니다.
- **Changed**: `scripts/compare_sim_backends.sh`가 실행별 제한 시간(`RC_SIM_RUN_TIMEOUT`, 기본 240초)과 판정/도달 goal/주행거리 차이 요약을 출력하도록 확장했습니다. 판정 불일치·실행 오류가 있으면 exit 1입니다.
- **Fixed**: 시나리오가 목표에 도달하지 못해 하네스가 끝날 때 정리가 `navigate_timeout_sec`(기본 300초)까지 매달려 `task sim-test`/`sim-compare`가 멈추던 문제를 수정합니다. 러너가 노드 기동 시 `navigate_timeout_sec`를 시나리오 예산으로 넘겨, 액션 서버의 대기가 시나리오 시간을 넘지 않게 했습니다.
- **Added**: `tests/test_scenario.py`에 커밋된 시나리오 전체의 스키마·목표 도달 가능성(점유 위치 아님) 검사를 추가했습니다.
- **검증**: `task sim-compare` 결과 7개 시나리오 모두 두 백엔드에서 같은 판정(불일치 0건), 최대 주행거리 차이 0.5%, 평균 0.3%, 전체 약 5분. `uv run pytest src/robo_claw_sim/tests` 73 passed. 시나리오 배치 조정 전에는 `navigate_three_goals`가 kinematic에서 목표 3을 스치는 경로 때문에 실패하고 MuJoCo는 접촉 미끄러짐으로 통과해 판정이 갈렸으며(16.9% 거리 차), 목표/장애물 배치를 조정해 두 백엔드가 같은 결론을 내도록 했습니다.

## 2026-11-17 — 전용 시뮬레이터에 MuJoCo 백엔드 추가(Phase 0)

- **Added**: `robo_claw_sim` 에 교체 가능한 백엔드 계층(`backends/`)을 두고, MuJoCo 물리 백엔드를 추가합니다. 시나리오 YAML·판정·ROS 인터페이스는 두 백엔드가 공유하므로 같은 시나리오를 양쪽에서 돌려 비교할 수 있습니다. 기본값은 기존과 동일한 `kinematic`(외부 의존성 없음)이고 `mujoco` 는 선택입니다.
- **Added**: MuJoCo 세계는 시나리오에서 매 실행 MJCF 로 생성합니다(`backends/scene.py`). 별도 자산을 저장소에 두지 않아, 로봇/장애물 배치가 시나리오 파일 하나로 유지됩니다. 로봇은 free joint + 원기둥 베이스로 모델링하고 `cmd_vel` 을 물리 스텝마다 자유 관절 속도로 주입합니다(바퀴 마찰·서스펜션 튜닝 없이 재현성 유지). 접촉은 벽·장애물로 한정하고, 충돌 시 운동학 백엔드와 같은 규칙(카운트 후 남은 이동 폐기)을 씁니다. LaserScan 은 `mj_ray` 로 합성하며 로봇 body 는 광선에서 제외합니다.
- **Added**: `sim_runner --backend kinematic|mujoco`, launch 인자 `sim_backend`(기본 `kinematic`), `task sim-test -- --backend mujoco`, `task sim-compare`, `scripts/compare_sim_backends.sh`. `mujoco` 미설치 시 조용히 대체하지 않고 설치 명령과 함께 실패합니다.
- **Added**: 시나리오 `navigate_two_rooms.yaml`(벽+문 구조, 두 goal).
- **Added**: `mujoco >=3.2,<4` 를 optional extra `sim-mujoco` 로 선언하고 pytest 마커 `mujoco` 를 등록했습니다. 테스트 20건(장면 생성 6, 백엔드 계약 7, MuJoCo 백엔드 7)을 추가했습니다.
- **검증**: `task sim-compare` 로 두 백엔드 판정을 비교했습니다. `navigate_basic` kinematic 4.482m / mujoco 4.457m(11.8s / 13.4s), `navigate_two_rooms` 6.661m / 6.661m(15.4s / 17.3s)로 모두 통과했고 goal 은 2/2, 충돌 0으로 같았습니다. `uv run pytest src/robo_claw_sim/tests` 66 passed. Gazebo/Humble 경로는 변경하지 않았습니다.

## 2026-11-17 — 보조 스크립트 및 테스트 preflight 정리

- **Removed**: 저장소 내 호출·문서·테스트 참조가 없고, 현재 초기화 도구 외에는 `memory.semantic.json` 사용처가 없는 레거시 `scripts/compact_semantic_memory.py`를 제거합니다.
- **Fixed**: 테스트 preflight가 `task proto`의 9개 생성물(pb2, gRPC stub, pyi)을 모두 검사하도록 확장합니다. 로봇 초기화 스크립트의 직접 실행 권한과 `validation/reset_memory.sh`로 남아 있던 경로도 현행 `scripts/` 구조에 맞춥니다.
- **Moved**: 모델 다운로드와 proto 생성 스크립트를 `scripts/`로 옮기고 Taskfile·Dockerfile·문서·비전 노드 안내의 호출 경로를 갱신합니다. 모델 기본 저장 위치는 저장소 루트 `models/`로 유지합니다.
- **검증**: `task verify` 통과(단위 테스트 3,330건, 178건 제외). Preflight 회귀 테스트 10건, `task preflight`, `task --force proto`, 변경 셸 스크립트 `bash -n`, Ruff, `git diff --check`도 통과했습니다.

## 2026-11-17 — Humble(Gazebo Classic) 시뮬레이션 지원 제거

- **Removed**: `sim/humble/`(env·run_simulation)을 삭제하고, 시뮬레이션은 ROS 2 Jazzy(Gazebo Harmonic)와 Gazebo 불필요한 `stub` 엔진만 남깁니다. 두 Gazebo 스택(`gazebo_ros` Classic ↔ `ros_gz_sim` Harmonic)을 동시에 유지하려면 런치 분기·환경변수·의존성 점검이 배포판별로 갈라져야 하고, humble 쪽에서 런치가 조용히 잘못된 분기로 진행되는 문제가 반복되었습니다.
- **Changed**: `robo_claw_sim.launch.py` 의 `sim_engine` 기본값을 `classic` → `gz` 로 바꾸고 Gazebo Classic 분기를 제거합니다. 허용 엔진은 `gz`·`stub` 이며, 그 외 값은 `RuntimeError` 로 중단합니다. Gazebo 경로에서 `ROS_DISTRO` 가 jazzy 가 아니면 `ros_gz_sim` 부재로 늦게 실패하지 않고 시작 전에 오류로 멈춥니다.
- **Changed**: CLI(`rclaw sim`/`rclaw launch --sim`)에서 `--engine classic`/`gazebo` 를 안내 메시지와 함께 거부하고, `launcher.ValidateSimDistro` 로 jazzy 여부를 먼저 검증합니다. 배포판별 엔진 분기(`SimEngineForDistro`)와 humble 전용 환경변수 주입(`applyHumbleSimEnv`)은 삭제했습니다. Docker 모드 시뮬레이션은 이미지에 Gazebo가 없으므로 `--engine stub` 만 허용합니다.
- **Changed**: `sim/run_sim.sh`·`sim/common_env.sh`·`scripts/check_sim_deps.sh` 는 jazzy 외 배포판에서 안내 메시지와 함께 종료하고, 의존성 점검 엔진 목록에서 `classic` 을 제거합니다.
- **Fixed**: `rclaw kill` 의 시뮬레이터 회수 패턴에서 Gazebo Classic 전용 실행 파일(`gzserver`, `gzclient`, `spawn_entity.py`)을 없앱니다. `gz sim` 회수 동작은 그대로입니다.
- **검증**: `task verify`(preflight → lint → contract-check → unit-test) 통과, 마지막 테스트 실행은 `3295 passed, 178 deselected` 입니다. `robo_claw_cli` 의 `go build`/`go vet`/`go test ./...` 도 통과했습니다. 동작 확인: `./rclaw sim --engine classic|gazebo` 는 안내 메시지와 함께 거부되고, `ros2 launch robo_claw_bringup robo_claw_sim.launch.py --show-args` 의 `sim_engine` 기본값이 `gz` 이며, `ROS_DISTRO=humble` 로 `sim/run_sim.sh`·`sim/common_env.sh`·`scripts/check_sim_deps.sh` 를 실행하면 각각 오류로 중단합니다. Gazebo GUI 실기동과 humble 호스트 실행은 해당 환경이 없어 미검증입니다.

## 2026-11-17 — 문서 현행화 및 일회성 이슈 기록 통합

- **Changed**: API·Docker·로봇 설정·System 1·RAG·시뮬레이션·매니퓰레이션·대시보드·메신저 문서를 현재 구현과 설정 contract에 맞춥니다. 기술 문서의 기준 커밋을 갱신하고 작업 보고 성격의 문구를 제거합니다.
- **Changed**: Former Nav2·DDS 진단의 재사용 가능한 절차는 `former/FORMER_GUIDE.md`에, CLOiD EtherCAT 상태 점검은 `docs/CLOiD_GUIDE.md`에 통합합니다.
- **Removed**: Nav2 장애 조사 노트, 미적용 DDS 도메인 메모, 특정 장비 실측 라이선스 보고서를 삭제합니다. 실기 문 통과 검증이 완료된 것으로 간주하지 않습니다.
- **검증**: Markdown 상대 링크 검사에서 깨진 링크가 없고, `python3 scripts/validate_skill_catalog.py`에서 소스·문서 스킬 106개가 일치합니다. `python3 former/scripts/check_nav_params.py`는 PASS(2/2), `git diff --check`는 오류 없이 완료했습니다.

## 2026-11-17 — Gazebo 시뮬레이션 기동 실패 네 건(DDS 참여자 고갈·sim 시간 하트비트·고아 gz 서버·DDS 도메인 공유) 수정

- **Fixed**: `rclaw sim`(jazzy → `sim_engine:=gz`)으로 TurtleBot4 Gazebo를 띄우면 노드 대부분이 `Failed to find a free participant index for domain 0` / `rmw_create_node: failed to create domain` 로 `-6` abort 하던 문제를 수정합니다. CycloneDDS의 참여자 자동 인덱스 범위(실측 32개)를 TB4 Gazebo 기동 노드 수(50개 이상)가 넘기 때문입니다. `launcher.CycloneDdsUri`(`dds.go`)를 추가해 `Discovery/MaxAutoParticipantIndex=200` 을 항상 포함하도록 하고, `rclaw run/sim`·humble 시뮬 env·`Dockerfile`·`sim/humble/env.sh` 가 같은 값을 쓰게 통일했습니다. 같은 해결책이 `sim/jazzy/cyclonedds_config.xml` 에만 있고 `sim/jazzy/env.sh` 에서 주석 처리되어 실제로는 적용되지 않던 상태였습니다.
- **Fixed**: 위 오류의 파생으로 `clock_bridge` 가 죽어 `controller_manager: No clock received` 가 반복되고 `use_sim_time` 노드가 정지하던 연쇄 실패가 함께 사라집니다.
- **Fixed**: gz 시뮬레이션에서 에이전트가 약 80초 뒤 `Agent heartbeat missing for 30.0s after recovery attempt; terminating` 으로 스스로 종료하던 문제를 수정합니다. 상태 하트비트는 ROS 타이머(1Hz, sim 시간)로 나가는데 워치독은 벽시계로 30초를 재서, Gazebo 실시간 배율이 낮은 초기화 구간에서 정상 동작을 무음으로 오판했습니다. `clock_for_node` 가 `use_sim_time` 일 때 노드 시계를 쓰도록 하고 `main()` 이 이를 주입합니다. 실기기는 두 시계가 같아 동작이 바뀌지 않습니다.
- **Fixed**: 이전 실행이 남긴 `gz sim server` 가 회수되지 않아 다음 실행이 `Requesting list of world names` 만 반복하며 멈추던 문제를 수정합니다. `gz sim` 은 GUI/server 를 각각 **새 프로세스 그룹**으로 띄우므로 런치 프로세스 그룹을 정리해도 살아남고 부모가 systemd 로 바뀝니다. 두 개의 gz 서버가 같은 파티션에 뜨면 `ros_gz_sim create` 가 월드 목록을 받지 못해 로봇 스폰·컨트롤러 기동·토픽이 전부 멈춥니다. `KillSimRuntimeProcs` 를 추가해 `rclaw sim` 실행 전후와 `rclaw kill` 에서 `gz sim`·`gzserver`·`gzclient`·`spawn_entity.py` 를 회수하도록 했습니다. `gz` 는 프로세스 타이틀을 `"gz sim server"` 처럼 한 덩어리로 바꿔치기하므로(argv[0] 에 공백 포함) argv[0] 을 공백으로 다시 나눠 비교합니다.
- **Fixed**: 시뮬레이션이 실기기와 같은 DDS 도메인(기본 0)을 쓰면서 사무실 LAN 참여자와 섞여 `ddsi_udp_conn_write to udp/10.177.17.218:7497 failed with retcode -58` 가 고속 카메라 토픽에서 폭주하던 문제를 수정합니다. 실패 포트가 `7400 + 250*domain + 2*index + 1` 규칙의 참여자 인덱스 48 이었고, 인터페이스 바인딩이 다른 참여자가 같은 인덱스를 잡아 한쪽 locator 가 도달 불가한 상태였습니다. `rclaw` 가 시뮬레이션을 전용 도메인(기본 42, `RC_SIM_DOMAIN_ID`)으로 격리하고, `ROS_DOMAIN_ID`·`CYCLONEDDS_URI` 를 사용자가 지정하면 그대로 존중합니다. 실기기 도메인과 분리되므로 시뮬레이션 에이전트가 실로봇의 액션/토픽을 발견하는 위험도 함께 제거됩니다. loopback 전용 바인딩도 시험했으나 외부 `ros2` CLI/대시보드 어댑터가 시뮬레이션 그래프를 보지 못하고 실패 로그가 7096건으로 늘어 채택하지 않았습니다(간섭 방지는 도메인 격리로 처리).
- **Added**: `docs/SIMULATION.md` §7 트러블슈팅(Gazebo 경로에서 관측된 실패 2종과 무해한 경고 3종)을 추가합니다.
- **검증**: 재현 4건(같은 도메인 16/32/48개 프로세스로 참여자 한도 확인 → 기본 설정 32개 성공, 상한 200 지정 시 48개 전부 성공). Go 테스트 2개(URI에 상한·watermark 포함/미포함)와 하트비트 테스트 4개(시계 선택 3, sim 시간 하트비트 오탐 방지 1) 추가, `go test ./...`·`go vet`·해당 pytest 통과. `./rclaw sim --engine gz` 를 150초 실행한 재시험에서 participant 오류 0, 사망 프로세스 0, heartbeat 종료 0, `agent_node`·`channel_node`·`discovery_node`·`object_detector_node` 유지와 `/clock` 수신을 확인했습니다. 고아 gz 서버 재현 상태에서 `rclaw kill` 이 `gz sim server` 2개를 회수하고 잔여 0건이 됨을 확인했고, 이어진 `./rclaw sim` 실행에서 스폰 성공 2건(로봇·도크), 월드 목록 재시도 2회(정상 1회씩), 노드 유지, 종료 후 잔여 프로세스 0건을 확인했습니다. Go 테스트 8개를 추가했습니다(시뮬레이터 argv 패턴 15케이스·title 형식 포함, 자기/조상 제외, 프로세스 정리 대상 선택, 시뮬레이션 도메인 해석·env 주입, DDS URI 참여자 상한). 도메인 격리 후 `./rclaw sim` 을 150초 실행한 재시험에서 DDS 쓰기 실패 0건(60초 관찰), 외부 도메인 42 셸에서 노드 6개 조회, 스폰 성공 2건, 참여자/heartbeat/사망 오류 0건, 종료 후 잔여 프로세스 0건을 확인했습니다. 남은 ERROR는 TB4 설정상 무해한 2건(제어 주기 경고, 기동 초기 서비스 미준비)뿐입니다.

## 2026-11-17 — 프로세스 정리 로직이 도구·셸을 죽이던 문제와 런치 고아 노드 수정

- **Fixed**: `rclaw run`/`rclaw sim`/`rclaw kill` 의 정리 로직이 RoboClaw 와 무관한 프로세스를 종료하던 문제를 수정합니다. 이전에는 `pkill -9 -f <노드명>` 으로 전체 명령줄 문자열을 매칭해 해당 문자열을 인자로 가진 셸·래퍼까지 죽였고, `lsof -t -i:<포트>` 로 찾은 점유 프로세스를 무조건 `kill -9` 했습니다. 후자는 50052 를 사용하는 pi-bot-connect(코딩 에이전트)를 즉시 종료시켜, 에이전트가 스스로 실행한 `rclaw sim` 이 자기 자신을 SIGKILL 로 죽이는 경로였습니다(SIGKILL 은 잡을 수 없어 크래시 로그·메시지 없이 세션이 tool call 도중 끊김).
- **Changed**: 정리 대상 판별을 명령줄 부분 문자열이 아니라 실행 파일/인자 basename 비교로 바꿉니다(`kill_targets.go`). 노드 실행 파일 이름과 RoboClaw launch 파일만 대상으로 삼고, 셸·`pi`·`rclaw`·`ollama` 등 래퍼는 `neverKillExecutables` 로 제외하며, 자기 자신과 조상 프로세스는 항상 보호합니다. 포트 점유 프로세스는 RoboClaw 프로세스로 판별될 때만 종료하고, 아니면 경고만 남기고 그대로 둡니다. `rclaw kill` 대상에 `sim_node` 를 추가했습니다.
- **Fixed**: 런치가 노드를 일부 기동한 뒤 예외로 종료하면 이미 시작된 노드가 고아 프로세스로 남던 문제를 수정합니다. `runLaunchProcess`(`launch_process.go`)가 런치를 별도 세션/프로세스 그룹에서 실행하고, 정상·비정상 종료 모두 SIGTERM → SIGKILL 로 그룹 전체를 회수합니다(`SIGINT`/`SIGTERM` 은 그룹으로 전달). 고아는 부모가 init 으로 바뀌어 PPid 추적으로 찾을 수 없으므로 그룹 단위 정리가 필요합니다.
- **검증**: Go 단위 테스트 10개를 추가했습니다(노드/런치 파일 매칭 11개 케이스, 셸·에이전트 제외, self/조상 보호, 포트 점유자 필터, 런치 실패·성공 후 그룹 정리, 세션 분리, SIGTERM 무시 프로세스의 SIGKILL 승격). `task test-cli`(`go test ./...`)·`go vet ./...` 통과. 실제 `rclaw sim --engine stub` 재실행에서 50052 점유 pi(PID 333679)를 건너뛰고 계속 동작함을 확인했고, 런치 실패 후 고아 `sim_node` 0건을 확인했습니다. Gazebo 경로는 이 호스트에 미설치라 미검증입니다.
- **Fixed**: `sim_engine:=stub` 이 동작하지 않던 런치 구조 결함 2건을 수정합니다. `robo_claw_sim.launch.py` 의 엔진 분기가 `sim_engine == "gz"` … `else`(classic) 였기 때문에 stub 에서도 `turtlebot3_gazebo`/`gazebo_ros` 를 찾다가 `package 'turtlebot3_gazebo' not found` 로 런치 전체가 종료되었습니다. 분기를 `elif sim_engine == "classic"` 으로 명시하고, 같은 파일이 `robo_claw.launch.py` include 에 넘기면서 선언하지 않던 `robot_description_file` 인자를 추가합니다(`launch configuration 'robot_description_file' does not exist` 로 죽던 지점).
- **Fixed**: stub 엔진에서 하위 스택에 `use_sim_time:=true` 가 전달되어 모든 노드의 ROS 타이머가 멈추고, 30초 뒤 heartbeat watchdog 이 에이전트 노드를 종료하던 문제를 수정합니다. `sim_engine:=stub` 의 `sim_node` 는 실시간(20Hz)으로 동작하고 `/clock` 을 발행하지 않으므로 하위 스택에는 `use_sim_time:=false` 를 넘깁니다.
- **Added**: 런치 구조 계약 테스트 4개(`test_sim_launch_structure.py`). 엔진 분기의 bare `else` 가 Gazebo Classic 자산을 요구하지 않는지(AST), `sim_engine:=stub` 으로 `launch_setup` 을 평가해도 Gazebo 런치가 섞이지 않는지, include 에 넘기는 `LaunchConfiguration` 이 부모 런치 파일에서 선언되는지(부모 컨텍스트에서 평가되므로), stub 이 `use_sim_time:=false` 를 전달하는지 검증합니다. `pytest src/robo_claw_bringup/tests` 107 passed. `rclaw sim --engine stub` 재 실행에서 `sim_node`·`agent_node`·`discovery_node`·`channel_node`·`object_detector_node` 5개 노드가 50초간 유지되고(heartbeat 종료 0, 노드 사망 0), 종료 후 고아 노드 0건을 확인했습니다. Gazebo(classic/gz) 경로는 이 호스트에 미설치라 미검증입니다.
- **Changed**: 시뮬레이션 엔진을 CLI 에서 직접 고를 수 있게 합니다. `rclaw sim`/`rclaw launch --sim` 에 `--engine auto|stub|gz|classic` 과 `--scenario <yaml>` 을 추가하고, 값 정규화·검증(`NormalizeSimEngine`)과 배포판 기본값 해석(`ResolveSimEngine`)을 `BuildSimArgs` 와 공유합니다. `--engine`/`--scenario` 를 `--sim` 없이 주면 설정 동기화 전에 사용 오류로 중단합니다. `--engine stub` 은 Gazebo 전용 환경변수(`GZ_SIM_RESOURCE_PATH`, 소프트웨어 렌더링)를 주입하지 않습니다.
- **Fixed**: `rclaw sim` 이 존재하지 않는 `install/.../share/robo_claw_bringup/models` 를 `GZ_SIM_RESOURCE_PATH` 로 넣던 문제를 수정합니다(사용자가 지정한 값만 전달). `rclaw launch --sim` 의 jazzy 분기도 같은 문제와 `~/.gz/sim/` 무단 삭제를 갖고 있어 `RC_SIM_RESET_GZ_CACHE=1` 옵트인으로 맞췄습니다.
- **검증**: Go 테스트 8개(엔진 정규화 8케이스, 명시값·auto·오탁값 해석, stub 인자 생성, 시나리오 미지정 시 미전달). `go test ./...`·`go vet ./...`·`task test-cli` 통과. `./rclaw sim --engine stub --scenario src/robo_claw_sim/scenarios/navigate_basic.yaml` 실행에서 `robo_claw_sim_node`·`agent_node`·`channel_node`·`discovery_node` 기동과 `/navigate_to_pose`·`/spin`·`/follow_waypoints` 노출, SIGINT 후 남은 노드 0건을 확인했습니다. `rclaw launch ... --sim --engine stub` 실기동은 설정 서버(10.159.172.74) 접근 불가와 로컬 캐시 부재로 미검증(인자 생성은 단위 테스트로 검증)입니다.

## 2026-11-16 — Gazebo 없는 전용 시뮬레이터 도입과 시뮬레이션 구조 결함 수정

- **Added**: `robo_claw_sim` 패키지로 RoboClaw 전용 시뮬레이터를 추가합니다. 세계 모델·LaserScan/지도/검출 합성·시나리오 판정은 ROS 비의존 순수 파이썬으로, ROS 계층(노드·액션 서버)은 `nodes/` 아래로 분리합니다. `robo_claw_core`가 `ros2_control`을 쓰지 않고 `cmd_vel` 발행 + `/joint_states` 구독만 하므로 물리 엔진 없이 폐루프 검증이 가능합니다. `/odom`, `/scan`, `/imu`, `/map`(TRANSIENT_LOCAL), `/battery_state`, `/joint_states`, `/amcl_pose`, `/detections` 발행과 `/navigate_to_pose`·`/spin`·`/follow_waypoints` 액션 서버를 제공하며, `map`→`odom`→`base_link` TF로 위치추정을 대체합니다.
- **Added**: 시나리오 YAML 스키마(`world`/`objects`/`goals`/`expect`/`injections`)와 판정 모듈(`scenario.evaluate`). 객체의 `class_id`가 검출 정답으로 쓰이고, `scan_drop`·`imu_drop`·`battery_drain`·`nav_reject`·`nav_abort` 실패 주입을 지원합니다. `task sim-test`가 `navigate_basic` 시나리오를 실행합니다.
- **Added**: `sim_engine:=stub` 런치 분기. Gazebo 없이 `robo_claw_sim` 노드만으로 전체 스택을 기동하며, `run_core:=true`로 `robo_claw_core`까지 포함할 수 있습니다. `robo_claw_bringup`이 `robo_claw_sim`을 `exec_depend`로 선언합니다.
- **Fixed**: jazzy에서 `--nav2`/`--slam`이 무동작이던 문제를 수정합니다. `turtlebot4_gz.launch.py`가 선언한 인자는 `namespace`/`rviz`/`world`/`model`/pose 뿐이어서 `nav2`·`slam`·`localization`·`map`·`params_file`이 launch 단계에서 조용히 무시되었습니다. `turtlebot4_navigation`의 `localization`/`slam`/`nav2` 런치를 직접 include하도록 바꾸고, `nav2_params_gz.yaml`의 `robot_model_type`을 jazzy 플러그인 이름(`nav2_amcl::DifferentialMotionModel`)으로 고칩니다.
- **Fixed**: `rclaw sim`이 `sim_engine`을 전달하지 않아 launch 기본값(`classic`)이 적용되고, gazebo_ros가 없는 jazzy 호스트에서 즉사하던 문제를 수정합니다. `DetectRosDistro`/`SimEngineForDistro` 헬퍼와 `BuildSimArgs`가 같은 규칙을 사용하며, 사용자가 `sim_engine:=`을 직접 주면 덮어쓰지 않습니다.
- **Fixed**: 진입점별 ROS 배포판 감지 순서가 반대이던 문제(`sim/run_sim.sh`는 jazzy 우선, `run_in_ros_env.sh`는 humble 우선)를 humble 우선으로 통일합니다. `sim/jazzy/env.sh`의 존재하지 않는 `GZ_SIM_RESOURCE_PATH`(install 경로에 models 디렉터리가 없음)와 선행 `:` 로 CWD가 리소스 경로에 섞이던 문제도 제거합니다. 매 실행 `~/.gz/sim/`을 삭제하던 동작은 `RC_SIM_RESET_GZ_CACHE=1` 옵트인으로 바꿉니다.
- **Added**: `scripts/check_sim_deps.sh`(+`task sim-check`). Gazebo 패키지 이름이 배포판마다 달라(`gazebo_ros` vs `ros_gz_sim`) `package.xml`에 한쪽만 선언하면 다른 배포판에서 rosdep 해석이 실패하므로, 현재 배포판 기준 누락 패키지와 설치 명령을 출력합니다.
- **검증**: 신규 테스트 41개(세계 모델·제어기·센서 합성·시나리오 판정·ROS 폐루프)와 런치 구조 계약 테스트 7개. `task sim-test` 통과(목표 2개 도달, 충돌 0, 11.8초). Gazebo/humble 경로는 이 호스트에 미설치라 미검증입니다.

## 2026-11-16 — JS 테스트 침묵 skip 제거와 이미지 도구 정책 명시

- **Fixed**: 대시보드 표시 로직 테스트가 `node` 부재 시 조용히 skip 되던 문제를 보완합니다. 런타임 Docker 이미지에는 node 가 없어 34개 JS 테스트가 skip 되는데, 출력만 보면 "통과" 로 읽힙니다. 공용 가드(`tests/_js_node.py`)를 추가해 `RC_REQUIRE_JS_TESTS` 가 켜져 있으면 skip 대신 실패하도록 했고, `task unit-test`·`task verify` 가 이 값을 켜고 실행합니다.
- **Changed**: 런타임 이미지는 실행 전용으로 유지합니다(node·`task`·`uv`·`ruff` 미포함). 검증 게이트는 호스트/CI 에서 `task verify` 로 실행합니다. `docs/DOCKER_GUIDE.md` 에 이미지에 없는 도구와 영향, `AGENTS.md` §5 와 `validation/README.md` 에 node 요구사항을 명시합니다.
- **검증**: 가드 테스트 7개(skip/fail 분기, 값 파싱), node 를 PATH 에서 제거한 상태에서 `RC_REQUIRE_JS_TESTS=1` 이면 10개 실패·미설정이면 15개 skip 임을 확인. `task verify` 3245 passed.

## 2026-11-16 — 동료 메시지 출처 인증과 pose 자세 검증

- **Fixed**: `PeerMessage` ROS 서비스에 출처 인증을 추가합니다. gRPC 계층은 peer 토큰을 검증하지만 이 로컬 ROS 서비스는 검증을 우회해, 같은 DDS 도메인의 다른 노드가 임의의 `peer_name` 을 신고해 협동 인박스에 메시지를 넣을 수 있었습니다. `PeerMessage.srv` 에 `auth_token` 을 추가하고 채널 노드가 주입하면, 에이전트가 SHA-256 다이제스트 상수 시간 비교로 검증합니다. 불일치·누락 메시지는 인박스에 넣지 않고 저널에 `reason=peer_token_missing|peer_token_mismatch` 로 남깁니다.
- **Changed**: 인증 토큰은 **기존 `GRPC_PEER_TOKEN` 을 그대로 사용**합니다. 토큰을 늘리면 다른 팀과 협업할 때 배포·회전 관리가 어려워지므로 별도 env 를 만들지 않았습니다. 내부 경로에만 다른 값을 쓰려면 launch 에서 `peer_message_token` 파라미터로 덮어씁니다(기본값 = `GRPC_PEER_TOKEN`). 토큰이 없으면 기동 시 경고를 남기고 검증하지 않습니다(하위 호환).
- **Added**: peer별 원격 스킬 스코프 `remote_allowed_skills_by_peer_json`. 전역 원격 allowlist 와의 교집합만 허용하므로 스코프가 권한을 넓힐 수 없고, 빈 목록(`[]`)이면 해당 peer 는 어떤 스킬도 위임할 수 없습니다.
- **Fixed**: AGX pose 도달 판정이 위치만 비교해 자세가 크게 틀려도 "도달"로 보고하던 문제를 보완합니다. 자세 오차를 `orientation_error_rad` 로 보고하고, `manipulation_agx_pose_orientation_tolerance_rad`(기본 0)를 설정하면 자세도 도달 조건에 포함합니다. 위치만 확인한 이동은 완료 메시지에 `자세 오차 …, 미검증`을 덧붙입니다.
- **Fixed**: `arm_pose`·`move_joints`·`move_pose`·`open/close_gripper`·`head_pan_tilt` 실패에 `failed_stage`·`partial_execution`·`executed_steps` 를 추가해 `grasp`/`place` 와 보고 형식을 맞추고, 드라이버의 예상 밖 예외를 스킬 경계에서 구조화된 실패로 변환합니다.
- **검증**: 신규 테스트 34개(peer 인증·스코프 18, 토큰 출처 3, pose 자세 7, 실패 보고 3, 그 외 3). `task verify` 통과(3232 passed). 재빌드가 필요한 인터페이스 변경(`PeerMessage.srv` 포함)입니다. 실제 다중 로봇 환경·실기 로봇 명령은 미검증입니다.

## 2026-11-16 — 대시보드 대형 파일 분리와 단일 검증 게이트

- **Changed**: `application/scenario_runner.py`(1258줄)를 책임별 4개 모듈로 나눕니다. `scenario_config`(설정 검증·정규화·CLI 기본값), `scenario_remote`(원격 조회·캐시·상태 문구), `scenario_steps`(10개 step 핸들러), `scenario_runner`(실행 세션·스레드·보고서). `scenario_runner` 가 `ScenarioConfig`·`parse_user_server_config`·`normalize_host_entry`·`resolve_cli_config_defaults` 를 재노출해 기존 import 경로를 유지합니다.
- **Changed**: `web/assets/app.js`(1283줄)에서 표시용 순수 함수를 `render_utils.js`·`snapshot_view.js`·`scenario_view.js` 로 분리하고 `web/index.html` 로드 순서를 갱신합니다. `app.js` 는 DOM 배선과 패널 상태만 담당합니다. 이전에는 정적 정규식 검사만 있던 시나리오 표/배너 렌더를 `node` 실행 테스트로 검증합니다.
- **Fixed**: 상태 배너가 서버가 보낸 알 수 없는 `state` 문자열을 이스케이프 없이 HTML 로 넣던 문제를 수정합니다(`escapeHtml` 적용). 표 행 템플릿의 이스케이프 적용도 실행 테스트로 고정합니다.
- **Added**: 커밋/CI 단일 게이트 `task verify`(preflight → lint → contract-check → unit-test)를 추가하고 AGENTS.md §5 에 기록합니다.
- **검증**: 분리 전후 동작 동등성을 차등 검증했습니다(10개 설정 시나리오 × 조회·동기화·보고서·step 14종 → 응답 JSON·fetcher URL/헤더/타임아웃·캐시 파일 동일, JS 는 구/신 `app.js` DOMContentLoaded 출력 5030바이트 동일). `task verify` 통과(3232 passed/169 deselected, lint·contract-check 포함). `adapters/ros_adapter.py`(689줄)는 rclpy 그래프 의존이 커 동작 불변 증명 비용이 높아 분리하지 않았습니다.

## 2026-11-16 — 안전 가드 보강과 품질 게이트 복구

- **Fixed**: 비상 정지가 매니퓰레이션 경로를 차단하지 않던 문제를 수정합니다. `MoveItManipulationRuntime`이 팔·그리퍼·헤드 명령을 백엔드로 넘기기 전에 `_emergency_stop_latched`/`is_emergency_stopped()`를 검사하고, 스킬 결과에 `stopped_by=emergency_stop`·`failure_reason=emergency_stop_active`를 싣습니다. 이전에는 `emergency_stop`이 `/cmd_vel` 정지와 Nav2 cancel만 수행해 래치 후에도 팔 명령이 발행됐습니다.
- **Fixed**: 조인트 한계 검증을 fail-closed로 바꿉니다. 관절 값을 지정하는 명령(`move_joints`, 그리퍼 preset, 조인트 맵이 정의된 named pose)은 `ROBOT_LIMITS.json`이 없으면 실행하지 않고 `failure_reason=robot_limits_missing`으로 실패합니다(`ManipulationLimitsUnavailableError`). 근거 데이터 없이 통과시키던 이전 동작을 제거했습니다. MoveIt 측 named pose는 URDF/MoveIt 한계로 검증되므로 차단 대상이 아닙니다.
- **Fixed**: 대시보드 `POST /api/scenarios/sync`의 권한을 `readonly`에서 `control`로 올립니다. 이 경로는 사용자가 입력한 호스트로 대시보드가 직접 HTTP 요청을 보내는 유일한 지점이었습니다. `config_server_allowlist` 파라미터로 허용 호스트를 고정할 수 있고, 링크로컬·클라우드 메타데이터 주소(`169.254.0.0/16`, `metadata.google.internal`, `fd00:ec2::254`)는 허용 목록과 무관하게 항상 거부합니다.
- **Fixed**: Maestro 관제 중 자율협동 우회를 차단합니다. 루프가 매 사이클 `MAESTRO_ENABLED`를 재확인해 `reason=maestro_control_active`로 세션을 종료하고, `_send_to_peer`/`_execute_task`도 같은 검사를 거칩니다. 기존에는 시작 시점 검사만 있어 런타임에 관제가 켜지면 실행 중인 루프가 계속 협업했습니다.
- **Fixed**: `coordinate_peer_task`의 `max_retries`(0~2)와 `timeout_sec`(0~300초)를 검증·상한 처리하고, `total_budget_sec`(기본 600초, 1~1800초) 전체 예산을 추가합니다. 이전에는 `int()`/`float()` 직접 변환이라 비정수 입력이 예외로 번지고 재시도 상한이 없었습니다.
- **Fixed**: Maestro fleet connector의 무한 성장·무제한 대기를 제거합니다. `CommandJournal`에 행 상한(5000)과 insert 시 prune, `undelivered()` 상한(500)을 두고, 명령 deadline을 1~600초로 클램프(누락 시 60초), 동시 명령 상한(32, `emergency_stop`/`cancel_task`는 예외), reconnect 시도 상한(20)과 backoff 캡(30초), disconnect 대기 상한(30초)을 적용합니다.
- **Changed**: `task lint`에 `ruff format --check src/`를 포함하고, 저장소 전체 Python 소스를 `ruff format`으로 정렬합니다(141개 파일, 포맷만 변경). `E501` ignore의 전제("line-length는 formatter가 담당")를 실제 게이트로 만족시키기 위함입니다. `task unit-test`는 `task preflight`를 먼저 실행해 빌드 산출물·proto 생성물 누락을 코드 오류로 오해하지 않도록 안내합니다.
- **Changed**: `pyproject.toml` ↔ `Dockerfile` 역방향 의존성 검사를 `scripts/check_docker_deps.py`에 추가합니다. Dockerfile에 `pytest-asyncio`를 추가해 이미지 안에서 async 테스트가 수집 실패하지 않게 하고, `opencv-python`은 ROS `cv_bridge`/`python3-opencv` 제공 사실을 `PROJECT_ONLY`에 사유와 함께 등록합니다.
- **Fixed**: `prompts.py`와 `SKILLS.former*.md`의 중복 강제 표현 3건을 정리해 프롬프트 톤 게이트(`check_prompt_tone.py`, 한도 10)를 다시 통과시킵니다. 기준 커밋에서 재현되던 `test_manipulation_grasp_place.py` 10개 실패는 메모리 fake의 `get_object_location` 시그니처(`include_objects`) 미반영이 원인이었으며 대역을 실제 API에 맞춰 해소했습니다.
- **Removed**: 규칙 위반 문서를 정리합니다. 미구현 설계안·중복 구조 문서·생성물을 삭제하고, 당시의 이슈 기록과 요청 흐름 가이드를 README 상세 가이드 표에 등록합니다. `AGENTS.md` 패키지 표에 `robo_claw_dashboard`·`robo_claw_cli`·`tofu_msgs`·`task_manager_msgs`를 추가합니다.
- **검증**: `ruff check`·`ruff format --check`·스킬 카탈로그·프롬프트 톤·Dockerfile 의존성·`go vet` 통과, `rclaw contract check` 3항목 통과. 단위 테스트 3137 passed/167 deselected(agent·channel·discovery·grpc·dashboard·bringup, `-m "not ros2 and not hardware"`). 선별 컬럼 빌드(`robo_claw_msgs`·`task_manager_msgs`·`tofu_msgs`·`robo_claw_core`·agent·channel·discovery·grpc·dashboard·bringup) 완료. 실기 로봇 명령·실제 Maestro 연결·대시보드 브라우저 확인은 미검증입니다.

## 2026-11-12 — CLOiD latched 지도 freshness 차단 수정

- **Fixed**: `map_is_static=false` 갱신형 지도에 적용하던 10초 stamp freshness 상한이 latched(transient-local) 맵까지 차단해 CLOiD `/lio/grid_map`을 "수신 불가"로 실패시키던 문제를 수정합니다. CLOiD `grid_map_node`는 맵을 1회 발행한 뒤 stamp를 갱신하지 않으므로 정지 상태에서 stamp가 수 시간 과거로 남아 모든 지도 스킬이 timeout 됐습니다. latched 맵은 stamp와 관계없이 수용하고 freshness는 volatile 스트림에만 적용합니다.
- **Added**: `capture_map`·`get_map_visual`의 `map_metadata.map_age_sec`에 맵 나이를 보고합니다.
- **Changed**: `wait_for_message`의 `fresh_transient_local` 파라미터와 `map_messages.map_is_static` 헬퍼를 제거합니다. `map_is_static` ROS 파라미터는 선언·문서화를 유지합니다.
- **검증**: `test_map_message_freshness.py` 15개, `test_map_capture_delivery.py` 2개, `test_map_topic_selection.py`·`test_autonomous_map_topic.py` 93개(Python 3.12 ROS 환경) 통과, Ruff 통과. CLOiD 1호 실측으로 `/lio/grid_map`이 `nav_msgs/OccupancyGrid`(RELIABLE/TRANSIENT_LOCAL)이고 stamp가 약 5.7시간 과거임을 확인했습니다. 수정 후 실기 스킬 재호출·이미지 반환은 미검증입니다.

## 2026-11-12 — 지도 목표 선택을 이동 메시지로 전달

- **Added**: 대시보드에 초기 위치와 분리된 목표 선택·메시지 미리보기·전송·진행 표시를 추가합니다. 지도 클릭만으로 이동하지 않고 기존 `/api/chat`·`ExecuteTask`·플래너 경로를 사용합니다. 지도 원점 회전·배율·빈 셀·프레임을 검증합니다.
- **Added**: 지도 이동 요청을 HTTP 202로 접수하고 요청별 목표·상태를 기존 상태 폴링에 제공합니다. 중복·충돌·취소·결과 미확인을 구분하며 전송이나 취소 요청 수락을 도착·정지 확인으로 표시하지 않습니다.
- **Fixed**: 플래너 목표 변경·추가 동작·중첩 원격 위임을 차단하고 기존 주행 준비 동작은 엔진이 신뢰한 항목만 유지합니다. 준비·주행 결과가 불명확하면 재실행을 막으며, 실행 오류를 동기 폴백으로 두 번 실행하지 않습니다.
- **Fixed**: 실제 네비게이션의 결과 증거·로봇·좌표·지도 식별자를 검증해 도착을 표시합니다. 선택 만료의 미실행 검증 결과와 장기 주행 상태를 전달하고 최근 결과를 화면에 복원합니다. 초기 위치의 회전 지도 경계 검증도 보완합니다.
- **검증**: agent·dashboard 빌드, 선택 colcon 21개 묶음·438개 사례, 회귀 pytest 3085개, 실제 Chrome→메시지→ROS 액션→플래너·검증→fake Nav2→도착 표시를 검증합니다. 기존 조작 테스트 파일은 기준 커밋에서도 10개 실패가 재현되어 회귀에서 제외하며 hardware 사례 1개는 제외합니다. 실기 이동·재배포·재시작 후 복구는 미검증입니다.

## 2026-11-12 — 단발 정리·CLOi 시연 진행의 대시보드 연결

- **Fixed**: `tidy_home`·`cleanup_demo`의 장소 확인·이동·관찰·위임·대기·결과를 협동 관측에 연결합니다. 실험 로그 설정이나 자율협동 시작 없이 진행을 표시하고, 실행별 활동은 기존 자율협동 세션과 분리합니다.
- **Added**: 현재 단계·동료·시연 요청 상태를 대시보드에 표시합니다. `motion_requested`, `waiting_for_peer`, `cancel_requested`, `reported_to_maestro`를 구분하고 모션 요청을 실제 정리 완료로 표시하지 않습니다.
- **Changed**: `CallPeerRobot.srv` 응답에 `result_json`을 추가하고, gRPC·ROS 직접 위임의 구조화된 시연 결과를 `peer_result`로 보존합니다. 관련 메시지·agent·channel 재빌드가 필요합니다.
- **Fixed**: 동일 시연 요청의 재요청이 진행 중인 관측을 덮어쓰지 않도록 소유권을 보호합니다. 종료 후 불명확한 응답을 대기 중으로 남기지 않고, 구체 작업 상태와 한국어 단계 표시를 우선합니다. 기존 모션·허용목록·timeout·재시도·Maestro 실행 정책은 유지합니다.
- **검증**: 관련 pytest 1079개와 colcon 37개 묶음·660개 사례, ROS 패키지 4개 빌드, 로컬 gRPC→ROS→실제 스킬·BT→대시보드 HTTP·Chrome 표시를 검증합니다. former0047→cloid01 조합은 fake 하드웨어로 모사하며 실제 로봇 명령은 실행하지 않습니다. 양쪽 로봇 배포 후 실기 재시연은 미검증입니다.

## 2026-11-12 — 협동 상세 로그와 대시보드 관측 패널

- **Added**: 자율협동의 송수신·판단·정책·실행 결과를 상관 ID가 있는 `[CooperationEvent]` JSON 로그와 유계 SQLite 저널에 기록합니다. 인증 정보 마스킹, 저장 오류·유실 진단과 제한 시간 내 종료를 적용합니다.
- **Added**: 로컬 대시보드에 협동 목표·로봇 카드·메시지 방향·타임라인·작업 상태·전체 화면·최근 JSONL 내보내기를 추가합니다. 기존 상태 폴링을 재사용하며 커서 조회 API는 읽기 권한을 적용합니다.
- **Fixed**: 동일 작업의 후속 회신과 중복 요청을 구분하고, 상대 결과의 원 송신 메시지 상관을 검증합니다. 잘못된 구조화 결과를 LLM 실행 경로로 보내지 않으며 송신 대기·로컬 실행·상대 보고·로컬 종료를 구분합니다.
- **Changed**: `PeerMessage.srv`에 메시지·작업·세션·회신·결과·종류 필드를 추가합니다. 관련 ROS 패키지 재빌드가 필요하며, 미재빌드 생성코드는 명시적으로 거부합니다. 원격 실행 권한·allowlist·Maestro 격리는 유지합니다.
- **검증**: 관련 Python/gRPC/대시보드 테스트 742개와 Chrome mock 화면을 검증합니다(ROS 의존 테스트 1개는 건너뜁니다). Python validation bundle 선택 테스트 164개, Ruff·포맷·스킬 카탈로그·문서 링크 검사를 검증합니다. ROS 빌드는 `ament_cmake` 부재로 실패하고 전체 `task unit-test`는 ROS·생성 모듈 환경 부족으로 collection에서 중단합니다. ROS 인터페이스 생성·노드 배선·실기 동작과 다중 로봇 통합 관측은 미검증입니다.
- **후속 검증**: Jazzy와 별도 Python 3.12 검증 환경에서 관련 6개 패키지 빌드, `PeerMessage` 상관 필드 생성, 선택 pytest 818개와 colcon 20개 묶음·419개 사례를 검증합니다. localhost의 격리된 ROS 도메인에서 실제 gRPC→ROS 서비스→에이전트 핸들러→대시보드 HTTP 조회·내보내기를 검증하며 로봇 명령은 실행하지 않습니다. Maestro 테스트 대역을 생성된 서비스 타입으로 갱신합니다. 프로젝트 기본 `.venv`의 Python 3.10→3.12 전환과 실제 로봇 협동 시연은 남아 있습니다.

## 2026-11-10 — 로봇별 지도 토픽과 갱신형 지도 수신

- **Fixed**: 지도 스킬·자율 탐색·양보 후보 계산의 `/map` 고정을 제거합니다. 명시적 스킬 인자, 로봇 파라미터, `/map` 순으로 지도 토픽을 선택하고 CLOiD는 `/lio/grid_map`을 사용합니다. 기본 launch의 gRPC 지도 구독에도 같은 토픽을 전달합니다.
- **Added**: robot-local `map_is_static` 설정을 추가합니다. CLOiD 갱신형 지도의 메시지·캐시는 QoS와 관계없이 10초 freshness 상한을 적용하며, 기존 정적 지도의 latched 수신을 유지합니다. 탐색·양보 경로에서 frame 불일치를 차단합니다.
- **Changed**: 지도 스키마의 고정 `/map` default를 제거하고 캡처·시각화 metadata에 선택 토픽을 추가합니다. gRPC 지도 수신은 transient-local·volatile와 reliable·best-effort publisher를 지원합니다.
- **검증**: `task unit-test` 2367개, 신규 지도 테스트의 colcon 4개 묶음(109개 사례), 관련 3개 패키지 빌드와 Ruff·스킬 목록·설정 contract·문서 링크 검사를 검증합니다. colcon은 기존 테스트 환경의 경로 누락을 실행 시 보완합니다. 실제 CLOiD DDS 수신과 채널 전송은 미검증입니다.

## 2026-11-10 — operator-captured 팔 자세를 stow 참조 스냅샷으로 저장

- **Changed**: 모터 비활성 상태에서 작업자가 유지한 피드백 자세(joint1 `0.053477`, joint2 `-1.398497`, joint3 `0.006178`, joint4 `1.816137`, joint5 `-0.113516`, joint6 `-0.009285`, joint7 `0.699755` rad)를 로컬 `former_arm` 설정의 `stow`/`fold`에 기록합니다. 이는 영점 교정이 아니라 관절각 스냅샷이며 시작 자세와 목표 자세가 같을 때만 의미가 있습니다.
- **안전 제한**: 전원 활성화 시 no-goal 상태에서도 joint7이 약 49.8° 이동한 실측이 있어 모터를 다시 켜지 않았습니다. `stow` 스냅샷을 보관/주행 안전 자세로 승인하지 않으며 프리셋 이동 경로는 검증 전까지 자동 실행하지 않습니다. 영점·하드웨어 한계·충돌 보호는 바꾸지 않습니다.
- **검증**: `pytest src/robo_claw_bringup/tests/test_former_arm_presets.py` 9 passed, 변경 테스트 Ruff 통과. 설정은 로컬 작업 트리만 변경했으며 robot 설정 서버 배포/로봇 재시작은 하지 않았습니다.

## 2026-11-10 — CLOiD EtherCAT 라이선스 운영 진단 문서

- **Added**: CLOiD EtherCAT 라이선스 진단 문서를 추가합니다. CLOiD2의 약 62분 후 관절 제어 중단과 라이선스 누락 검증 결과를 정리하고, 이후 재사용 가능한 상태 점검 절차를 CLOiD 가이드에 통합합니다.

## 2026-11-10 — AGX 보존 관절을 포함한 전체 명령 한계 검증

- **Fixed**: 부분 조인트 목표에 생략된 관절의 현재 피드백을 합친 뒤, 실제 전체 명령을 `ROBOT_LIMITS`로 다시 검증합니다. 보존된 관절이 한계 밖이면 활성화·발행 전에 거부하며 잘못된 명령을 보낸 후 지정 관절만 보고 완료 처리하지 않습니다. 명시적인 정상 범위 목표로 기존 값을 대체하는 경로는 유지합니다.
- **검증**: 범위 밖 joint2/joint4/joint7을 보존하는 실패 테스트 3건을 먼저 재현합니다. 수정 후 AGX 관련 119건, `task unit-test` 2237건, Python validation bundle 75건과 build·Ruff 검사를 검증합니다. 실제 팔은 연결하지 않은 대역 검증입니다.
- **문서**: Nero PC의 SDK 문서·펌웨어 참조·예제 경로를 `docs/MANIPULATION.md`에 기록합니다. 전체 목표를 정상 범위로 명시한 이전 실기 시험도 미수렴했으므로 이 검증 누락만을 모든 미구동의 원인으로 단정하지 않습니다. 영점 교정 API는 일반 복구 명령과 구분합니다.

## 2026-11-10 — AGX 미도달 상태 해석 정정 및 목표 단일 발행

- **Fixed**: 프로토콜 Byte4 원문은 `motion_status=0` 도달, `1` 미도달입니다. `9a8b376`에서 SDK enum의 `FAILED` 명칭을 즉시 실패로 해석한 경로를 정정합니다. 정상 이동 중 미도달 상태에서는 실제 피드백 수렴을 기다리고 하드웨어 오류 또는 타임아웃으로 실패를 판정합니다.
- **Changed**: 조인트/포즈 목표의 주기 재발행을 제거하고, 제어 토픽 구독자 확인 후 목표당 한 번만 발행합니다. 구독자 미발견·중복 수신 경로는 발행 전에 거부하며 타임아웃에는 최신 진단 필드를 기록합니다.
- **검증**: 실패 테스트를 먼저 재현한 뒤 AGX 관련 115건, `task unit-test` 2233건, Python validation bundle 75건을 검증합니다. 관련 패키지 2개 build와 Ruff 검사를 검증합니다. 로봇 팔 전체 구동 복구는 미검증입니다.
- **실기 분석**: 3 mm 그리퍼 단독 개방 목표가 0.5 mm 허용 오차 안에 도달하고 팔 7축 변화가 없음을 확인합니다. ROS 서비스/토픽과 공통 CAN 경로 전체가 막힌 상태는 아닙니다. 팔 미구동 원인은 아직 미확정이며, 시작 각도의 설정 한계 초과와 궤적 제어·컨트롤러 설정을 별도로 확인합니다. 영점·관절 한계·충돌 보호를 변경하지 않습니다.

## 2026-11-10 — AGX 구동 실패 감시 및 팔·섀시 좌표계 분리

- **Fixed**: `agx_health.py`에 ROS 의존성이 없는 진단 판정을 분리합니다. `arm_status=NORMAL`이어도 목표 발행 후 새 진단의 `motion_status=1`이면 실패로 보고하고 목표 재전송을 중단합니다. 진단 항목별 오류를 검사하며 다른 항목의 `NO_SOLUTION`이 하드웨어 오류를 가리지 않도록 합니다. 면제 범위는 다른 오류가 없는 `NO_SOLUTION`에 한정합니다.
- **Fixed**: 모터별 충돌·스톨·과전류·과열·저전압 및 구동 중 비활성 상태를 검사합니다. 실제 드라이버 키(`collision_tripped`, `stall_tripped`, `driver_overcurrent` 등)를 회귀 테스트로 고정합니다. 오래되거나 비유한 조인트/TCP 피드백으로 완료 처리하지 않고, 잘못된 목표와 보존 피드백은 발행 전에 거부합니다.
- **Changed**: `former_arm`의 팔 기준 프레임을 `nero_arm_base_link`로 분리합니다. `move_pose`의 프레임 생략값은 기존 로봇 기준 `base_link` 계약을 유지하고, 실측 장착 TF가 없으면 변환을 거부합니다. 기존 프리셋 수치는 변경하지 않으며 방향·충돌 안전성의 미검증 상태를 가이드에 명시합니다. AGX에 적용되지 않는 `manipulation_velocity_scaling`의 속도 제한 설명을 정정합니다.
- **검증**: 관련 실패 테스트를 먼저 재현한 뒤 `task unit-test` 2220건, 프레임 변환 회귀 테스트 2건, Python validation bundle 71건을 검증합니다. AGX/bringup 2개 패키지 build와 `ruff check src/`를 검증합니다. 선택 colcon test는 generated ROS 모듈 경로 부족으로 collection이 skip되어 검증 근거에서 제외합니다.
- **실기 미해결**: CAN 조회로 펌웨어 1.21과 컨트롤러 관절 한계를 확인합니다. joint6 상한은 컨트롤러 55°와 SDK 50°가 다르므로 더 좁은 SDK 값을 유지합니다. 작은 범위의 복귀 목표 두 번은 구동되지 않았으며 `motion_status=1`이 유지됩니다. 실제 송신 카운터는 각 명령마다 5프레임 증가합니다. SDK `local_loopback=False` 때문에 로컬 CAN 덤프에 송신이 없다고 미전송으로 단정하지 않습니다. 한계·영점·충돌 보호 변경이나 `move_js` 우회 없이 추가 구동을 중단하며, 컨트롤러의 실패 원인과 안전한 범위 복귀 절차는 별도 확인이 필요합니다.

## 2026-11-10 — 팔 마운트 좌표계 확인: 앞쪽 자세는 joint2 > 0

- **배경**: 실기에서 프리셋을 적용할 때마다 팔이 **로봇 뒤쪽**으로 넘어가 몸체에 부딪혔습니다. URDF/순기구학으로 계산한 TCP는 앞(+x)이었지만, 작업자가 본 실제 팔은 어깨에서 상완이 뒤로 넘어간 상태였습니다. 즉 **arm base frame 의 `+x` 가 로봇 뒤쪽**이고, `joint2 < 0`(기존 프리셋 전부)이 뒤쪽 자세였습니다.
- **조치**:
  - `former_arm_config.yaml`: 프리셋 12종을 **앞쪽 기준(`joint2 ≥ 0`)**으로 다시 계산했습니다(`ready` j2 +0.116/j4 +1.252, `stow` j2 0.0/j4 +1.726, `table` j2 +0.721, `reach` j2 +1.431 등). TCP x 가 음수인 값이 로봇 앞입니다.
  - `docs/MANIPULATION.md`: 프리셋 표를 앞쪽 기준으로 교체하고 **좌표계 주의**(`+x`=로봇 뒤, `joint2>0`=앞, `joint4` 접힘 방향은 `joint2` 부호에 따라 반대로 보임)를 명시했습니다.
  - `tests/test_former_arm_presets.py`: 모든 프리셋이 `joint2 ≥ 0`(앞쪽)인지 검증하는 테스트를 추가하고 `stow` 값을 갱신했습니다.
- **검증**: `pytest src/robo_claw_bringup/tests/test_former_arm_presets.py` 8 passed, `task unit-test` 통과, `ruff check` 통과.
- **미검증**: 새 프리셋 조합의 실기 구동은 하지 못했습니다. 당시 팔이 `motion_status=REACH_TARGET_POS_FAILED` 상태로 모든 모션 명령을 거부했고(모터 enabled·에러 없음, 브레이크 해제 정상), E-stop/전원 상태 확인이 필요합니다.

## 2026-11-10 — `stow` 를 낮은 보관 자세로 교체

- **배경**: 기존 `stow`(joint2 -0.846 / joint4 +1.160)는 상완이 앞으로 48도 기운 체 전완만 위로 접은 자세라, 높이가 거의 home 과 같고 `>` 모양으로 들려 보였습니다. "보관 자세"로 쓰기에는 부적합했습니다.
- **조치**: `stow`(및 별칭 `fold`)를 joint2 `-1.570`(수평), joint4 `+1.900` 로 바꿔 그리퍼를 몸 앞 22 cm, 높이 39 cm 로 내렸습니다(TCP `+0.222, -0.023, +0.394`). `docs/MANIPULATION.md` 프리셋 표와 `tests/test_former_arm_presets.py` 에 값을 고정했습니다.
- **검증**: nero-arm 실기에서 `/control/move_j` 로 이동해 1.6초에 수렴하고 `/feedback/tcp_pose` 가 FK 기대값과 1 mm 이내 일치했습니다. `pytest src/robo_claw_bringup/tests/test_former_arm_presets.py` 7 passed.

## 2026-11-10 — 팔 상태 오류 분류: IK 관련 코드가 조인트 이동을 막지 않도록 수정

- **배경**: former0045 실기에서 "팔을 접어줘" → `arm_pose(stow)` 가
  `팔 드라이버 상태 오류(arm: arm_status=NO_SOLUTION(0x2))` 로 거부되고, 에이전트가
  사용자에게 "팔 제어 PC 전원/비상정지 확인"을 요구했습니다. 그러나 `NO_SOLUTION` 은
  직전 `move_p`(IK) 명령이 해를 찾지 못한 흔적이며 `move_j`(조인트 목표)는 정상 동작합니다
  (같은 상태에서 11개 프리셋을 실제 구동해 확인). 앞선 수정이 모든 ERROR 레벨을
  동일하게 거부한 탓에 멀쩡한 조인트 이동이 막혔습니다.
- **조치**: `agx_backend._raise_if_arm_fault()` 가 드라이버 `arm_status` 코드를 구분합니다.
  - IK 관련 코드(`NO_SOLUTION` 0x02, `SINGULARITY_POINT` 0x03, `TARGET_POS_EXCEEDS_LIMIT` 0x04):
    조인트/홈 이동은 경고 로그만 남기고 진행하고, `move_pose` 에서만 거부합니다
    ("pose 대신 move_joints/정의된 프리셋으로 다시 요청하세요").
  - 비상정지·조인트 통신·브레이크 미해제·충돌·과열·기타(0x01, 0x05~0x0A, 0x0E, 0x0F):
    종전처럼 모든 팔 명령을 거부합니다.
  - 같은 IK 경고를 반복 출력하지 않도록 코드별로 1회만 기록합니다.
- **검증**: `pytest src/robo_claw_agent/tests/test_agx_backend.py` 25 passed
  (NO_SOLUTION 에서 `move_joints`/`arm_pose` 허용, `move_pose` 거부, 통신 오류(0x05)는
  조인트 이동도 거부, 그리퍼 단독 제어 예외), `task unit-test` 통과, `ruff check` 통과.
  실기에서 "팔을 접어줘"가 다시 동작하는지는 배포 후 미검증입니다.

## 2026-11-10 — Nero 팔 조인트 한계 확정 및 동작 프리셋 추가

- **배경**: `home`(수직 zero) 과 `stow`(접힘)를 구분한 뒤에도, 팔을 어떤 자세로 움직일 수 있는지에 대한 실측 근거가 없었습니다. `arm_pose` 로 쓸 수 있는 이름은 `home` 뿐이었고, `move_pose` 로 위치를 지정하려면 IK 가 필요해 `NO_SOLUTION` 위험이 남아 있었습니다.
- **조사**: nero-arm(192.168.50.202)의 `agx_arm_ctrl` 소스와 `pyAgxArm` SDK, `nero_description.urdf`,
  `agx_arm.srdf`, `joint_limits.yaml` 을 확인했습니다.
  - SDK `ROBOT_JOINT_LIMIT_PRESET_RAD["nero"]` 가 authoritative 한계입니다(URDF revolute limit 과 동일).
  - `pyAgxArm.utiles.mdh_kinematics.fk_from_mdh()` 로 순기구학을 오프라인 계산할 수 있고,
    결과가 `/feedback/tcp_pose` 와 일치합니다(0 자세 TCP `(0, -0.0235, 0.718)`).
  - SRDF group state 는 `home`(모든 조인트 0) 하나뿐입니다.
  - `arm_status=NO_SOLUTION(0x2)` 은 `move_p`(IK) 실패 이력이며 `move_j`(조인트 목표)는 정상 동작합니다.
- **조치**:
  - `former_arm_config.yaml`: `manipulation_named_poses_json` 에 `ready`/`carry`/`stow`/`fold`/`table`/
    `reach`/`side_left`/`side_right`/`wrist_down`/`wrist_up`/`roll_ccw`/`roll_cw` 프리셋을 추가했습니다.
  - `ROBOT_LIMITS.former_arm.json`: joint 한계를 SDK 값으로 통일했습니다(기존 파일은 일부 조인트에서
    URDF/SDK 보다 넓었습니다).
  - `docs/MANIPULATION.md`: 조인트 한계 표와 프리셋 표(TCP 기대값 포함), 팔을 수직 아래로 늘어뜨릴 수
    없다는 제약(joint2 하한 -100도)을 기록했습니다.
  - `SKILLS.former_arm.md`: 사용 가능한 pose 이름, "팔 내려" = `stow`, 주행 전 `stow` 규칙을 반영했습니다.
  - `tests/test_former_arm_presets.py`: 프리셋이 모든 팔 조인트를 정의하고 하드 한계 안에 있는지,
    `home` 이 서비스 별칭인지, 한계 값이 SDK 와 같은지 검증합니다.
- **검증**: nero-arm 실기에서 11개 프리셋(`home`~`fold`, `carry` 는 `ready` 별칭)을 `/control/move_j` 로
  순서대로 구동해 조인트 수렴과 `/feedback/tcp_pose` 를 확인했습니다(SDK FK 기대값과 오차 ≤1 mm,
  각 자세 1.4~5.6초). `pytest src/robo_claw_bringup/tests/test_former_arm_presets.py` 6 passed.
- **남은 일**: `former0045` 에이전트 재기동 후 `arm_pose` 로 프리셋 호출 경로를 확인해야 합니다(미실시).

## 2026-11-10 — AGX 팔 이동 결과 검증(home 미동작·포즈 실패 오보고 수정)

- **배경**: former0045(Nero 팔) 실기에서 "팔을 조금 올려봐" 요청이 `move_pose(x=0.3,y=0,z=0.5)` 로
  라우팅됐고 30초 타임아웃까지 팔이 최대 신장 상태로 멈췄습니다. 이어서 "팔 home 자세로 해줘",
  "그대로 인데 팔을 접어줘" 요청은 `arm_pose(home)` 이 50~60ms 만에 "executed successfully" 로
  끝나 팔이 전혀 움직이지 않았습니다. 원인은 세 가지입니다.
  1) AGX 드라이버 `/move_home` 은 `move_j([0]*N)` 이며 Nero 기준 **수직으로 뻗은 zero 자세**입니다.
  즉 "home" 은 접은 자세가 아니고, 이미 그 자세면 서비스는 즉시 반환합니다.
  2) `/move_home` 은 `std_srvs/Empty` 라 미연결·미활성·모션 타임아웃을 응답으로 알려주지 않습니다.
  `call_home_service()` 가 응답만 보고 성공을 선언해 팔이 안 움직여도 "홈 이동 완료" 로 보고됐습니다.
  3) 위치만 지정한 pose 목표가 orientation 을 identity 로 고정해 발행돼 IK 불가(`NO_SOLUTION`)를
  유발하고, 드라이버 상태 오류는 `/feedback/arm_status` 로만 노출돼 30초 대기 끝에
  "도달하지 못했습니다" 만 보고됐습니다.
- **조치**:
  - `manipulation_runtime/agx_backend.py`: `/move_home` 호출 뒤 `/feedback/joint_states` 가 드라이버
    home 자세(팔 조인트 0 rad)에 수렴하는지 검증하고, 미수렴 시 `ManipulationError` 로 실패를 알립니다.
    `/feedback/arm_status`(DiagnosticArray) 를 구독해 ERROR 레벨이면 팔 명령을 즉시 거부합니다
    (그리퍼 단독 제어는 제외). 위치만 지정한 pose 목표는 현재 end-effector 자세를 유지해 발행합니다.
  - `manipulation_runtime/types.py`·`math.py`: `PoseGoal.orientation_explicit`, `MotionOutcome` 을 추가하고
    `pose_goal_from_params()` 가 orientation 지정 여부를 보존합니다.
  - `manipulation_runtime/runtime.py`·`skills/manipulation_skill/arm.py`: 사후 검증 결과
    (`moved`, `already_at_target`)를 스킬 결과에 싣고, 이미 그 자세였으면 "이동 완료" 대신
    "이미 그 자세입니다" 로 메시지를 구분합니다.
  - `agent_node/params.py`·`former_arm_config.yaml`: `manipulation_agx_arm_status_topic`
    (`/feedback/arm_status`) 를 추가하고, `home` 이 접은 자세가 아님을 설정 주석에 명시했습니다.
  - `SKILLS.former_arm.md`·`docs/MANIPULATION.md`: "home = 수직 zero(접은 자세 아님)", 접기는 `stow`
    정의 시에만, `already_at_target` 이면 움직였다고 보고하지 않음, 팔 오류는 반복 대신 보고 규칙을 추가했습니다.
- **검증**: `task unit-test` 2131 passed, `pytest src/robo_claw_agent/tests/test_agx_backend.py` 22 passed
  (신규 7건: home 미동작 실패·이미 home 보고·arm_status 오류 거부·그리퍼 예외·orientation 유지·
  orientation_explicit). `ruff check`/대상 파일 `ruff format --check` 통과. 기존
  `test_manipulation_grasp_place.py` 10건 실패는 변경 전 동일하게 재현되는 기존 실패입니다.
- **실기 미검증**: 팔이 현재 `arm_status=NO_SOLUTION(0x2)`, 팔 조인트 피드백 0.0, TCP `z≈0.72m`
  (수직 최대 신장) 상태입니다. 접은 자세(`stow`) 조인트 값은 실측 전이라 정의하지 않았고,
  새 검증 경로는 실기에서 재확인해야 합니다.

## 2026-11-09 — Maestro 관제 중 로봇 간 협업 차단

- **배경**: Maestro는 여러 로봇의 계획·배정·기록을 단일 경로로 관리하는 상위 에이전트입니다. 그런데 Maestro를 켜도 에이전트는 peer 협업 스킬(`call_peer_robot`, `autonomous_cooperate` 등)을 그대로 노출했고, `~/peer_message`로 동료 메시지를 받으면 자율협동을 자동 시작했습니다. 기존 `fleet_handoff`의 "직접 위임 금지" 규칙도 `MAESTRO_IP` 유무로만 판정해 `MAESTRO_ENABLED`와 어긋났습니다.
- **조치**:
  - `skills/fleet_handoff.py`: `maestro_control_active()`(`MAESTRO_ENABLED`)를 추가하고 판정 기준을 통일했습니다. `peer_handoff_mode()`는 Maestro 활성 시 항상 `report`이며 `RC_PEER_HANDOFF_MODE=direct` override는 무시하고 경고합니다. peer 협업 스킬 목록(`PEER_COLLAB_SKILLS`)을 상수로 정의했습니다(자리 양보는 제외).
  - `agent_node/initialization.py`: 스킬 로드 직후 peer 협업 스킬을 **등록 해제**해 LLM 도구 목록·`query_state`·FleetControl capability에서 제거합니다.
  - `agent_node/node.py`: `_apply_skill_policy`가 peer 협업 스킬을 항상 차단(백스톱)하고, `~/peer_message` 수신을 거부하며, 동료 메시지로 인한 자율협동 자동 시작을 막습니다.
  - `agent_node/prompts.py`: 프롬프트/SKILLS.md 가이드에서 peer 협업 스킬 안내 문구를 제거하고 Maestro 보고 규칙으로 대체합니다.
  - `robo_claw_channel/client_node.py`: Maestro 활성 시 설정된 peer 연결을 열지 않고 경고합니다(설정 계층 정규화의 백스톱).
  - `.env.example`·`docs/PEER_COLLABORATION.md`·`docs/OPERATIONS.md`·`README.md`에 Maestro 사용 시 금지 규칙과 예외(자리 양보)를 명시했습니다.
- **검증**: `pytest src/robo_claw_agent/tests/test_peer_isolation.py src/robo_claw_agent/tests/test_fleet_handoff.py` 12 passed, `pytest src/robo_claw_agent/tests` 1693 passed, `pytest src/robo_claw_channel/tests src/robo_claw_grpc/tests` 155 passed, `ruff check src/` 통과. 기존 실패 10건은 842fd12가 `manipulation_skill/core.py:107`에서 `include_objects=True`를 넘기도록 바꾸면서 테스트 스텁이 갱신되지 않은 건으로, 이번 변경과 무관합니다.

## 2026-11-09 — Maestro connector 실행 스위치(MAESTRO_ENABLED) 도입

- **배경**: Maestro FleetControl outbound connector의 실행 여부가 `MAESTRO_IP` 값의 유무로만 결정되어, 프로필에 IP를 남겨 둔 배포에서는 Maestro를 쓰지 않겠다는 의도를 표현할 수 없었습니다.
- **조치**:
  - 공통 contract v2.13.0의 `fleet.enabled`(`MAESTRO_ENABLED`, 기본값 `false`)를 vendoring하고 생성 아티팩트를 갱신했습니다(`./rclaw contract update --from`).
  - `fleet_connector/config.py`: `maestro_enabled` 필드를 추가하고 `enabled`를 `maestro_enabled and bool(maestro_ip)`로 변경했습니다. `MAESTRO_ENABLED=true`에서 `MAESTRO_IP`/`ROBOT_ID`가 비면 `ValueError`로 종료합니다. boolean 환경변수 파싱은 `_env_flag()`로 통일했습니다(`FLEET_CONTROL_TLS` 포함).
  - `server.py`: connector를 시작하지 않을 때 IP만 남아 있으면 그 사실을 INFO 로그로 남깁니다.
  - `robo_claw_cli config-doctor`: `maestro_enabled=true`면 `maestro_ip`, `robot_id`, `use_grpc` 일관성을 검증합니다. `false`면 남아 있는 IP를 오류로 보지 않습니다.
- **검증**: `./rclaw contract check` 통과, `pytest src/robo_claw_grpc/tests/test_fleet_connector*.py` 16 passed, `go test ./cmd/`(CLI)·`go vet ./...` 통과.
- **마이그레이션**: 기존 `.env`/프로필에 `MAESTRO_ENABLED`가 없으면 connector가 시작되지 않습니다. 운영 프로필은 설정 서버에서 스위치를 켜고, 수동 `.env`는 `MAESTRO_ENABLED=true`를 추가해야 합니다.

## 2026-11-06 — VLM/스캔 객체를 장소 메모리에서 분리(object_location)

- **배경**: cloid1 장소 테이블 21건 중 15건이 `person`, `table`, `chair`, `laptop` 같은 VLM 객체 라벨이었습니다. `analyze_scene`/`find_object`/`scan_room`이 `add_object_location()`으로 객체를 저장하는데 이 API가 항상 `type=location`으로 기록해, 객체가 시맨틱 맵 장소 목록·순회 목록·이동 목적지 해석에 섞였습니다(`person`으로 이동, 순찰에서 사람을 방으로 취급).
- **조치**:
  - 구조화 저장소에 `object_location` 타입을 추가하고, 객체 이름은 `object:` 키로 UPSERT합니다(장소와 키 공간 분리).
  - `add_object_location(..., as_object=True)`로 객체를 저장하도록 `vision_skill.analyze_scene`, `perception_skill.detect`(2곳), `perception_skill.scan_room`을 변경했습니다.
  - `get_object_location`, `get_all_objects`, `locations`, `nearest`는 기본적으로 장소만 봅니다. 조작 경로(`manipulation_skill/core.py`)만 `include_objects=True`로 객체를 조회합니다.
  - 전방 위치 조회 스킵 타입(`_FWD_SKIP_TYPES`)에 `object_location`을 추가했습니다.
  - `place_migration.demote_object_locations()`를 추가해 과거 `type=location` 객체 행을 멱등하게 `object_location`으로 내립니다.
  - `docs/RAG_AND_LEARNING.md`에 장소/객체 분리 규칙과 경로별 포함 여부를 표로 정리했습니다.
- **검증**: `task unit-test` 2110 passed(신규 `test_object_vs_place_memory.py` 5건 포함), `ruff check`/`format --check` 통과.
- **실기 적용**: cloid1 31건·cloid2 0건·former0047 6건을 `demote_object_locations()`로 정리했습니다. cloid1 장소는 21건→6건(거실·복도·안방·안쪽·주방·충전대)으로 줄었고 `person`/`table` 이동 해석이 None이 되는 것을 확인했습니다. cloid1/2는 재기동해 새 기록 경로가 적용됐고, former0047은 데이터만 정리(에이전트 재기동은 필요), former0045는 네트워크 접속 불가로 미적용입니다.

## 2026-11-06 — CLOiD 장소 기억 유실(컨테이너 재생성) 원인 확인 및 영속화

- **배경**: cloid1에서 장소를 저장해도 조회되지 않았습니다. 구조화 DB(`/root/.robo_claw/memory.json.kb.collections/cloi01_azure--*.structured.db`)가 **0건**이었고, 장소 6건은 JSON 지식 미러(Qdrant 복원분)에만 남아 있었습니다. `/root/.robo_claw`가 볼륨이 아닌 컨테이너 파일시스템이라 컨테이너 재생성(18:23) 시 SQLite가 비었고, RAG 미러는 Qdrant에서 복원되지만 구조화 데이터는 복원되지 않습니다.
- **조치**: 지식 미러에서 장소 6건(거실·주방·복도·안방·안쪽·충전대)을 이관해 복구했습니다. 재발 방지를 위해 CLOiD 배포 compose(`cloi_entropos` 저장소 `docker/compose/robo-claw.yml`)에 named volume `robo-claw-memory`를 `/root/.robo_claw`에 마운트하도록 변경하고, `DEVICE_DEPLOYMENT_GUIDE.md`에 백업·복원 절차와 재이관 방법을 문서화했습니다(별도 저장소 커밋 `99f25012`).
- **검증**: 이관 후 배포 코드로 `resolve()`가 6개 장소 모두 좌표를 반환하는 것을 확인했습니다. compose 변경은 `docker compose config` 렌더로 `robo-claw-memory -> /root/.robo_claw` 마운트를 확인했습니다. 로봇 적용(컨테이너 재생성)은 미실시.
- **남은 작업**: cloid1/cloid2 호스트에서 `cloi_entropos` pull 후 메모리 백업 → 볼륨 시딩 → 컨테이너 재생성 순서로 적용해야 합니다. `rclaw` docker 모드(former 계열)는 이미 `/ros2_ws/memory`를 영속 마운트하므로 영향이 없습니다.

## 2026-11-06 — 장소 기억 저장 실패(metadata 없는 rag_add) 수정과 레거시 장소 이관

- **배경**: former0045·0047에서 "현재 좌표를 확인해서 안방으로 기억해줘" 요청이 이동에 쓰이지 않았습니다. LLM은 `rag_add`를 `text`만으로 호출했고(예 `현재 좌표 (x: 6.46, y: -1.9)는 안방입니다`, `안방의 좌표는 x: …`, `데스크: x=…`), 이름 추출기가 `…의 위치`·`위치는 X입니다`·`X로 기억`·`X (…)` 네 문형만 알아 이름을 얻지 못했습니다. 이름이 없으면 `type=location` 승격이 안 되고, metadata가 빈 채로 벡터 지식에만 저장되어 장소 조회(`get_location`/`navigate_to`)에서 보이지 않았습니다. 그런데도 `rag_add`는 "지식 1건을 저장했습니다"로 **성공을 반환해 유실이 가려졌습니다**. 실기 DB 확인 결과 former0045는 장소 3건만, former0047은 VLM 객체 라벨(door/wall/shoes)만 SQLite에 있고 실제 장소는 레거시 JSON에만 있었습니다.
- **조치**:
  - `_location_name_from_text`에 문형 3종을 추가했습니다: `(위치|좌표)(좌표)·(x: …)·는 <이름>입니다`, `<이름>의 좌표는 x: …`, `<이름>: x=…`. 지시어·운영 로그 어휘(`현재 위치`, `이동 성공 좌표` 등)는 `_clean_place_name`으로 배제합니다.
  - `rag_add`는 장소 의도를 감지하면 좌표를 현재 pose로 채우고 `frame_id`를 함께 기록하며(odom 폴백이면 경고), 좌표를 확보하지 못하면 **저장하지 않고 `failure_reason=no_coordinates`로 실패**를 반환합니다. 결과에 `saved_as`(`location`/`knowledge`)를 넣어 실제 저장 경로를 드러냅니다.
  - 위치 metadata 정규화·판정 헬퍼를 `memory_manager/semantic.py`로 옮겨 저장 경로와 이관 도구가 같은 규칙을 쓰도록 했습니다(`rag.py`는 기존 이름 재노출).
  - `memory_manager/place_migration.py`와 `scripts/repromote_places.py`를 추가했습니다. 레거시 JSON의 `type=location`/`navigated_coordinate`와 metadata 없이 저장된 장소 문장을 SQLite로 승격하며, `--dry-run`과 충돌 건너뛰기를 지원합니다.
  - 프롬프트와 `rag_add` 스키마 설명에 metadata 예시를 명시했습니다.
  - `docs/RAG_AND_LEARNING.md`에 저장 규칙 표와 이관 절차를 추가했습니다.
- **검증**: `task build` 후 `task unit-test` 2081 passed(신규 `test_place_memory_save.py` 20건, `test_place_migration.py` 5건 포함), `ruff check`/`format --check` 통과. 실 DB 사본으로 `scripts/repromote_places.py` 실행해 former0047 데이터 형태(9건)에서 장소 6건(안방·데스크·신발장·충전대·거실·주방)만 승격되고 일반 지식과 `현재 위치`는 제외되는 것을 확인했습니다.
- **남은 작업**: 로봇(former0045/0047, cloid2)에서 에이전트를 멈추고 `scripts/repromote_places.py`를 실행한 뒤, 장소명 이동이 실제로 해석되는지 확인해야 합니다. 이번 변경 배포도 필요합니다.

## 2026-11-06 — CLOiD 도구 호출 경로에서 주행 전 boxing prelude 교착 해소

- **배경**: CLOiD 2호기에서 "주방으로 이동해줘" 같은 이동 요청이 항상 실패하고 "박싱자세 해줘"만 동작했습니다. 로그에는 `Inserting cloid_navigation_pose before CLOiD base motion skill 'navigate_to'` 직후 `cloid_navigation_pose 준비 도구가 도구 목록에 없다`는 답변이 남았습니다. `llm_tool_calling=true` 배포의 네이티브 도구 호출 루프(`_run_native_tool_loop`)가 주행 안전 게이트가 삽입한 prelude를 실행하지 않고 "준비 도구를 먼저 호출하세요"로 되돌렸는데, `cloid_navigation_pose`는 `is_internal=true`라 도구 목록에 없어 모델이 영구히 만족시킬 수 없는 교착이었습니다. JSON 응답 경로와 직접 라우팅 경로는 prelude를 그대로 실행해 정상 동작했습니다.
- **조치**:
  - 네이티브 도구 호출 루프에서 삽입된 prelude가 도구 목록에 없으면 게이트가 대신 실행하고, 실행 사실을 뒤따르는 도구 결과의 `navigation_safety_prelude` 필드로 모델에 보고합니다. 모델이 직접 호출할 수 있는 공개 스킬(`stow_for_navigation`)은 기존처럼 "먼저 호출하세요"로 되돌립니다.
  - `execute_skill_chain`이 정책 prelude를 도구 호출 결과 인덱스에서 제외하도록 수정했습니다. prelude가 tool_call을 소모하면 이후 결과가 한 칸씩 밀려 엉뚱한 호출에 붙는 문제가 있습니다. prelude 실패 시 남은 호출은 `NotExecuted`로 보고합니다.
  - `docs/CLOiD_GUIDE.md`의 주행 전 boxing 자세 절에 도구 호출 경로 동작을 추가했습니다.
- **검증**: `task unit-test` 2074 passed(신규 `test_native_planner_contract.py` 3건 포함), `uv run ruff check` · `ruff format --check` 통과.
- **남은 작업**: CLOiD 2호기에서 `llm_tool_calling=true` 상태로 이동 요청 → boxing 자세 실행 → 주행 순서가 실제로 이어지는지 실기 확인이 필요합니다.

## 2026-11-06 — 에이전트 executor 정지 감지·복구(하트비트 워치독) 및 중첩 spin 제거

- **배경**: Former0045에서 `arm_pose` 스킬 대기 이후 에이전트가 "먹통"이 되는 증상이 두 번(15:16, 15:30) 재현됐습니다. py-spy로 보면 `MultiThreadedExecutor`의 wait set이 비어(`nodes_to_use=[]`, `subscriptions=[]`, `timers=[]`) 상태 퍼블리시(1초), joint_states, 액션/서비스 응답이 모두 멈춘 상태였습니다. 팔 서비스 future가 완료되지 않는 상황에서 `_ros_sync.wait_for_future_sync()`가 스킬 콜백 안에서 `rclpy.spin_once()`로 같은 노드를 다시 spin 한 것이 방아쇠였습니다.
- **조치**:
  - `wait_for_future_sync()`에서 중첩 spin을 제거하고 future 완료 콜백을 `threading.Event`로 대기하도록 변경했습니다(타임아웃 시 cancel + 지정 예외 유지).
  - `agent_node/heartbeat_watchdog.py`를 추가했습니다. 별도 스레드가 1초 주기 `/status` 하트비트를 감시(기본 30초)하고, 유실 시 노드를 executor에 재등록한 뒤 경고하며, 다음 점검에도 복구되지 않으면 컨테이너를 비정상 종료해 systemd 재기동을 유도합니다.
  - 상태 타이머를 `ReentrantCallbackGroup`으로 옮겨 기본 그룹의 긴 콜백으로 인한 오탐을 막고, 파라미터 `status_heartbeat_timeout_sec`(기본 30초, 0이면 비활성)을 추가했습니다.
  - `docs/OPERATIONS.md` 파라미터 표를 갱신했습니다.
- **검증**: `task unit-test` 2064 passed(신규 `test_ros_sync.py` 4건, `test_heartbeat_watchdog.py` 6건 포함), `uv run ruff check src/` 통과, 변경 파일 `ruff format --check` 통과. `ros2 launch`가 자식 프로세스 사망 시에도 exit code 0으로 끝나는 것을 로컬 실험으로 확인해 컨테이너 종료는 PID 1 SIGKILL 방식으로 구현했습니다.
- **남은 작업**: 실기에서 멈춤을 강제로 유발해 "복구 → 재기동" 경로를 확인해야 합니다.

## 2026-11-06 — FleetControl capability를 에이전트 등록 스킬 기준으로 보고

- **배경**: Maestro 관제 화면에서 CLOiD 1·2호의 capability가 비어 있었습니다. CLOiD는 컨테이너 안에서 `rclaw launch`를 local 모드로 실행하는데, AI Config Server 기본값 `RC_SKILLS_GUIDE_FILE=config/SKILLS.md`가 docker 모드(`/ros2_ws`) 기준 상대 경로라 작업 디렉터리 `/ws`에서 파일을 찾지 못했고, connector는 경고 없이 빈 manifest를 보냈습니다. 또한 로봇별 `SKILLS.md`는 표가 없는 사용 가이드여서, 표가 없을 때 본문 코드 표기를 모두 수집하던 기존 파서는 사용 불가로 명시된 스킬(`grasp`, `stow_for_navigation` 등)과 `joint1`·`base_link` 같은 비스킬 이름까지 capability로 보고했습니다(Former 카드에서 확인).
- **조치**:
  - `robo_claw_grpc` 노드에 `/robo_claw_agent_node/query_state` 클라이언트(`call_query_state`, timeout 포함)를 추가하고, `RoboClawCommandHandlers.list_skills()`로 등록 스킬 목록을 읽습니다.
  - `FleetConnector.refresh_capabilities()`가 매 연결의 registration 직전에 에이전트 등록 스킬로 manifest를 만듭니다. 내부 스킬은 제외하고 위험도와 input schema를 포함합니다. 에이전트가 응답하지 않으면 최대 60초(2초 간격) 재조회 후 `SKILLS.md` manifest로 대체하고 경고를 남깁니다.
  - `build_capabilities()`는 머리글의 `스킬`/`skill` 열만 사용하고, 스킬 열이 없는 표(파라미터·프레임·관절 표)는 건너뜁니다. 표가 없는 문서에서 코드 표기를 전부 수집하던 대체 규칙을 제거했고, 파일이 없거나 카탈로그 표가 없으면 경고를 남깁니다. 머리글 없는 표는 기존처럼 첫 코드 표기를 사용합니다.
  - `rclaw` local 모드가 `RC_SKILLS_GUIDE_FILE`을 실제 존재하는 절대 경로로 보정합니다(존재하는 절대 경로 유지 → ProjectRoot 기준 상대 경로 → 캐시 `SKILLS.md`). 에이전트의 `skills_guide_file` 인자와 같은 파일을 가리킵니다.
  - `docs/OPERATIONS.md`의 FleetControl capability 설명을 갱신했습니다.
- **검증**: `pytest src/robo_claw_grpc/tests/test_fleet_connector.py` 12건 통과(신규 7건), `src/robo_claw_grpc/tests` 36건 통과·2건은 로컬 환경의 `cv2` 부재로 실패(`test_services.py`, 변경과 무관), `go test ./...`·`go vet ./launcher/` 통과(신규 `TestBuildMergedEnvResolvesSkillsGuideForFleetConnector` 5개 케이스), `ruff check src/robo_claw_grpc` 통과. 기존 `docs/SKILLS.md` 파싱 결과는 변경 전과 동일(106개)함을 확인했습니다. `call_query_state`는 ROS 2 환경이 없어 실기 검증이 필요합니다.

## 2026-11-06 — Nero 팔 PC 구동 구조 점검 결과를 문서에 반영

- **배경**: `nero-arm`을 읽기 전용으로 점검한 결과, `docs/MANIPULATION.md`와 `former_arm_config.yaml` 주석이 실제 운영과 달랐습니다(CAN 수동 활성화·Jazzy 호스트·MoveIt 필요로 기재).
- **조치**:
  - CAN 활성화를 systemd `can0-activate.service` 자동 기동 기준으로 수정하고, 컨테이너 기동을 `~/humble_docker/start_arm.sh`와 마운트·DDS 설정 기준으로 정리했습니다.
  - 드라이버가 `auto_enable`/`control_enabled` 기본값(`true`)으로 재시작되어 `/control/*` 게이트가 상시 열려 있음을 명시하고, 읽기 전용 기동 방법을 추가했습니다.
  - Jazzy 카메라와 Humble 드라이버 혼재 시 `ros2 node list` 실패 증상과 `--no-daemon` 점검 방법을 추가했습니다.
  - `former_arm_config.yaml` 주석에서 MoveIt `move_group` 전제를 제거했습니다(`agx` 백엔드는 드라이버 토픽/서비스를 직접 사용).
- **검증**: yaml 파싱, `git diff --check`, 문서 상대 링크 검증 통과. 코드 변경 없음.
- **남은 작업(환경)**: 드라이버 `control_enabled:=false` 기본 기동, RoboClaw DDS 인터페이스를 유선망으로 정렬, 손목 카메라 배포판 분리, `robo_claw_container` 실행 인자의 토큰 평문 노출 해소(토큰 재발급 포함)는 원격 호스트 변경이라 별도 승인 후 진행합니다.

## 2026-11-06 — discovery 노드가 RMW 그래프 질의 실패로 스캔을 멈추지 않도록 보완

- **배경**: Former0045에서 `robo_claw_discovery_node`가 10초마다 `RCLError: Failed to get node names: empty node name returned by the RMW layer`로 스캔 스레드를 죽이고 있었습니다. `ROS_DOMAIN_ID=4` 도메인에 CycloneDDS가 이름을 해석하지 못하는 participant(Fast DDS 기본값을 쓰는 컨테이너·Jazzy 프로세스)가 섞여 빈 노드 이름이 반환되면 `rcl`이 예외를 발생시키고, `_scan_worker`가 예외를 잡지 않아 그 회차 `robot_capabilities` 퍼블리시가 통째로 사라졌습니다. 결과적으로 기동 직후 한 번 이후 발견 정보가 갱신되지 않았습니다.
- **조치**:
  - `_scan_worker` 전체를 예외 안전하게 감싸고, 실제 수집·퍼블리시 로직을 `_publish_capabilities`로 분리했습니다.
  - `graph_query.call_with_retry` 헬퍼를 추가해 `get_node_names()`를 재시도(기본 2회, 0.2초 간격)로 감싸고, 끝까지 실패하면 빈 노드 목록으로 대체해 topics/services/actions는 계속 퍼블리시하도록 했습니다.
  - 실패 로그는 `log_interval_sec`(기본 600초)와 같은 간격으로만 남기도록 억제했습니다.
- **검증**: `pytest src/robo_claw_discovery/tests` 12건 통과(신규 `test_graph_query.py` 5건, `test_discovery_scan_recovery.py` 2건 포함), `colcon build`/`colcon test --packages-select robo_claw_discovery` 15건 실패 없음, `ruff check`/`ruff format --check` 통과.
- **남은 작업(환경)**: 근본 원인은 도메인의 RMW 혼용입니다. `former_robot`, `former0045_nav`, `realsense_docker`(Humble 기본 `rmw_fastrtps_cpp`)와 nero-arm의 Jazzy `realsense2_camera`에도 `RMW_IMPLEMENTATION=rmw_cyclonedds_cpp`를 지정하거나 별도 도메인으로 분리해야 합니다.

## 2026-11-03 — Former0045 AgileX Nero 팔 Humble 드라이버 도커 연동 및 조작 백엔드 보완

- **배경**: Former0045에 장착된 AgileX Nero(7-DOF) 팔 및 그리퍼(`agx_gripper`)가 구동되지 않는 문제를 해결하기 위해, 팔 제어 PC(`nero-arm`, `192.168.50.202`)에서 `nero_humble:1.0` Docker 컨테이너를 기동하여 Humble ROS 2 환경을 일치시키고, RoboClaw `AgxDriverBackend`를 보완하여 실기 하드웨어 움직임을 검증했습니다.
- **조치**:
  - **Humble 드라이버 컨테이너 상시 기동**: `nero-arm`에 `nero_arm_driver`(`nero_humble:1.0`, `--restart unless-stopped`, `speed_percent:=20`, `effector_type:=agx_gripper`, `auto_enable:=true`)를 기동하고 CAN 인터페이스(`can0`, 1Mbps) 통신 연결을 완료했습니다.
  - **그리퍼 단독 제어 분리**: 드라이버의 `move_j` 콜백이 팔 관절을 포함할 경우 모터를 강제 구동하는 특성을 고려하여, `targets`가 오직 `gripper`만 포함할 때는 `name: ['gripper']`만 발행하여 팔 관절 간섭 없이 안전하게 동작하도록 분리했습니다.
  - **생략 관절 피드백 보존**: 팔 관절 제어 시 지정되지 않은 관절을 피드백(`_latest_joint_state`)에서 복원하여 드라이버가 0.0으로 리셋하는 현상을 방지했습니다.
  - **스케줄러 사전 등록**: `AgentNode.__init__`에서 manipulation 런타임을 사전 초기화(`runtime._ensure_backend()`)하여 노드가 executor에 등록되기 전에 토픽 구독자/발행자가 정상 생성되도록 구성했습니다.
  - **설정 및 한계값 반영**: `former_arm_config.yaml`에 그리퍼 프리셋(open: 0.05m, close: 0.0m)을 등록하고, `ROBOT_LIMITS.former_arm.json`에 `gripper` 범위([0.0, 0.1]) 및 관절 마진을 보정했습니다.
  - **문서화**: `docs/MANIPULATION.md`에 Nero 팔 드라이버 기동 가이드, CAN 설정, 토픽/서비스 인터페이스 계약, 실기 검증 결과 및 피드백 콜백 스케줄링 트러블슈팅 가이드를 정리했습니다.
- **검증**: `pytest src/robo_claw_agent/tests/test_agx_backend.py` 15건 전체 통과, 실기 하드웨어 그리퍼 열기(50mm, `gripper: 0.0498m`) 및 닫기(`gripper: 0.00038m`) 물리적 구동 확인.

## 2026-11-04 — 대시보드에서 AI Config 서버 접속 정보를 직접 입력해 시나리오 동기화

- **배경**: `rclaw former kon47` 처럼 CLI 로 실행하면 환경(`kon47`)이 CLI 내부에만 존재하고 dashboard 노드의 `config_environment` 인자로 전달되지 않았습니다. 그 결과 `config_environment`·`config_server_url` 이 빈 값이 되어 `scenario_runner` 가 원격 조회와 로컬 캐시 조회를 모두 건너뛰었고, 웹에서 "AI Config 서버에서 불러오기" 를 눌러도 내장 기본 시나리오만 다시 그려져 무반응처럼 보였습니다. Docker 로 기동한 대시보드는 호스트의 CLI 설정 파일과 캐시 디렉토리도 볼 수 없어 환경변수 주입만으로는 해결되지 않습니다.
- **조치**:
  - 시나리오 패널에 **서버 설정** 입력(서버 URL·로봇 이름·환경·디바이스 토큰)을 추가하고 브라우저 `localStorage`(`rc.scenario.config`)에만 저장하도록 했습니다. CLI·launch 에는 값을 넣지 않습니다.
  - `POST /api/scenarios/sync` 를 추가해 입력값을 JSON 본문으로 받습니다. 디바이스 토큰이 쿼리·접근 로그에 남지 않도록 본문으로만 전달하고, URL 은 `http(s)://host[:port]` 만 허용하며 로봇/환경은 `[A-Za-z0-9._-]` 로 제한합니다. 권한은 `readonly` 이상입니다.
  - 동기화 값은 `ScenarioConfig` 를 덮어써 이후 `GET /api/scenarios?refresh=1` 과 실행/보고서 라벨에도 유지되며, 캐시 경로는 `<robot>_<environment>` 조합으로 다시 계산합니다. 응답에는 토큰을 포함하지 않고 `device_token_set` 만 노출합니다.
  - 원격 조회를 건너뛰었거나 실패한 경우 사유를 `warning` 으로 반환하고(누락 항목, 인증 실패 `HTTP 401/403`, 활성 시나리오 없음 `HTTP 404` 구분), 웹 UI 는 경고 박스와 출처·시각 라벨(`(AI Config 서버 · 14:03:21)` 등)로 결과를 표시합니다. 설정 없이 버튼을 누르면 요청 없이 누락 항목을 안내합니다.
  - `docs/DASHBOARD.md` 를 갱신하고 내장 기본 시나리오 단계 수 표기(13→11)를 실제 코드와 맞췄습니다.
  - 디바이스 토큰 파일 `.device_token` 을 `.gitignore` 에 추가해 실수로 커밋되지 않게 했습니다.
- **검증**: `pytest src/robo_claw_dashboard/tests` 355건 통과(신규 `tests/test_scenario_sync.py` 16건 포함), `task unit-test` 1985건 통과, `ruff check`/`ruff format --check` 통과, `node --check web/assets/app.js` 통과. 실제 AI Config Server(`http://192.168.50.47:30180`)에 대해 실제 HTTP 계층(`handle_request` → route → service → runner)으로 `former/factory` 동기화 시 `source=remote`·11건 수신·캐시 파일 생성, 시나리오가 없는 `former/kon47` 에서는 `404` 안내 경고와 내장 기본값 대체를 확인했습니다. 같은 경로를 실제 디바이스 토큰으로 재검증해 원격 11건 수신·캐시 생성·잘못된 토큰의 `401` 안내·대시보드 토큰 없는 요청의 `401` 거부를 확인했고, 디바이스 토큰은 어드민 엔드포인트에서 `401` 로 거부되는 것도 확인했습니다. 등록된 활성 시나리오는 `butler/office`, `former/factory`, `default/default` 세 조합입니다.

## 2026-11-03 — 대시보드 시나리오 테스트 실행·보고서 다운로드 및 Docker 빌드 보완

- **배경**: 로봇에서 시스템 서비스로 기동 중인 RoboClaw를 중지하지 않고도 AI Config Server의 테스트 시나리오를 받아 실행하고 결과 보고서를 내려받을 수 있도록 웹 대시보드(`robo_claw_dashboard`)에 시나리오 검증 기능을 통합했습니다. 또한 Docker 이미지 빌드 시 `robo_claw_dashboard` manifest 복사 및 vendored 메시지 CMake 경로가 빠져 있던 문제를 함께 수정했습니다.
- **조치**:
  - `robo_claw_dashboard` 도메인(`scenario_models.py`, `scenario_evaluator.py`, `scenario_report.py`)과 비동기 실행기(`scenario_runner.py`)를 추가해 AI Config Server/캐시/로컬 파일/내장 13단계 기본 시나리오 로드, 단일 실행 락(`409 Conflict`), 스텝별 실시간 상태 추적, Markdown(`.md`)/JSON(`.json`) 보고서 생성을 구현했습니다.
  - `/api/scenarios`, `/api/scenarios/run`, `/api/scenarios/cancel`, `/api/scenarios/status`, `/api/scenarios/report` 엔드포인트와 `readonly`/`control` 권한 정책을 연결하고, 대시보드 웹 UI(`web/index.html`, `web/assets/app.js`, `web/assets/style.css`)에 시나리오 검증 패널을 추가했습니다.
  - `Dockerfile`의 rosdep manifest 복사 단계에 `src/robo_claw_dashboard/package.xml`을 추가하고 `colcon build` CMake 인자에 `task_manager_msgs_DIR`와 `tofu_msgs_DIR`를 명시했습니다.
- **검증**: `src/robo_claw_dashboard/tests/` 전체 통과, `ruff check`/`ruff format --check` 통과, `node -c` JS 구문 검사 통과, `scripts/check_docker_deps.py` 통과.

## 2026-11-02 — 스킬 선택 방식을 설정 서버에서 선택할 수 있게 합니다

- **배경**: `llm_tool_calling`은 코드 파라미터와 `agent.yaml`에만 있어서 설정 서버 프로필에서 네이티브 도구 호출과 JSON 응답 경로를 바꿀 수 없었습니다. 복합 명령 처리도 이 값에 좌우되는데(도구 호출 경로는 분해기를 우회) 운영 중 선택할 방법이 없었습니다.
- **조치**:
  - 공통 컨트랙트에 `llm.tool_calling`(`RC_LLM_TOOL_CALLING`, API `llm_tool_calling`)을 등록해 계약 버전을 2.12.0으로 올리고, 벤더링 컨트랙트와 생성 아티팩트를 갱신했습니다.
  - `.env.example`, launch 인수(`_common_launch_args.py`, `robo_claw.launch.py`, `robo_claw_sim.launch.py`), docker 실행 스크립트, `rclaw` 인수 매핑·요약을 같은 이름으로 연결했습니다. 값이 비어 있으면 launch 인수를 만들지 않아 노드 기본값(`true`)이 유지됩니다.
- **검증**: `./rclaw contract check` 통과, `go vet ./...`·`go test ./...` 통과, `pytest src/robo_claw_bringup/tests` 63건 통과, 관련 에이전트 테스트 52건 통과.
- AI Config Server 저장소에도 같은 계약 필드를 프로필 모델·`.env` 출력·설정 UI에 연결했습니다(별도 저장소 커밋).
- **남은 작업**: `rcf-config-contract`에 `v2.12.0` 태그를 만들어야 `--version` 경로의 원격 릴리스 다운로드가 동작합니다. 현재 두 소비 저장소는 로컬 번들(`--from`)으로 갱신된 상태입니다.

## 2026-11-02 — BT·QA·CLOiD 문서를 현재 코드와 맞추고 CLOi 모션 카탈로그를 연결합니다

- `docs/behavior-tree/` 3개 문서가 2026-10-06 이후 구조 변경을 반영하지 못하고 있었습니다.
  `autonomous_act` patrol 트리에는 지도 준비 게이트(`InitializeMapStatus`,
  `MapReadyGate`, `CheckHasMap`, `CheckMapCoverage`, `RunExploreOnce`)가 없고, 대신
  `LocalObservationNode`(목적지 없음 시 제자리 관찰)와 `CheckAutonomousActive` 재확인이
  `PerCycleWork` 에 들어 있습니다. `DecideAndAct` 앞에는 `ResolveCleanupHandoff` 가 추가되어
  정리 대상이면 LLM 재계획 없이 위임/불가 판정을 확정합니다.
- 같은 이유로 `min_coverage_pct`, `exploration_radius`, `has_map` 은 호환성용 deprecated
  파라미터임을 명시했습니다(지도 탐험은 `explore` 스킬 담당). Blackboard 표에는
  `patrol_*`, `stationary_observation_*`, `cleanup_handoff_*` 키를 추가했습니다.
- `validation/README.md` 는 2026-10-06 최초 작성 상태여서 그 뒤 추가된 정리 태스크 실험
  (`validation/cleanup-experiment/`, `scripts/cleanup_run_report.py`)과 System 1 라우터
  평가(`validation/system1/run_laya_tests.sh`, `scripts/eval_tool_calling.py`)를 C·D 절로
  추가했습니다.
- `README.md` 패키지 표에 `robo_claw_dashboard`, `robo_claw_cli` 를 넣고, 주요 특징에 자리
  양보 협상(`request_yield_slot`)을, 자동화 검증 절에 정리 태스크 실험과 라우터 평가를
  추가했습니다. 중복으로 들어 있던 `docs/behavior-tree/README.md` 표 행도 하나로 합쳤습니다.
- `docs/CLOiD_GUIDE.md` 에 모션 카탈로그 절을 추가해 `/task_manager/motion_map` 우선,
  `cloid_motion_catalog_file` fallback, 2026-11-02 실측 83개 모션 스냅샷
  ([MOTION_CATALOG.md](cloid/motion_list/MOTION_CATALOG.md))을 연결했습니다.
- `docs/PEER_COLLABORATION.md` 에 남아 있던 "요청자는 기존 좌표 방식으로 폴백" 문장을
  삭제했습니다. 좌표 기반 자세 공유는 `645c4e0` 에서 제거되어 폴백 경로가 없습니다.
- 검증: 저장소 전체 마크다운 상대 링크 검사(깨진 링크 0), `task lint-skills`,
  `task lint-prompt-tone` 통과. 코드 변경은 없습니다.

## 2026-10-29 — former0045 재부팅 후 네비게이션 정지를 고치고 베이스 감시·준비 게이트를 붙입니다

- former0045 가 재부팅 뒤 네비게이션이 동작하지 않았습니다. nav2 lifecycle 은 `active` 였고
  amcl 도 살아 있었는데 `/base_controller/odom` publisher 가 0개, `odom→base_link` TF 가
  없었습니다. amcl 은 모든 스캔을 `Message Filter dropping` 으로 버리고 있었습니다.
- 원인은 DDS 설정이었습니다. `/home/former/cyclonedds_conf/cyclonedds.xml` 이 부팅 3초 뒤에
  올라오는 USB 이더넷(eth1)에만 바인딩되어, base 컨테이너의 `ros2_control_node` 와
  `robot_state_publisher` 가 `rmw_create_node: failed to create domain` 으로 exit -6 으로
  죽었습니다. 이어서 controller spawner 3종(`joint_state_broadcaster`, `base_controller`,
  `former_io_controller`)이 `empty node name returned by the RMW layer` 로 죽어
  컨트롤러가 하나도 올라오지 않았습니다. eth1 은 NERO 팔 PC(192.168.127.10, ROS 2 jazzy,
  같은 `ROS_DOMAIN_ID=4`)와 직결된 링크라 같은 도메인에 다른 배포판 노드가 섞인 상태였습니다.
  launch 프로세스는 살아 있어 `docker --restart` 정책도 발동하지 않았습니다.
- 조치 1: 설정을 정상 동작하던 eth0 바인딩으로 되돌리고 base 컨테이너를 재기동했습니다.
  spawner 3종이 모두 `Configured and activated` 로 끝나고 `/base_controller/odom`
  publisher 1, `odom→base_link` TF(`[0, 0, 0.085]`, 0047 과 동일), `/amcl_pose` 정상 발행,
  `/navigate_to_pose` action 서버까지 확인했습니다.
- 조치 2: 재발 방지를 위해 `former/autostart/` 에 베이스 unit 템플릿
  (`former_bringup.service.in`, 전경 실행 `Restart=always`), 공통 DDS 설정
  (`cyclonedds.xml`, 설치 시 타임스탬프 백업), `wait_for_net.sh`(DDS 인터페이스 주소 대기),
  `wait_for_base.sh`(nav 기동 전 `/base_controller/odom` 대기), 베이스 watchdog
  (`former_bringup_watchdog.sh` + `.service`/`.timer`, 60초 주기, 30분 3회 한도)를 넣었습니다.
- 조치 3: `install_autostart.sh` 에 `base` 대상을 추가해 DDS 설정·베이스 unit·watchdog 을
  로봇마다 같은 파일로 설치하도록 했습니다(기존에는 베이스 unit 과 DDS 설정이 로봇에만 있고
  0045/0047 내용이 서로 달랐습니다). nav unit 에는 `wait_for_base.sh 120` 준비 게이트를 넣어
  "컨테이너 생성"이 아니라 "베이스 준비" 기준으로 순서를 잡습니다. 두 대기 스크립트는 시간
  초과를 실패로 처리하지 않습니다(베이스 지연으로 기동을 막지 않고 경고만 남깁니다).
- 검증: 스크립트 `bash -n`, unit 렌더 결과 `systemd-analyze verify`, 각 스크립트의 정상·
  시간초과·오류 경로를 로컬과 실기에서 실행해 확인했습니다. 실기 0045 에서 `ros2 control
  list_controllers`(`base_controller ... active`)와 `/base_controller/odom` publisher 확인
  명령이 그대로 동작하는 것도 확인했습니다. 재부팅 검증 결과는 아래 두 항목에 적었습니다.
- 문서: `former/FORMER_GUIDE.md` 10절(unit 구성·베이스 준비·DDS 설정·설치 절차와
  같은 증상의 진단 절차)을 갱신했습니다.
- 재부팅 검증 1차(2026-10-29 18:14, 두 로봇): base·nav·agent unit 모두 `active`,
  `NRestarts 0`, `base_controller` active, `/base_controller/odom` publisher 1,
  `odom→base_link` TF 존재, `/amcl_pose` 발행, nav 로그의 `Message Filter dropping`
  0건입니다(사고 당시에는 5분에 239건).
- 같은 재부팅에서 준비 게이트 버그를 하나 더 잡았습니다. 베이스 unit 은 `Type=simple` 이라
  `docker run` 프로세스가 뜨는 순간 started 로 보고되므로, nav 의 `ExecStartPre` 시점에는
  컨테이너가 아직 Running 이 아니었고 게이트가 “실행 중이 아닙니다” 경고를 남기고 즉시
  포기했습니다(18:15:38 로그). 컨테이너 기동과 `/base_controller/odom` 공개를 하나의 시간
  상한 안에서 함께 기다리도록 고쳤습니다.
- 재부팅 검증 2차(2026-10-29 18:25, 게이트 수정 반영 후, 두 로봇): base unit 시작
  18:26:16/18:26:28, nav unit 시작 18:26:24/18:26:36 으로 게이트가 컨테이너 기동을 기다린 뒤
  `wait_for_base: /base_controller/odom publisher 준비됨 (5s)` 를 남기고 nav2 를
  출발시켰습니다. `NRestarts` 는 base·nav 모두 0, `map→base_link` TF 는 initpose 와 일치
  (0045 `[-0.518, -0.527, 0]`, 0047 `[-0.532, -0.017, 0]`), nav 로그의
  `Message Filter dropping`·`process has died` 는 0건입니다. watchdog 은 부팅 +180초
  (18:28:09)에 첫 실행으로 `Succeeded`, 이후 60초 주기로 돕니다.

## 2026-10-29 — former0045 부팅 자동 시작을 추가하고 두 로봇의 RoboClaw 에이전트를 부팅 시 기동합니다

- former0047 에만 있던 nav2 부팅 자동 시작을 former0045 에도 적용하고, 두 로봇의
  RoboClaw 에이전트(`rclaw launch former kon4X --docker`)도 부팅 시 자동 기동하도록
  `former/autostart/` 에 unit 템플릿 2종(`former_nav_bringup.service`,
  `roboclaw_bringup.service`)과 설치 스크립트 `install_autostart.sh` 를 모았습니다.
  로봇별 복제 대신 로봇 id 를 인자로 받아 치환하는 방식입니다.
- `rclaw` 는 에이전트 컨테이너를 `docker run -it` 으로 띄우는데 systemd 에는 TTY 가
  없어 `the input device is not a TTY`(exit 1) 로 즉시 종료됩니다. `run_roboclaw.sh` 가
  `script -q -e -c ...` 로 pty 를 붙여 전경 실행하고, 종료 코드로 `Restart=on-failure`
  (20초) 재기동 여부를 판단합니다.
- `--device /dev/ttyACM0` 은 두 로봇에 없는 노드지만, 컨테이너가 `--privileged` 로 뜨기
  때문에 기동에 지장이 없습니다(실측: `--privileged` 없이는 실패, 있으면 통과). 대화형
  셸에서 직접 실행하면 TTY 가 있어 지금까지 문제가 드러나지 않았습니다. 그래서 rclaw
  바이너리는 수정하지 않았습니다.
- `former0045/run_nav_stable.sh` 에 former0047 과 같은 `RC_FOREGROUND=1` 전경 모드를
  넣어 systemd 가 `docker run` 수명을 감시할 수 있게 했습니다. 기존
  `former0047/install_nav_autostart.sh` 와 `former_nav_bringup.service.in` 은
  `former/autostart/` 로 통합해 제거했습니다.
- 0045 의 `run_former_env.sh` 는 0047 과 달리 TTY 플래그 처리가 없어, systemd 처럼
  TTY 가 없는 환경에서 `-it` 를 붙여 `the input device is not a TTY`(exit 1) 로
  nav2 가 재기동 루프(15초)에 걸렸습니다. 실제 TTY 판별(`[ ! -t 0 ] || [ ! -t 1 ]`)로
  `-i` 만 남기는 0047 로직을 그대로 백포트했고, 수정 후 재기동 없이 nav2 가 정상
  기동했습니다.
- 검증: 두 로봇에서 unit 설치 후 `systemctl is-active`, `docker ps`, `journalctl` 로
  nav2·에이전트 컨테이너 기동을 실제 확인했습니다. 재부팅 후 자동 기동은 **미검증**입니다.


- 자리 양보 선확인(`yield_precheck_mode=ask`)이 `navigate_to` 실행 안에만 있어서,
  동료가 위임한 이동(`autonomous_cooperate`의 `execute_task`)과 자율협동 장소 순회는
  동료에게 묻지 않고 출발했습니다. 좌표만 담긴 이동은 장소 이름이 없어 `navigate_to`도
  선확인을 건너뛰었습니다.
- 선확인 규칙을 `skills/yield_precheck.py`로 모아 `navigate_to`·동료 위임 이동·장소
  순회가 같은 판단을 쓰도록 했습니다. 좌표만 있을 때는 자기 시멘틱 맵에서 1.0m 이내의
  장소 이름을 되짚어 요청하며, 이름을 찾지 못하면 좌표를 넘기지 않는 원칙대로 묻지
  않습니다. `navigate_to`가 장소 이름으로 직접 묻는 경우에는 중복 요청하지 않습니다.
  선확인은 여전히 이동을 막지 않고(fail-open), 응답 시간 상한은 70초입니다.
- `docs/PEER_COLLABORATION.md`의 요청자 흐름을 실제 동작(goal 전송 전 선확인)에 맞게
  고치고, 세 경로가 모두 선확인한다는 점과 공용 모듈 위치를 적었습니다.
- 검증: `task unit-test` 1877건 통과(신규 20건 — 공용 규칙 14건, 동료 위임·순회 6건),
  `uv run ruff check` 통과. 실기 로봇에서 동료 요청 이동의 선확인은 **미검증**입니다.

## 2026-10-28 — 정리·순찰 순회 목록에서 같은 위치의 중복 장소를 하나만 남깁니다

- 시맨틱 맵으로 순회 후보를 제한한 뒤에도 실기 RAG에는 같은 장소가 이름만 달리해(
  `주방`/`주방 식탁`, `안방`/`안방 (Former)`) 여러 건 남아 있어 집 범위 정리가 여전히
  10곳 안팎을 순회했습니다. `_remembered_place_candidates`가 이름·좌표가 같거나, 좌표가
  `0.75m` 이내이거나, 뒤에 붙은 로봇 라벨만 다른 이름을 같은 장소로 보고 한 건만
  남깁니다. 표준 이름(`안방`)이 있으면 그쪽을 남기고, 없으면 라벨이 붙은 이름을 그대로
  씁니다.
- 이름 뒤의 로봇 라벨 괄호(`(Former)` 등)는 어느 로봇 맵에서 기록했는지만 표시한
  것이고 다른 로봇 맵에는 존재하지 않습니다. 이 때문에 `request_yield_slot`의
  `target_place="안방 (Former)"`가 수신측에서 `denied / unknown_place`로 거부됐습니다.
  `_resolve_target_coordinates`가 정확한 이름으로 해석하지 못한 경우에만 라벨을 뗀 표준
  이름으로 한 번 더 시도하고, 그마저 실패하면 좌표를 추측하지 않고 `None`을 돌려줍니다.
  괄호 안이 로봇 라벨 형태가 아니면(`회의실 (2층)`) 이름을 줄이지 않습니다.
- 이 괄호는 코드가 붙이는 값이 아닙니다. `rag_add`로 위치를 저장할 때 넘긴
  `location_name`이 그대로 시맨틱 맵 키가 되므로, 로봇 이름이 들어간 이름으로 저장한
  기록이 그대로 두 건의 장소가 됩니다. 라벨이 붙은 이름을 새로 저장하지 않도록
  `docs/PEER_COLLABORATION.md`, `docs/SKILLS.md`, `docs/behavior-tree/02-autonomous-act.md`에
  기준을 적었습니다.
- `현재 위치`·`여기`·`마지막 위치`처럼 로봇 자신의 위치를 가리키는 이름도 같은 이유로
  장소가 되어 순회 목록에 섞였습니다. `semantic._is_self_location_name`이 위치 지시어만으로
  이루어진 이름을 판정해 `add_object_location`·`rag_add` 위치 승격·순회 목록에서
  제외합니다. 지시어에 실제 장소명이 붙어 있으면(`거실 소파`) 장소로 남깁니다.
  기존에 저장된 항목은 지우지 않고 목록에서만 빠집니다.
- 검증: `task unit-test` 1912건 통과(신규 11건), `task lint` 통과. 실기 로봇의 실제
  시맨틱 맵 정리와 순회 횟수 감소는 **미검증**입니다.

## 2026-10-28 — 이미지 빌드에서 greenlet이 빠져 robo_claw_grpc가 기동 직후 종료되던 문제

- cloid 2호기 이미지에서 `robo_claw_grpc`가 `ImportError: The SQLAlchemy asyncio module requires
  that the Python 'greenlet' library is installed`로 죽었습니다. `Dockerfile`이 `sqlmodel>=0.0.21`(
  범위만 지정)으로 설치하면서 sqlmodel 0.0.48 → SQLAlchemy 2.1.3이 해석됐고, SQLAlchemy 2.1은
  `greenlet`을 `[asyncio]` extra로만 설치합니다. 개발 환경(`uv.lock`: sqlmodel 0.0.38, SQLAlchemy
  2.0.49)은 `greenlet`이 함께 설치되어 재현되지 않았습니다.
- `Dockerfile`은 `sqlmodel==0.0.38`과 `sqlalchemy[asyncio]==2.0.49`로 고정하고, `pyproject.toml`은
  `sqlmodel>=0.0.38,<0.0.48`로 상한을 두었습니다. `scripts/check_docker_deps.py`의
  `LOCK_PINNED`/`DOCKER_ONLY`에 사유와 함께 등록하고 회귀 테스트(`test_docker_dependency_pins.py`)를
  추가했으며, `docs/DOCKER_GUIDE.md`에 SQLAlchemy asyncio 규칙을 명시했습니다.
- 검증: `task deps-check` 통과, `test_docker_dependency_pins.py` 17건 통과. 이미지 재빌드 후 실기
  기동은 **미검증**입니다.

## 2026-10-28 — 자율 순찰(autonomous_act)도 기억된 장소를 한 바퀴 돌면 자동 종료합니다

- `autonomous_act(mode='patrol')`은 `stop_autonomous` 전까지 무한 루프였습니다. 이제 시맨틱 맵에
  저장된 장소를 한 번씩 시도하면 스스로 종료합니다. 이동에 실패한 장소도 "시도"로 기록해 도달 불가
  장소 때문에 순찰이 끝나지 않는 상태를 막고, 기억된 장소가 없으면 제자리 4방향 관찰을 한 번
  수행한 사이클 뒤 종료합니다.
- `patrol_nodes._patrol_sweep_complete(memory, attempted)`가 한 바퀴 판정을 담당하고,
  `PatrolNextPlaceNode`가 `patrol_attempted_places`에 시도한 장소를 기록합니다.
  `_build_patrol_loop`의 while 루프는 매 사이클 tick 뒤에 이 조건을 확인해 종료하며, 종료 메시지에
  순회한 장소 수를 알립니다.
- 반복 순찰이 필요한 경우는 기존 `patrol` 스킬(`rounds=0`)을 사용합니다. 스킬 설명·시스템 프롬프트·
  former/stretch3 가이드·`docs/SKILLS.md`·`docs/behavior-tree/02-autonomous-act.md`·
  `docs/PEER_COLLABORATION.md`와 생성 카탈로그를 갱신했습니다.
- 검증: `task unit-test` 1704건 통과(신규 5건 — 한 바퀴 판정, 기억된 장소 없음, 실패/성공 시도 기록,
  스킬 종료 조건), `task lint` 통과. 실기 로봇에서의 순찰 종료 시점은 **미검증**입니다.

## 2026-10-28 — 집안 정리(tidy_home)는 기억된 모든 장소를 한 번씩 돌고 종료합니다

- `tidy_home(scope='home')`는 원래도 장소를 한 번씩 순회한 뒤 마지막 장소에서 종료했지만,
  순회 목록이 안전 상한 `_MAX_HOME_PLACES=20`에서 잘려 21번째 이후 장소는 확인하지 못했습니다.
  이제 기본값은 상한 없이 "시맨틱 맵에 저장된 모든 장소"이며, 실행당 확인 장소 수를
  제한해야 할 때는 `max_places`(int, 기본 0=전체)를 지정합니다.
- 장소마다 `[i/N] '<장소>' 장소를 확인합니다.` 진행 메시지를 보내 남은 장소와 종료 시점을
  알 수 있게 했고, 모든 장소를 확인하면 `기억된 장소 N곳을 모두 확인하고 정리 작업을 마쳤습니다.`로
  끝납니다. 도달 불가·관찰 실패·방향 복귀 실패로 확인하지 못한 장소가 있으면 기존처럼
  "정리 대상 유무를 확정할 수 없다"고 보고합니다.
- 순회 종료 여부를 판정하는 상태 집합을 `_INCOMPLETE_PLACE_STATES`로 모아 종료 메시지와
  요약이 같은 기준을 쓰도록 정리했습니다. 스킬 설명·파라미터 스키마(`max_places`)와
  생성 카탈로그(`validation/system1/skill_catalog.json`)를 갱신했습니다.
- 검증: `task unit-test` 1699건 통과(신규 4건 — 상한 없는 전 장소 순회, `max_places` 제한,
  음수 거부, 마지막 장소 뒤 종료·전체 확인 메시지), `uv run ruff check src/`,
  `scripts/validate_skill_catalog.py --strict-docs`, `scripts/check_prompt_tone.py` 통과.
  실기 로봇에서의 순회 종료 시점은 **미검증**입니다.

## 2026-10-28 — 정리·순찰 장소 순회를 시맨틱 맵 장소로 제한합니다

- "집안 정리해줘"(`tidy_home`)의 집 범위 순회가 RAG 벡터스토어 전체(`limit=100`)를 후보로
  쓰던 탓에, 같은 장소가 주행 기록·수동 노트마다 이름을 달리해 최대 20곳까지 중복 순회되던
  문제를 고쳤습니다. 순회 대상은 시맨틱 맵(`memory.semantic.json`)에 저장된 장소로 제한하고,
  이름(공백·대소문자 무시)과 좌표(1mm) 기준으로 중복을 제거합니다.
- `skills/autonomous_skill/helpers.py`에 `_remembered_place_candidates`를 추가해
  `tidy_home`(집 범위), `autonomous_act` 순찰(`patrol_nodes._gather_place_candidates`),
  자율협동 정리 순회(`cooperate_autonomous._semantic_sweep_places`)가 같은 규칙을 쓰도록
  통일했습니다. `autonomous_act`의 `EnsurePlacesRegistered`는 RAG 좌표를 시맨틱 맵에 승격할 때
  기존 장소와 0.15m 이내면 등록하지 않도록 허용 오차를 두어, 같은 장소가 이름만 달리해
  시맨틱 맵에 다시 쌓이지 않게 했습니다. RAG의 장소 지식은 방 하나를 지정한
  `tidy_home(scope='room')`과 `navigate_to`·`get_location`의 이름→좌표 해석에만 사용합니다.
- 시맨틱 맵에 장소가 없으면 순회를 시작하지 않고 미기억 상태로 끝납니다(집 범위는
  `no_remembered_places`). 스킬 설명·시스템 프롬프트·stretch3 정리 가이드를 새 규칙에 맞추고
  생성 카탈로그(`validation/system1/skill_catalog.json`)를 재생성했습니다.
- 검증: `task unit-test` 1695건 통과(신규 6건 — 순찰 시맨틱 맵 전용, RAG 전용 장소 제외,
  이름·좌표 중복 제거, 메모리 API 부재, 빈 시맨틱 맵, RAG 근접 좌표 미등록),
  `uv run ruff check src/`, `scripts/validate_skill_catalog.py --strict-docs` 105/105,
  `scripts/check_prompt_tone.py` 통과. 실기 로봇에서의 순회 결과는 **미검증**입니다.

## 2026-10-28 — 대시보드에 RoboClaw 로그 패널을 추가합니다

- 대시보드에 "로그" 카드를 추가했습니다. `/rosout`(`log_topic`, 기본값)을 구독해 에이전트를 포함한
  모든 ROS 2 노드의 최근 로그를 화면에 보여 주고, 레벨(이상)·검색어·줄 수로 좁혀 볼 수 있습니다.
- 보관은 고정 크기 링 버퍼(`log_buffer_size`, 기본 500줄)로 제한해 로봇을 오래 켜 두어도 메모리가
  늘지 않습니다. 로그 폭주 시 응답 크기는 `limit`(기본 200, 최대 2000)으로 잘라 냅니다.
- "파일로 저장"은 `/api/logs/export` 로 현재 필터 조건의 로그를 `robo_claw_log_<시각>.log` 로
  내려받습니다. 기계 분석용 `format=jsonl` 도 지원합니다.
- 로그 조회/내보내기는 `readonly` 권한으로 제한했고, 쿼리 문자열이 붙은 요청이 공개 경로로 판정되어
  인증을 우회하지 않도록 권한 판정에는 쿼리를 뗀 경로만 넘깁니다.
- 검증: `test_logs.py`(도메인 40건), `test_logs_js.py`(로그 포맷·파일명·쿼리), `test_http_router.py`
  (`/api/logs`, `/api/logs/export`, 쿼리 붙은 static)·`test_http_handlers.py`(쿼리 인증 우회 방지)·
  `test_service.py`(버퍼 없음/오류 시 안전한 기본 응답)를 추가해 dashboard 테스트 251건이 통과했습니다.
  ROS 2 스모크에서 별도 노드가 남긴 `/rosout` 로그를 `/api/logs`·`/api/logs/export` 로 확인했습니다.

## 2026-10-27 — 동료 로봇 표시와 상태 갱신 정지 문제를 고칩니다

- 동료 로봇이 표시되지 않은 원인은 두 가지였습니다. 대시보드가 에이전트 노드의
  `/robo_claw_agent_node/list_peers` 를 호출했지만 에이전트는 이 서비스의 서버를 제공하지
  않았고(messenger 를 호출하는 클라이언트만 보유), 응답 필드도 `name` 으로 읽어 실제 필드
  `peer_name` 과 달랐습니다. messenger 노드의 `list_peers` 를 기본으로 쓰고(`peers_service`
  파라미터, 실패 시 에이전트 경로 폴백), `peer_name`/`host`/`port` 를 표시하도록 고쳤습니다.
- 상태가 변하지 않아 보인 원인은 분당 요청 한도였습니다. `/api/status` 폴링이 429 를 받으면
  화면 갱신이 멈추고 헤더에만 오류가 남았습니다. 폴링 간격을 3초로 조정하고, 429/오류 시
  "요청 한도 초과 — N초 후 재시도"로 표시하며 최대 15초까지 백오프하도록 했습니다.
  중복 요청도 막았습니다(단일 in-flight).
- 검증: former0047 에서 읽기 전용 스킬 실행 중 `/api/status` 가 `EXECUTING`/스킬명을 정상
  반영하는 것을 확인했고, 0.2초 폴링으로 한도 초과(429)를 재현해 백오프 동작을 확인했습니다.
  `tests/test_peers.py` 신규(6건)로 `peer_name` 매핑·이름 폴백·포트 파싱을 검증합니다.

## 2026-10-27 — 지도 이미지가 상하 반전되어 그려지던 문제를 고칩니다

- ROS OccupancyGrid는 row 0이 월드 아래쪽(원점)인데, 캔버스는 위가 0이라 지도 이미지를
  세로로 뒤집지 않고 그려 마커가 지도에 대해 상하 반대로 보였습니다(좌우는 정상).
- 지도 이미지를 그릴 때 row 순서를 뒤집고, 이미지 사각형/row→캔버스 y 계산을
  `web/assets/map_geometry.js`로 옮겼습니다.
- 실측 확인(former0047, 지도 324×307 @0.05, origin (-5.95,-4.95), 위치 (6.577,-2.118)):
  수정 전 마커 아래 픽셀이 데이터 row 250(미확인 255)이었고, 수정 후 row 56(자유공간 0)으로
  로봇의 실제 셀과 일치합니다.
- `tests/test_map_geometry.py`에 지도 이미지 세로 반전과 이미지 사각형/row 매핑 회귀 테스트를
  추가했습니다.

## 2026-10-27 — 실행 설정 패널에서 기본값 사용 항목을 흐리게 구분합니다

- 프로필/launch에서 값을 작성하지 않아 기본값이 쓰인 파라미터를 흐리게 표시하고, 요약에
  `기본값 N개(흐림)`을 함께 보여 줍니다.
- 기본값 판정은 계약 기본값(`contracts/runtime-contract.json`)과 launch가 실제로 쓰는
  파라미터 파일(`agent.yaml` + 에이전트 `robot_config`에 해당하는 `<robot>_config.yaml`)을
  병합해 비교합니다. 두 출처에 없는 값은 `unknown`으로 두고 흐리게 표시하지 않습니다.
- 대시보드 자신의 파라미터는 선언 시점 기본값을 그대로 기록해 비교합니다.
- 계약 기본값 JSON을 대시보드 패키지에 함께 설치해(`share/robo_claw_dashboard/config/`)
  컨테이너에서도 기본값을 알 수 있게 했습니다. 경로는 `param_default_files`,
  `contract_file` 파라미터로 바꿀 수 있습니다.
- 검증: `test_config_view.py`에 계약/파라미터 기본값 파싱·비교·판정 테스트를 추가했고(183
  passed), ROS2 스모크에서 건드리지 않은 파라미터는 `default`, 덮어쓴 파라미터는 `explicit`로
  보고되는 것을 확인했습니다.

## 2026-10-27 — 로봇별 지도 토픽 차이를 흡수해 CLOiD 지도도 표시합니다

- CLOiD는 지도를 `/lio/grid_map`(grid_map_node, TRANSIENT_LOCAL)으로 발행하고 `/map`에는
  데이터가 흐르지 않아 대시보드에 지도가 나타나지 않았습니다.
- `map_topic` 파라미터를 쉼표 구분 목록으로 받아 여러 지도 토픽을 동시에 구독하고, 가장 최근에
  도착한 지도를 사용합니다. 기본값은 `/map,/lio/grid_map`이라 former0047과 CLOiD 모두 표시됩니다.
- `/api/map` 응답과 화면 "지도" 항목에 실제 사용 중인 토픽(`topic`)을 표시하고, 기동 로그에
  구독 토픽 목록을 남깁니다.
- 검증: `tests/test_localization.py`에 토픽 목록 파싱/토픽 표기 테스트 추가(167 passed),
  ROS2 스모크에서 `map_topic:=/map,/test_map` 설정 시 `/test_map` 지도가 선택되는 것을 확인.

## 2026-10-27 — 대시보드 로봇 위치 마커가 표시되지 않던 문제를 고칩니다

- 지도 좌표 변환이 해상도(m/cell)를 한 번 더 곱해 마커를 캔버스 밖(예: 6074 px)에 그렸습니다.
  지도 이미지는 `px/m` 스케일로 그리므로 로봇 마커와 초기 위치 클릭 좌표도 같은 기준을 쓰도록
  `web/assets/map_geometry.js`로 분리하고, `px/m` 기준으로 계산합니다.
- `tests/test_map_geometry.py`를 추가해 실측 지도(324×307, 0.05 m/cell)와 로봇 위치로 마커가
  캔버스 안에 들어오는지, 월드↔캔버스 왕복이 맞는지 `node`로 검증합니다.
- 증상: 지도는 표시되지만 로봇 위치 화살표가 보이지 않았고, 초기 위치 클릭 좌표도 지도 밖으로
  계산되어 거부되었습니다.

## 2026-10-27 — 대시보드에 지도·현재 위치·초기 위치 설정을 추가합니다

- `robo_claw_dashboard`가 `map_topic`(기본 `/map`) OccupancyGrid를 transient local로 구독하고,
  `map_frame`→`base_frame`(기본 `map`→`base_link`) TF로 현재 위치를 취합해 화면에 표시합니다.
- `/api/status`의 `localization`에 위치(`pose`)와 지도 메타(`map`)만 싣고, 셀 데이터는
  `/api/map`으로 분리해 `stamp_ns`가 바뀔 때만 다시 받습니다.
- `/api/initial_pose`로 AMCL 초기 위치를 설정합니다. `control` 권한이 필요하고, 지도 미수신,
  비유한 값, 지도 경계(여유 1 m) 밖 좌표는 발행 전에 거부합니다. 공분산은 에이전트
  `set_initial_pose` 스킬과 같은 0.05를 씁니다.
- 웹 화면에 지도 캔버스와 "초기 위치 설정" 모드(클릭 후 드래그로 방향 지정, 확인 대화상자)를
  추가했습니다.
- 화면을 Bootstrap 5.3.8 기반으로 재구성했습니다. CSS는 CDN이 아니라 패키지에 포함해
  (`web/assets/vendor/`) 외부 인터넷이 없는 로봇망에서도 그대로 표시됩니다. 헤더(로봇 ID·상태
  배지·연결 상태)와 2단 레이아웃, 배터리 진행 바, 센서/피어 칩, 접이식 토큰 카드로 정리했습니다.
- `/api/config`와 "실행 설정" 패널을 추가했습니다. 에이전트/대시보드 노드의 ROS2 파라미터
  (`/list_parameters`, `/get_parameters`)를 읽어 실제 적용값을 보여주고, `token`·`secret`·
  `password`·`api_key` 등은 `***`로 마스킹합니다. 조회는 5초 캐시라 상태 폴링에 영향을 주지 않습니다.
- 검증: `tests/test_localization.py`·`test_config_view.py` 신규, `test_service.py`/
  `test_http_router.py`/`test_http_handlers.py`/`test_paths.py` 보강(158 passed), `colcon test
  --packages-select robo_claw_dashboard` 168/168 통과. 로컬 ROS2 스모크 23개 항목 통과:
  위치(1.00, 2.00, 0.5 rad), `/api/map` 셀 수, `/initialpose` 발행(프레임·공분산), 지도 밖 좌표
  거부, 에이전트 파라미터 수집·시크릿 마스킹, vendored Bootstrap 서빙.

## 2026-10-27 — 설정 서버 프로필로 대시보드를 켤 수 있게 합니다

- 공통 계약(`rcf-config-contract`) v2.11.0의 `dashboard.enabled`(`RC_USE_DASHBOARD`)를 반영합니다.
- `rclaw launch`(프로필 경로)가 `dashboard.enabled`/`dashboard.host`/`dashboard.port`를
  `use_dashboard`/`dashboard_host`/`dashboard_port` launch 인자로 전달합니다. 이전에는 launch
  경로에 대시보드 매핑이 없어 `.env`에 `RC_DASHBOARD_HOST`/`RC_DASHBOARD_PORT`가 있어도
  값이 전달되지 않았습니다.
- 증상(former0047): 프로필에 `dashboard_host=0.0.0.0`, `dashboard_port=9190`이 있었지만
  대시보드 노드가 기동하지 않아 `http://192.168.50.165:9190/` 이 응답하지 않았습니다.
  계약에 노드 실행 스위치가 없어 프로필에서 켤 방법도 없었습니다.
- `docs/DASHBOARD.md` 에 설정 서버 프로필에서 대시보드를 켜는 절차를 추가했습니다.

## 2026-10-27 — 도구 호출 id를 문자열로 보장합니다

- Azure 브릿지가 응답의 `tool_calls[].id` 를 버리지 않고 보존합니다.
- 대화 이력 재전송 직전(`LLMPlanner.execute_skill_chain`)에서 누락된 tool_call id를
  `call_<index>` 로 보정하고, tool 결과 메시지에 `tool_call_id` 를 항상 넣습니다.
- 실측(cloid 2호기): `messages[5].tool_calls[0].id` 가 null로 전송되어
  `Invalid type ... expected a string, but got null` 400으로 계획 수립이 실패했습니다.
  Ollama 경로는 id를 검증하지 않아 같은 상태에서도 드러나지 않았습니다.

## 2026-10-27 — 대안 인자 스키마를 LLM 도구 스펙에서 제거합니다

- 스킬 `input_schema` 의 최상위 `oneOf`/`anyOf`/`allOf`/`enum`/`const`/`not` 을
  도구 스펙(`parameters`)에서 제거합니다. OpenAI 호환 서버가 최상위 조합 키를
  400(`invalid_function_parameters`)으로 거부하기 때문입니다.
- 대안 조건은 스킬 원본 스키마에 남아 런타임 입력 검증이 계속 강제합니다.
- 실측(cloid 2호기): `face_direction` 스키마의 `oneOf` 로 계획 수립 요청이
  `Invalid schema for function 'face_direction'` 로 실패하고 사용자에게
  `해석 오류` 로 전달되었습니다. 같은 형태의 `navigate`·`rag`·`arm`·`head` 등
  스킬도 동일하게 실패 대상이었습니다.

## 2026-10-27 — 4장소 순환 정리 협업 실험을 준비합니다

- `cycle4` 조건(안방 → 거실 → 부엌 → 신발장 한 주기 × 10, 요청 40회)을 추가합니다.
- 러너에 `cycle`/`cycles` 조건 해석과 장소별 표 집계를 추가해 주기를 끊지 않고 순서대로 전송합니다.
- 집계 스크립트에 `--split-dir` 을 추가해 장소별 JSONL 과 장소별 표를 만들 수 있게 합니다.
- 재실행 가이드에 장소명 해석 점검(읽기 전용 `get_location`), `신발` 별칭 등록과 원복, 파일럿 1주기,
  10주기 실행과 장소별 분리 집계 절차를 추가합니다.
- 실측 확인: former0047 기억 장소에서 `안방`·`거실`·`주방`·`신발장`은 좌표가 해석되고, `부엌`은
  주방 별칭으로만 동작하며, `신발`은 좌표가 없어 별칭 등록이 필요합니다.

## 2026-10-23 — 대화를 반영하여 RAG 검색어를 재작성합니다

- 검색 쿼리 재작성에 최근 대화와 현재 명령을 함께 전달하고 현재 명령의 중복을 방지합니다.
- Ollama의 검색어 생성 호출에만 `think=False`를 적용하며 일반 계획·도구 호출 설정을 유지합니다.
- 빈 응답·timeout·오류 시 원문 검색을 유지하고 Ollama 전용 옵션을 다른 provider에 전달하지 않습니다.

## 2026-10-23 — LangSmith의 중복 실행 단계를 줄입니다

- 이미 계측된 LLM·스킬 호출의 runtime wrapper를 생략하고, 나머지 작업에는 실제 이름을 표시합니다.
- 정책·사전조건·스키마 검사의 별도 span을 제거하며 차단·실패 결과와 실제 실행·재시도 기록을 유지합니다.
- 컨텍스트 출력과 planning 입력의 대화 중복을 메시지 개수로 요약합니다. 임베딩 동작은 유지합니다.

## 2026-10-23 — 네이티브 도구 호출에서 복합 요청의 대화를 유지합니다

- 네이티브 도구 호출이 활성화되고 지원되는 경우 별도 명령 분해기를 우회합니다.
- 복합 요청의 원문과 도구 결과를 한 대화에 유지하여 단계별 system 지시와 대화 초기화를 방지합니다.
- 네이티브 도구 호출을 사용하지 않는 경로에는 기존 분해 설정을 유지합니다.

## 2026-10-23 — gRPC로 assistant 중간 문장을 전달합니다

- 도구 호출 중 생성한 사용자용 문장을 ROS action 피드백으로 전달합니다.
- ChatStream은 요청한 스트림에 중간 문장을 전송하며, SendCommand는 중간 문장과 최종 답변을 함께 반환합니다.
- 모델의 thinking과 진행 상태는 중간 문장 전송에서 제외합니다.

## 2026-10-23 — Ollama 도구 호출 컨텍스트를 보존합니다

- 후속 요청에 assistant의 원본 thinking, content, tool_calls를 함께 전달합니다.
- 실패하거나 안전 정책으로 차단된 도구와 실패 이후 실행하지 않은 호출의 결과를 기록합니다.
- 도구 결과 연결에 현재 체인 인덱스를 사용하여 이전 라운드의 실행 이력과 섞이지 않도록 합니다.

## 2026-10-16 — Qdrant 클라이언트 버전을 1.19.1로 맞춥니다

- Qdrant 1.19.x 서버에 맞춰 개발 환경과 Docker 이미지의 클라이언트를 1.19.1로
  고정합니다. Python 의존성 범위는 `>=1.19.1,<1.20`으로 제한합니다.
- Docker 의존성 검사에 Qdrant lock 고정을 등록하여 이미지 버전 이탈을 차단합니다.

## 2026-10-16 — launch 로그 설정과 출력 형식을 보완합니다

- 일반·시뮬레이션 launch의 Discovery 요약 기본값도 600초로 맞춥니다.
- 채널 gRPC 서버와 별도 ROS gRPC 노드의 설정을 구분해 표시합니다.
- 선택적 테스트 시나리오의 404 응답을 INFO로 표시합니다.
- CLI에서 자식 프로세스의 콘솔 수신 시각을 날짜·시각으로 표시하고,
  ROS 원본 로그는 유지합니다.

## 2026-10-16 — 시작 로그와 상태 요약을 정리합니다

- CLI의 중복 메시지와 전체 명령의 기본 출력을 제거하고 최종 설정을 요약합니다.
  DEBUG 명령 로그도 허용된 진단 항목 외의 값을 마스킹합니다.
- 에이전트 준비 로그에 mock 모드, LLM·RAG 상태와 스킬 개수를 표시합니다.
  초기화 실패에 따른 제한 상태를 WARN으로 구분합니다.
- Discovery 변경은 즉시 알리고, 동일 상태의 기본 요약 간격은 600초로 조정합니다.

## 2026-10-15 — 액션 탐색의 반복 CLI timeout을 제거합니다

- discovery가 액션 목록을 `rclpy.action.get_action_names_and_types`로 직접
  조회하도록 변경합니다. 매 스캔마다 실행하던 CLI 프로세스와 고정 2초 timeout을
  제거하며, 탐색 주기와 capabilities JSON 형식은 유지합니다.

## 2026-10-15 — 네이티브 launch의 기본 RMW를 Cyclone DDS로 통일합니다

- `rclaw launch`에서 RMW 미지정 시 `rmw_cyclonedds_cpp`를 자동 적용합니다.
  비어 있지 않은 호스트·캐시 설정과 사용자 DDS 설정 파일은 유지하며, 선택한 RMW를
  시작 로그에 출력합니다.

## 2026-10-15 — 로봇 없이 기존 gRPC·LLM 흐름을 실행하는 옵션을 추가합니다

- `rclaw launch <robot> <env> --mock-robot`으로 기존 config 동기화와 인증·LLM·RAG
  설정을 유지하면서 로봇 의존 노드와 스킬 실행을 대체합니다. 로컬 네이티브
  실행에서만 지원합니다.
- 로봇 스킬은 정책·입력 검증 후 `mocked=true`, `executed=false`를 포함한 가짜
  성공을 반환합니다. 가짜 실행은 스킬 학습 이력에 기록하지 않습니다.
## 2026-10-27 — 대시보드 원격 접속 조건 명시와 잘못된 CIDR 설정 차단

- **배경**: 대시보드가 기본값(`dashboard_host=127.0.0.1`, `http_allowed_cidrs_json` 루프백 전용)으로 로컬에서만 열리는데, 원격 접속이 안 되는 이유가 로그에 남지 않아 원인 파악이 어려웠습니다. 또한 `http_allowed_cidrs_json`에 작은따옴표 목록처럼 JSON이 아닌 값을 넣으면 파싱에 실패해 빈 목록이 되고, 보안 정책이 빈 목록을 "전체 허용"으로 해석해 IP 제한이 조용히 해제됐습니다.
- **조치**:
  - `robo_claw_dashboard/domain/exposure.py`(신규): 바인드 주소·허용 CIDR·토큰 조합을 판정해 `loopback_bind`, `remote_bind_loopback_cidrs`, `remote_bind_open_cidrs`, `remote_bind_no_auth` 항목을 돌려줍니다. 노드가 기동 시 이를 오류/경고 로그로 남기고, 문제가 없으면 `access scope=remote|local only`를 정보 로그로 남깁니다.
  - `parse_allowed_cidrs`: CIDR JSON이 깨졌으면 전체 허용으로 열지 않고 기본 루프백 목록으로 되돌린 뒤 오류 로그를 남깁니다.
  - `docs/DASHBOARD.md`: 원격 접속 필요 조건 표, `.env`/`ros2 launch` 실행 예시, `ss`·`curl` 확인 절차, 증상별 트러블슈팅을 추가했습니다. `.env.example` 주석도 같은 내용으로 맞췄습니다.
- **검증**: `task unit-test` 1,446건 통과(`tests/test_exposure.py` 22건 추가), `uv run ruff check src/`·`ruff format --check` 통과, `task contract-check` 통과. 실행 검증은 `ros2 launch` 경로로 `dashboard_host=0.0.0.0` + LAN CIDR + 토큰을 주고 LAN IP(192.168.50.49) 접속 시 `/health` 200, `/api/status` 토큰 200·무토큰 401을, 같은 조건에서 CIDR JSON을 작은따옴표로 깨뜨렸을 때 403으로 차단됨을 확인했습니다.


## 2026-10-26 — 정리 태스크 실험 산출물 저장소 편입

- **배경**: 3조건 실측 데이터와 보고서를 개인 작업 폴더에만 두어, 저장소를 clone한 사람이 결과를 재확인하거나 재집계할 수 없었습니다.
- **조치**: `validation/cleanup-experiment/results/2026-10-26/`에 원시 JSONL 5개, 러너 리포트 4개, 종합 보고서(`EXPERIMENT_REPORT.md`), 재생성 스크립트(`build_report.py`), 피어 설정 백업을 추가했습니다. `docs/CLEANUP_EXPERIMENT_RUNBOOK.md`와 `validation/cleanup-experiment/README.md`에서 연결합니다.
- **검증**: 새 위치에서 `python3 build_report.py`를 실행해 기존 보고서와 동일하게 재생성됨을 확인했습니다(작성 시각 제외 diff 0). 문서 상대 링크 검사 통과.

## 2026-10-26 — 정리 태스크 협업 실험 재실행 가이드

- **배경**: 실험을 1회 완료했지만 절차가 세션 기록에만 남아 있어, 나중에 같은 두 로봇으로 다시 측정하려면 매번 시행착오가 필요했습니다.
- **조치**: `docs/CLEANUP_EXPERIMENT_RUNBOOK.md`(신규)를 추가했습니다. 대상 환경·사전 조건, 실행 위치 분담, 사전 점검 명령, 조건별 실행(정상 협업 / 기능 제약 / 실패 및 복구), 집계, 결과 해석 규칙, 트러블슈팅, 마무리 점검, 2026-10-26 실측값을 담았습니다. `README.md` 상세 가이드와 `docs/CLEANUP_RUN_METRICS.md`에서 연결합니다.
- **검증**: 저장소 전체 상대 링크 검사 통과(깨진 링크 0건). 문서만의 변경이므로 별도 테스트는 실행하지 않았습니다.

## 2026-10-26 — 정상 협업 10회·기능 제약 10회 실측

- **배경**: former0047 + Cloid 2호로 표 2의 두 조건을 실측했습니다. 컨트랙트 v2.10.0의 `RC_CLEANUP_RUN_LOG_PATH`를 AI Config Server 프로필(`former`/`kon47`)에 배포하고, 에이전트 재기동으로 컨테이너에 주입한 뒤 러너를 백그라운드로 실행했습니다.
- **결과**:
  - 정상 협업 10회: 전체 성공률 100%, 할당 정확도 100%(전 회차 `Cloid 2호`), 위임 성공률 100%, 평균 147.0s(navigate 4.5s / observe 27.1s / discovery 12.4ms / delegate 104.6s).
  - 기능 제약 10회(프로필 피어 목록 제거): 전체 성공률 0%, 기대 동작 준수 10/10, 전 회차 `unhandled`·차단 10건, 평균 27.0s.
- **조치**: `scripts/cleanup_run_report.py`에서 위임을 시도한 실행이 없을 때 위임 성공률을 `0%`가 아니라 `n/a`로 표기합니다. 프로필은 실험 후 원복했습니다(.env diff 0).
- **검증**: `task unit-test` 1,424건 통과. 실측 데이터는 저장소에 커밋하지 않고 `~/Documents/robo_claw_experiment/`에 보관했습니다.
- **실패 및 복구**: Cloid 2호를 `cloi down -f robo-claw dev`로 내린 뒤 3회 실행해 전 회차 `unhandled`·차단(피어 미연결 시 요청하지 않는 설계)으로 실패를 정확히 보고했고(`기대 동작 준수 3/3`), `cloi up robo-claw dev` 후 3회 중 2회 성공했습니다(66.7%). 첫 회차는 위임은 전달됐지만 Cloid 2호가 `CLOiD 포장 자세 실행이 실패했습니다: timeout after 60.0 s`로 실패를 반환했습니다. 재기동 직후 boxing 자세 스크립트의 콜드 스타트로 보이며, 2·3회차는 정상 수행(`delegated_demo`)됐습니다.
- **참고**: `cloi up`은 컨테이너 내부에서 `/ws/build`·`/ws/install`을 지우고 colcon 빌드를 다시 수행하므로 수 분이 걸립니다. 그 사이 Cloid 2호의 RoboMessenger가 내려가 former0047의 피어 연결도 끊깁니다.

## 2026-10-26 — 1차 실기 예비 실행 및 delegate 구간 단위 수정

- **배경**: former0047에서 `'안방 정리해줘'` 1회를 실행해 계측 경로를 확인했습니다. 전 구간이 정상 동작했고(`tidy_home` → `cleanup_handoff` → Cloid 2호 위임 → `cleanup_delegate` → `cleanup_run`), `delegated_demo`·`success=true`로 기록됐습니다. 다만 `phase_ms.delegate`가 `90.6`(초 단위)로 기록되어 다른 구간(밀리초)과 단위가 어긋났습니다.
- **조치**:
  - `skills/autonomous_skill/execution_nodes.py`: 위임 스킬 `duration_sec`를 밀리초로 환산해 구간 계측에 더합니다.
  - `scripts/cleanup_run_report.py`: 위임 구간 평균은 `cleanup_delegate.duration_ms`를 우선 사용합니다. 단위가 어긋난 과거 기록도 정확히 집계됩니다.
  - 테스트: 구간 단위(12.5초 → 12500ms), 위임 레코드 우선 집계 각 1건.
- **검증**: `task unit-test` 1,423건 통과. 실기 1회 기록으로 `scripts/cleanup_run_report.py --expect-peer "Cloid 2호"`가 표 2 행을 출력함을 확인했습니다.
- **실측값(1회)**: 전체 성공률 100%, 할당 정확도 100%(peer=Cloid 2호), 위임 성공률 100%, 총 178.1s(navigate 43.0s / observe 27.2s / discovery 12.4ms / delegate 90.6s / handle 107.9s).

## 2026-10-26 — 실험 러너 gRPC 채팅 인증 지원

- **배경**: former0047 에이전트에 `GRPC_PEER_TOKEN`이 설정되어 있어 `SendCommand`도 인증을 요구합니다. `validation/talk/robo_talk.py`는 토큰을 보내지 않아 실험 러너의 명령 전송이 거부됩니다.
- **조치**:
  - `validation/talk/robo_talk.py`: `RoboTalk(token=...)` 과 `--token`(기본값 `ROBO_CLAW_PEER_TOKEN`)을 추가하고, 토큰이 있으면 `ChatMessage.metadata["auth_token"]`으로 전달합니다.
  - `validation/cleanup-experiment/run_cleanup_experiment.py`: `--grpc-token`(기본값 동일 환경변수)을 추가해 `RoboTalk`에 전달합니다.
- **검증**: 러너 테스트 20건 통과(신규 1건: 토큰 전달 경로), `ruff check`·`ruff format --check` 통과. 실기 예비 실행은 이어서 확인합니다.

## 2026-10-26 — 런타임 설정 컨트랙트 v2.10.0 반영

- **배경**: 정리 태스크 실험 계측 경로(`RC_CLEANUP_RUN_LOG_PATH`)를 실기 로봇에 주입하려면 공통 컨트랙트를 거쳐야 합니다. 로봇은 AI Config Server가 생성한 `.env`로 환경변수를 받으므로, 로컬 `.env`에만 넣으면 배포 경로에서 반영되지 않습니다.
- **조치**:
  - `rcf-config-contract`에 `agent.cleanup_run_log_path`(`RC_CLEANUP_RUN_LOG_PATH`, type `path`, scope `host`, 환경변수 전용)를 등록하고 계약을 `2.10.0`으로 상향했습니다.
  - `./rclaw contract update --from <release-bundle>` 로 `contracts/`·lock(`2.10.0`)과 생성 아티팩트(`robo_claw_cli/contract/runtime_config_generated.go`, `src/robo_claw_bringup/launch/_generated_runtime_config.py`, `config-schema/generated/*`)를 갱신했습니다. launch 매핑이 없는 환경변수라 `scripts/generated_runtime_env.sh`는 변경되지 않습니다.
- **검증**: `task contract-check` 통과(lock 체크섬·`.env.example` 문서화·생성 아티팩트 drift 없음), `task unit-test` 1,421건 통과. 실기 로봇에서 AI Config Server 프로필에 값이 배포되는지는 **미검증**입니다(설정 서버 반영 후 확인 필요).

## 2026-10-26 — 정리 태스크 3조건 실험 러너·위임 결과 계측

- **배경**: run log 계측만으로는 반복 실행·판정·집계를 사람이 손으로 해야 했고, 위임 성공률을 실행 결과의 장소 status 로 추정해야 했습니다. 수신 로봇이 정리를 거부하는 문장을 돌려주면서 성공 플래그를 주면 `delegated_demo` 로 보여 위임 성공률이 실제보다 높게 나오는 문제가 있었습니다.
- **조치**:
  - `skills/cleanup_run_metrics.py`: `cleanup_delegate` 이벤트를 추가했습니다. 위임 요청 1건의 성공 여부·응답 메시지·소요 시간을 남깁니다.
  - `skills/autonomous_skill/execution_nodes.py`: `ExecuteDecidedAction` 이 위임 결과를 `cleanup_delegate` 로 기록합니다(계측 실패는 실행 결과에 영향을 주지 않음).
  - `scripts/cleanup_run_report.py`: 위임 성공률을 `cleanup_delegate` 의 `success` 비율로 계산하고, 레코드가 없는 로그에서는 기존 status 기반 계산으로 대체합니다(`delegation_source` 로 구분).
  - `validation/cleanup-experiment/`(신규): 조건 정의 3종(정상 협업·기능 제약·실패 및 복구)과 `run_cleanup_experiment.py` 러너를 추가했습니다. 회차마다 gRPC 응답과 `cleanup_handoff`·`cleanup_delegate`·`cleanup_run` 레코드를 `run_id` 로 묶어 판정하고 표 2 형식 리포트를 만듭니다. 재계획 성공률은 `--agent-log` 를 준 경우에만 계산합니다. `--dry-run` 은 사전 준비 항목만 출력하고 명령을 보내지 않습니다.
  - `docs/CLEANUP_RUN_METRICS.md`: `cleanup_delegate` 이벤트와 3조건 실험 절차를 반영했습니다.
- **검증**: `task unit-test` 1,419건 통과(신규 21건: 계측 2, 집계 2, 실험 러너 17), `uv run ruff check`·`ruff format --check` 통과. 가짜 sender 로 run log 를 생성하는 통합 테스트에서 러너가 표 2 행(`| 정상 협업 | 1 | 100.0% | 100.0% | 100.0% | 65.0s | n/a |`)을 만들고, 기대 불일치 시 종료 코드 1 을 반환하는 것을 확인했습니다. 실기 로봇에서 3조건을 실행한 측정값은 **미확보**입니다.

## 2026-10-26 — 정리 태스크 실험 계측(run log) 및 표 2 집계

- **배경**: 실험 결과 표(전체 성공률·할당 정확도·위임 성공률·평균 시간)를 채출 데이터가 없었습니다. `tidy_home` 은 `terminal_behavior="background"` 라 호출 결과가 `status="started"` 뿐이고, 위임 결정·실행 결과는 사람이 읽는 메시지와 흘어진 로그 줄로만 남았습니다. 스킬별 `OperationTracker` 통계는 메모리 누적값이라 실행 1회를 구분할 수 없었습니다.
- **조치**:
  - `skills/cleanup_run_metrics.py`(신규): `RC_CLEANUP_RUN_LOG_PATH` 가 지정된 더위 JSONL 한 줄씩 `cleanup_handoff`·`cleanup_run` 레코드를 쓰는 계측 모듈입니다. 미설정이면 아무 파일도 쓰지 않고, 쓰기 실패는 경고 1회만 남기고 정리 동작을 막지 않습니다.
  - `skills/autonomous_skill/execution_nodes.py`: `ResolveCleanupHandoff` 의 위임 결정·차단 분기에서 선택된 동료, 전송 경로, 후보 스냅샷(`_discover_peer_agents`, 추가 RPC 없음), 차단 사유, 동료 탐색 소요를 기록합니다. `ExecuteDecidedAction` 은 위임 스킬의 `duration_sec` 를 구간 계측에 누적합니다.
  - `skills/tidy_home_skill.py`: 실행 1회마다 `run_id` 를 만들고(`execute()` 결과에도 포함) 장소별 navigate·observe·handle 구간 시간과 결과를 `finally` 에서 기록합니다. 예외로 중단되면 `error` 와 `success=false` 가 남습니다.
  - `scripts/cleanup_run_report.py`(신규): run log 를 반복 횟수·전체 성공률·할당 정확도·위임 성공률·구간별 평균 시간으로 집계해 `--markdown` 표 한 행을 출력합니다.
  - `docs/CLEANUP_RUN_METRICS.md`(신규), `README.md` 상세 가이드 행, `.env.example` 항목을 추가했습니다.
- **검증**: `task unit-test` 1,398건 통과(신규 19건: 계측 15, 집계 4), `task lint`(`ruff check`, 스킬 카탈로그, 프롬프트 톤, `check_docker_deps`, `go vet`)·`task contract-check` 통과, 변경 파일 `ruff format --check` 통과. 실제 계측 경로로 3회분 레코드를 생성해 `scripts/cleanup_run_report.py --expect-peer cloid2 --markdown` 이 표 행과 구간별 평균을 출력하는 것을 확인했습니다. 실기 로봇에서 2호 위임과 함께 기록되는지는 **미검증**입니다.

## 2026-10-26 — set_initial_pose 실기 실패 수정 (`Publisher.wait_for_subscribers` 제거)

- **배경**: former0047 실기에서 "안방을 초기 위치로 잡아줘" 요청이 5회 재플래닝 끝에 실패했습니다. `set_initial_pose` 가 `/initialpose` 퍼블리셔 대기 루프에서 `pub.wait_for_subscribers(...)` 를 호출했지만 `rclpy.publisher.Publisher` 에는 그런 메서드가 없어 `AttributeError` 가 발생했습니다. 단위 테스트의 퍼블리셔 대역이 존재하지 않는 메서드를 흉내 내고 있어 테스트는 통과했습니다.
- **조치**:
  - `skills/navigation_skill/set_initial_pose.py`: 대기 로직을 `_wait_for_subscribers()` 헬퍼로 분리하고 공개 API 인 `get_subscription_count()` 폴링으로 바꿨습니다. 구독자 수를 확인할 수 없는 구현이면 발행을 막지 않고 그대로 진행하며(기존 best-effort 동작 유지), 대기 시간(기본 2초)이 지나면 경고를 남기고 발행합니다.
  - `tests/test_navigation_lifecycle_and_safety.py`: 퍼블리셔 대역을 실제 rclpy API(`publish`, `get_subscription_count`)만 노출하는 `_FakeInitialPosePublisher` 로 교체했습니다. 회귀 테스트 2건(공개 API 만으로 대기, 구독자 없을 때도 발행)을 추가했습니다.
- **검증**: `task unit-test` 1379건 통과(신규 2건), 변경 모듈 `uv run ruff check` 통과, `git diff --check` OK. 실기 재기동 후 "안방을 초기 위치로" 발행 확인은 **미검증**입니다.

## 2026-10-26 — boxing 자세를 만든 직후 자동 표현 모션 재생 차단

- **배경**: cloid02 실기에서 `set_cloid_packing_pose` 로 박싱 자세를 만든 직후, 태스크 완료 후 자동 재생되는 상황별 표현 모션이 팔을 움직여 그 자세를 바로 풀어 버렸습니다. 표현 모션은 이동 없는 태스크를 `talking` 으로 판정해 매번 실행되므로, 자세 요청 자체가 무효화되는 문제였습니다.
- **조치**:
  - `skills/cloid_expression_policy.py`: `classify_situation` 에 `used_pose_skill` 인자를 추가해, **그 태스크가 boxing 자세를 성공적으로 만들었으면** 표현 상황을 `None` 으로 반환합니다. 자세를 만든 태스크가 아니면 기존대로 재생합니다(대화 중 모션은 그대로 허용).
  - `agent_node/execution.py`: `resolve_cloid_expression_situation` 이 완료된 스킬 결과에서 `CLOID_NAV_SAFETY_SKILLS`(`set_cloid_packing_pose`, `cloid_navigation_pose`)의 성공 여부를 확인해 `used_pose_skill` 로 전달합니다. 실패한 자세 요청은 예외에 해당하지 않아 실패 표현이 정상 동작합니다.
  - `skills/cloid_packing_pose_skill.py`: 성공 메시지에 "팔을 움직이는 모션이 실행되면 자세가 풀립니다" 안내를 추가했습니다.
  - `agent_node/prompts.py`, `config/SKILLS.cloid.1.md`, `config/SKILLS.cloid.2.md`, `docs/CLOiD_GUIDE.md`, `docs/SKILLS.md`: 자세 직후 1회만 재생을 건너뛰고 이후 태스크는 정상 동작한다는 규칙을 명시했습니다.
- **검증**: `task unit-test` 1379건 통과(신규 5건: 상황 판정 4, 정책 1), `uv run ruff check src/`·변경 파일 `ruff format --check` 통과, `scripts/validate_skill_catalog.py --strict-docs` 105/105, `scripts/system1_skill_catalog.py --check` 최신, `scripts/check_prompt_tone.py` 10/10. cloid02 실행 인자에서 `cloid_expression_enabled:=true`·`cloid_navigation_pose_enabled:=true` 임을 확인했습니다. 실기에서 재빌드·재기동 후 박싱 자세가 유지되는지는 **미검증**입니다.

## 2026-10-26 — former0047 nav2 부팅 자동 시작 (systemd unit)

- **배경**: former0047 은 로봇 베이스(`former_bringup.service`)와 카메라(`realsense_bringup.service`)를 systemd 로 자동 기동하지만, nav2 는 사람이 `run_nav_stable.sh` 를 실행해야 올라왔습니다. 재부팅 후 네비게이션이 빠진 상태로 남고, launch 프로세스가 죽어도 재기동해 주는 감시가 없었습니다.
- **조치**:
  - `former/former0047/former_nav_bringup.service.in`(신규): `run_nav_stable.sh` 를 `RC_FOREGROUND=1` 로 실행하는 unit 템플릿입니다. `docker.service`·`cyclonedds_tunes`·`former_bringup`·`realsense_bringup` 이후에 기동하고, `ExecStartPre=-docker rm -f former0047_nav` 로 동명 컨테이너를 정리해 중복 기동을 막습니다. launch 종료 시 `Restart=on-failure`(15초), `ExecStop` 은 lifecycle 종료를 감안해 `docker stop --time 30` 입니다.
  - `former/former0047/install_nav_autostart.sh`(신규): unit 경로/맵/홈을 치환해 `/etc/systemd/system` 에 등록하고 `enable`·즉시 기동합니다. `status`·`stop`·`disable` 하위 명령을 함께 둡니다.
  - `former/former0047/run_nav_stable.sh`: `RC_FOREGROUND=1` 이면 `--daemon` 없이 실행해 `docker run` 이 전경에 붙게 했습니다(systemd 가 프로세스 생존으로 상태를 판단).
  - `former/former0047/run_former_env.sh`: stdin/stdout 이 TTY 가 아니면 `docker run -t` 를 빼고 `-i` 만 씁니다. systemd 처럼 TTY 가 없는 환경에서 `-t` 는 `the input device is not a TTY` 로 즉시 실패합니다.
  - `former/FORMER_GUIDE.md`·`former/former0047/README.md`: 설치/해제 절차와 주의 사항(설치 시 기존 nav 컨테이너 재기동, 자동 시작 중에는 부팅 직후부터 주행 명령 수신 가능)을 추가했습니다.
- **검증**: `bash -n` 3개 스크립트 통과, unit 템플릿은 `systemd-analyze verify` 에서 `docker.service not found`(로컬 미설치) 외 오류 없음. 로봇에서 fake `docker` 로 전경 경로를 실행해 생성 명령이 `docker run -i --rm --name former0047_nav ... use_composition:=False` 임을 확인했습니다(현재 운용 중인 컨테이너 inspect 결과와 동일, `-t` 없음). 실기 former0047 에 unit 을 설치한 뒤 `former0047_nav` 1개만 기동되고 `lifecycle_manager_navigation: Managed nodes are active`, `/amcl` 1개, `/base_controller/cmd_vel_unstamped` 의 nav 쪽 publisher 가 `velocity_smoother` 1개임을 확인했습니다. **재부팅 후 자동 기동은 미검증**입니다.

## 2026-10-26 — 초기 위치를 장소명·마지막 위치로 지정 (AMCL 초기 위치 복구)

- **배경**: `set_initial_pose`가 `x`, `y`, `yaw` 숫자만 받아, "안방 위치를 초기 위치로 지정해줘"처럼 장소명으로 요청하면 좌표를 스스로 조회해야 하는 2단계 계획에 의존했습니다(등록된 이름이 없거나 방향이 필요하면 실패). 또한 네비게이션 재기동으로 AMCL 초기 위치를 잃은 뒤 복구할 수단이 RViz `2D Pose Estimate` 또는 `initpose.md` 편집뿐이었습니다.
- **조치**:
  - `skills/navigation_skill/set_initial_pose.py`: `target_name`(기억된 장소명) 또는 좌표 중 하나를 받도록 스키마를 넓히고(`anyOf`), 장소 해석은 `navigate_to`와 같은 `_resolve_target_coordinates` 경로를 재사용했습니다. `yaw`는 선택(생략 시 0rad)이며, 좌표를 함께 주면 좌표를 우선합니다. 등록되지 않은 이름은 좌표를 추측하지 않고 실패로 보고합니다.
  - `memory_manager/last_pose.py`(신규): 마지막 pose를 `type="last_pose"` RAG 레코드 **1건**으로 upsert합니다(기존 항목 삭제 후 저장, 장소 지식 키는 쓰지 않음). `semantic._FWD_SKIP_TYPES`·`rag._NON_LOCATION_TYPES`에 `last_pose`를 추가해 "마지막"이 장소명으로 추출되지 않게 했습니다.
  - `agent_node/last_pose_tracker.py`(신규) + `setup_last_pose_tracking`: 5초 주기로 TF `map → base_link`를 읽어 최신 pose를 메모리에 유지하고, 이동 0.3m·회전 0.5rad 또는 15초 간격일 때만 RAG에 저장합니다(임베딩/벡터스토어 쓰기는 백그라운드 스레드). `/odom` 폴백 좌표는 프레임이 달라 기록하지 않습니다. RAG가 꺼져 있어도 프로세스 수명 동안의 최신 pose는 유지합니다.
  - `set_initial_pose`는 `target_name="마지막 위치"`(마지막 위치/직전 위치/마지막 장소 등)를 받으면 트래커 최신값 → RAG 기록 순으로 복원하고, 스냅숏 지연을 감안해 공분산을 0.25로 넓게 넣습니다(좌표 직접 지정은 0.05 유지).
  - `planner/routing.py`: "초기 위치" 의도를 장소/저장/위치질의 판정보다 먼저 확인하고, "마지막 위치" 요청은 장소 등록 없이 `set_initial_pose(target_name=마지막 위치)`로 고정합니다. 물리 이동·조작이 섞인 계획은 덮어쓰지 않습니다.
  - `system1_router.py`: `set_initial_pose`를 `navigate_to`와 같은 장소 인자 스킬로 취급해 `SYSTEM1_SCOPE=navigation`에서만 후보로 넣고, 장소 후보가 있을 때만 직접 실행합니다. `skills/base.py` 스키마 검증기에 `anyOf`를 추가했습니다.
  - 프롬프트(`prompts.py`)·`docs/SKILLS.md`·`former/FORMER_GUIDE.md`·`validation/system1/skill_catalog.json`(생성물)을 갱신했습니다.
- **검증**: `task unit-test` 1372건 통과, `uv run ruff check src/`·`task deps-check`·`system1_skill_catalog.py --check`·`validate_skill_catalog.py --strict-docs`·문서 상대 링크 검사 통과. `colcon build --symlink-install --packages-select robo_claw_agent` 성공. 실기 former0047에서 재기동 후 "마지막 위치를 초기 위치로" 복원과 AMCL 수렴은 미검증입니다.

## 2026-10-26 — Former 정리 요청을 tidy_home 경로로 분리

- **배경**: Former0047 실기에서 "안방 정리해줘" 요청이 `tidy_home` 호출 대신 "Former는 정리할 수 없다"는 일반 답변으로 끝났습니다. 가이드가 조작 거부 규칙을 먼저 제시하고 정리 요청을 그 뒤 bullet 에 깊게 두어, 정리 요청이 조작 요청으로 해석됐습니다. 배포된 Former 가이드도 저장소보다 오래된 판이었습니다.
- **조치**:
  - `src/robo_claw_bringup/config/SKILLS.former.md`: "정리 요청은 조작 요청과 구분" 항목을 별도 bullet 로 올려, 거부 문구 대신 `tidy_home`을 먼저 호출하도록 명시했습니다. `cleanup_demo`는 CLOi 동료만 실행하고 Former는 시연 모션을 실행하지 않는다는 점, 시연은 물체를 옮기지 않는다는 점을 추가했습니다.
  - AI Config Server `Former_0047_konjiam`(id=14, `kon47`)의 `skills_content`를 1,508자에서 2,236자로 갱신했습니다(백업 `/tmp/config-14-former0047-before-apply.json`).
- **검증**: `scripts/validate_skill_catalog.py` 105/105, `scripts/check_prompt_tone.py` 10/10, `PUT` 200 후 재조회 일치, 변경 필드는 `skills_content` 하나뿐입니다. 디바이스 파일 엔드포인트(`/files/SKILLS.md?robot_name=former&environment=kon47`) 200 응답. 실기에서 정리 요청이 `tidy_home`으로 라우팅되는지와 2호 시연 요청 성공 여부는 미검증입니다.

## 2026-10-26 — CLOiD 2호 정리 시연(cleanup_demo) 허용

- **배경**: 2호 상체 수리 이후에도 `cleanup_demo` 스킬은 launch 의 1호 개체 목록(`cloid01`/`cloi01`)에서만 등록됐습니다. 2호는 `execute_cloid_motion` 보유에도 시연 권한이 없어 동료에 위임했고, 2호 문서도 1호 전용 시연으로 안내했습니다.
- **조치**:
  - `robo_claw_bringup/launch/robo_claw.launch.py`: 정리 시연 등록 게이트를 "1호만"에서 "cloid 프로필 + 검토된 allowlist"로 넓혔습니다. 기본 allowlist `[22,60]`은 1호에만 유지하고, 다른 개체는 `cloid_cleanup_demo_motion_ids_json`을 명시해야 등록됩니다. 빈 allowlist 경고는 cloid 프로필에서만 출력합니다.
  - `test_cloid_robot_config.py`: 2호 allowlist 등록, 2호 allowlist 미지정 시 미등록, 비 cloid 프로필 미등록 케이스를 고정했습니다(기존 "2호는 절대 미등록" 검증 대체).
  - `SKILLS.cloid.2.md`, `SKILLS.cloid.1.md`: 2호가 로컬 시연을 수행하고 allowlist가 없을 때만 위임하는 흐름으로 수정했습니다.
  - `docs/CLOiD_GUIDE.md`, `docs/SKILLS.md`, `docs/PEER_COLLABORATION.md`, `.env.example`: 시연 대상을 CLOi 개체 전체로 정리하고 기본 allowlist 적용 범위를 명시했습니다.
  - 2호 테스트 docstring·주석을 개체 번호 대신 "시연 스킬 보유 여부" 기준으로 바꿨습니다.
- **검증**: `robo_claw_bringup` 테스트 27건과 `test_autonomous_cleanup_demo_routing.py` 포함 70건 통과, `scripts/check_prompt_tone.py` 10/10, Ruff 통과. 실기 2호에서 시연 모션 실행은 미검증입니다(이미지 재빌드·컨테이너 재기동 필요).

## 2026-10-26 — CLOiD 2호 상체 구동 수리 반영 (소울·스킬 가이드)

- **배경**: CLOiD 2호의 팔·waist·neck 구동 수리가 완료되어 상체 구동 장애가 해소되었습니다. `ROBOT.cloid.2.md`·`SKILLS.cloid.2.md`가 여전히 "상체 구동 오류로 상체 동작 불가"를 전제로 서술되어 있어, 2호 에이전트가 등록 모션 요청을 이유 없이 거절하고 배포 문서도 수리 전 상태를 안내했습니다.
- **조치**:
  - `src/robo_claw_bringup/config/ROBOT.cloid.2.md`: 수리 완료 상태를 반영해 자기 소개·전문 분야·커뮤니케이션 스타일을 다시 썼습니다. 관찰·순찰 중심 개성은 유지하고, 등록 모션 기반 표현을 할 수 있는 개체로 서술했습니다.
  - `src/robo_claw_bringup/config/SKILLS.cloid.2.md`: 1호 가이드와 같은 구조로 재작성했습니다. `execute_cloid_motion`·packing pose·표현 모션·주행 전 boxing prelude를 사용할 수 있고, 일반 조작 백엔드 미구현(`manipulation_enabled=false`)과 CLOiD 공통 제약(LaserScan 없음, AMCL 없음, compressed 카메라)만 유지했습니다. 정리 시연(`cleanup_demo`)은 1호 배포 전용이므로 2호는 관찰·위임으로 안내합니다.
  - `src/robo_claw_bringup/config/SKILLS.cloid.1.md`: 2호 관련 서술을 "상체 오류"에서 "시연 스킬은 1호 배포 전용"으로 고쳤습니다.
  - `src/robo_claw_bringup/tests/test_cloid_robot_config.py`: 두 문서 검증 테스트를 개체 역할 기준으로 바꿨습니다. 2호 문서에 "구동 오류" 서술이 남지 않고 `cleanup_demo`가 1호 전용임을 고정합니다.
  - `docs/CLOiD_GUIDE.md`, `docs/ROBOT_CONFIG.md`, `.env.example`: 프로필 표·개체 선택 안내·정리 시연·표현 모션·주행 전 자세 안내를 수리 후 상태로 갱신했습니다.
  - `robo_claw.launch.py`: `cloid_navigation_pose_enabled` 인자 설명에서 개체 상태 대신 "상체 모션을 쓰지 않는 배포" 기준으로 표현했습니다.
- **검증**: `src/robo_claw_bringup/tests/test_cloid_robot_config.py` 26건, `test_runtime_config_contract.py` 5건 통과. `python3 scripts/check_prompt_tone.py` 합계 10/10(한도 10) 유지. 실기 2호에서 등록 모션 실행 확인은 미검증입니다.

## 2026-10-26 — Former Nav2 좁은 문 통과 개선 (costmap 기하 정합 + 지도 정리)

- **배경**: former0045/0047 실기에서 여유가 있는 문(0.7~0.9 m)을 통과하지 못하는 증상이 있었습니다. 0047 로그 52분 기준 골 42건 중 도달 12건, 계획 실패 19건으로 실패의 주류는 제어가 아니라 계획이었습니다. 원인은 costmap 이 실측 기하보다 넓게 지정된 것입니다(실측 `base_link` collision mesh 0.404 m, global `robot_radius` 0.26, `inflation_radius` 0.35 + `cost_scaling_factor` 3.0 → 경계 cost 167 절벽).
- **조치**:
  - `former/params/nav2_params.yaml`, `nav2_params_narrow.yaml`: global 도 local 과 같은 footprint(±0.205)를 쓰도록 `robot_radius` 제거, `inflation_radius` 0.30 / `cost_scaling_factor` 10.0, global `resolution` 0.025→0.05, `BaseObstacle.scale` 0.02→0.10, `angular_dist_threshold` 0.485→0.60. narrow 파일의 중복 `pf_z` 키도 제거했습니다.
  - `former/scripts/check_nav_params.py` 추가: `recovery_alpha` 0.0, footprint/inscribed 범위, global·local 일치, inflation 절벽, 해상도, `scan_restamped` 토픽을 계약으로 검사합니다(이전 파라미터는 FAIL, 현재 PASS).
  - `former/scripts/nav_map_tools.py` 추가: 지도 잡음 통계·병목 폭·clearance 임계값별 계획 가능 면적을 계산하고(`analyze`), 고립 점 제거 + 벽 1셀 구멍 폐쇄(`clean`)를 수행합니다.
  - `former/maps/map_konjiam_L_107-1_clean.pgm/.yaml` 생성: occupied 2,968→2,697, 고립 점 216→25, clearance>0.205 계획 가능 면적 79,317→82,598, 최대 연결 영역 77,445→82,592(컴포넌트 8→3). 경로별 최소 통과 폭은 `(6.59,-2.28)` 0.70→0.80 m, `(9.55,0.45)` 0.70→0.73 m, `(-1.90,3.50)` 0.20→0.60 m, `(-4.90,3.00)` 0.36→0.45 m 로 넓어졌습니다. 원본 지도는 유지합니다.
- **검증**: `python3 former/scripts/check_nav_params.py` PASS(2/2), 정리 지도 재분석 결과 위 수치 재현. 실기 주행 검증(0.70~0.73 m 문 왕복, `failed to create plan`/`spin failed` 0건)은 대기 상태이며, 절차와 주의사항은 `former/FORMER_GUIDE.md` 9.6~9.7절에 정리했습니다.

## 2026-10-24 — 복합 명령 하위 단계 Eligibility Gate

- **배경**: 복합 명령은 TaskDecomposer가 단계로 나눈 뒤 모든 단계를 LLM(`run_llm_planning_loop`)으로 처리했다. 사전 라우터는 분해 전
  원래 명령에만 한 번 적용되고 복합 명령 가드에 걸려 곧바로 LLM으로 갔으므로, "카메라로 촬영해" 같은 단순 단계도 LLM 지연을 거쳤다.
  반면 "촬영한 이미지를 전송해"처럼 앞 단계 결과에 의존하는 단계를 라우터로 보내면 문맥 없이 잘못 실행될 수 있다.
- **조치**:
  - `agent_node/eligibility_gate.py`: 하위 단계가 혼자 완결되는지 판정한다. 탈락 사유는 `depends_on_previous`(촬영한·찾은·방금·그거 등),
    `conditional`(~이하면·보이면·만약·경우·할 때 등, "화면/정면"의 '면'은 제외), `compound`(`looks_compound`), `empty`.
  - `TaskDecomposer._try_step_fast_path`: 단계마다 관문 → 사전 라우터(`SYSTEM1_ROUTER`의 rule/laya) → 처리 순서로 동작하고
    `System1 step gate: {...}` 판정 로그를 남긴다. 직접 실행 실패·라우터 오류 시 같은 단계를 LLM으로 처리한다. 백그라운드 직접 실행은
    단계 경로에서 쓰지 않는다(시작 즉시 성공 보고로 다음 단계가 먼저 시작되는 문제).
  - `ExecutionMixin._execute_direct_route`: 최상위 명령의 직접 실행 코드를 메서드로 분리해 하위 단계와 공유한다(주행 안전 규칙, 상태 갱신,
    결과 이미지 전송). 최상위 경로 동작은 바뀌지 않는다.
  - `SYSTEM1_STEP_ROUTING`: `off` / `shadow`(기본, 판정만 기록) / `on`. 기본값에서는 실행 동작이 바뀌지 않는다.
  - 문서 `docs/SYSTEM1_ELIGIBILITY_GATE.md`를 추가하고 `SYSTEM1_FAST_ROUTER.md`, `.env.example`, README 표를 갱신했다.
- **검증**: `tests/test_eligibility_gate.py` 28건(실기 분해 단계를 포함한 판정 규칙, on/shadow/off, 백그라운드 제외, 실패 시 LLM 대체,
  라우터 오류, Simple_Reply) 통과. `test_execution_routing.py` 5건은 ROS 스텁 환경에서 리팩터링 전후 모두 통과했다. `robo_claw_agent`
  전체(로컬)는 778 passed이며 실패·수집 오류 목록은 변경 전과 같은 ROS 의존 항목이다.
- **남은 과제**: 실기 `shadow` 기록으로 실제 분해 문장의 판정을 확인한 뒤 `on`으로 전환한다. AI Config Server 웹 설정에 `SYSTEM1_STEP_ROUTING`
  필드를 추가해야 웹에서 관리할 수 있다.

## 2026-10-22 — 구동 시 적용 설정 상세 요약 및 요약 로그 추가

- **배경**: `rclaw launch` 는 설정 서버에서 받은 값을 docker 실행 명령(`--env-file`)
  형태로만 보여 주어, 실제로 어떤 LLM 옵션·RAG·채널·센서 설정으로 구동했는지 확인하기
  어려웠습니다. 특히 `--env-file` 방식은 `.env` 값이 출력되지 않아 구동 후 재현이
  불가능했습니다. 실행 명령 로그에는 `telegram_token` 같은 secret 인자가 그대로 찍히는
  문제도 있었습니다.
- **조치**
  - `robo_claw_cli/launcher/config_summary.go` 추가 — 캐시된 `config.json`/`.env` 로
    실제 구동에 적용되는 값을 7개 섹션(실행 프로파일, LLM, 임베딩·RAG, 채널·HTTP·gRPC,
    센서·비전, 에이전트·태스크, 설정 파일)으로 정리합니다. 각 항목에 값의 출처
    (`config.json` / `.env` / `runtime`)를 함께 표시하고, `ollama_options_json` 은 키별
    항목으로 펼칩니다. launch 경로가 사용하지 않는 `.env` 값(예: `RC_LLM_MODEL`)은
    무시된다는 안내를 덧붙입니다.
  - `rclaw launch` 는 기동 직전에 요약을 출력하고
    `<cache>/logs/applied_config_<YYYYmmdd_HHMMSS>.log`(0600, 최근 30개 보관)로
    저장합니다. `--no-config-summary` 로 생략할 수 있습니다.
  - `rclaw config-summary <robot> <env>` 서브커맨드 추가 — 원격 동기화 없이 캐시 기준
    요약을 다시 확인합니다(`--write-log` 로 파일 저장).
  - `launcher/types.go` — `LaunchContext` 에 설정 프로비넌스(`ConfigSource`,
    `ConfigRevision`, `ConfigCachedAt`)를 추가하고, 동기화 없이 캐시만으로 컨텍스트를
    만드는 `NewLaunchContextFromCache`/`DefaultCacheDir` 를 분리했습니다.
  - secret 마스킹 — `MaskSecretValue`/`MaskCommandSecrets` 를 추가해 요약과 실행 명령
    로그(`launch`, `--dry-run`)에서 token/API key 를 `********` 로 가립니다.
    `target_peers_json`/`mcp_servers_json` 은 구조를 유지하고 내부 secret 키만
    마스킹합니다.
- **문서**: `docs/CONFIGURATION_GUIDE.md`(적용 설정 요약·로그, 구동 당시 설정 확인 절차,
  체크리스트), `robo_claw_cli/README.md`(`config-summary`, `--no-config-summary`).
- **검증**: `cd robo_claw_cli && go test ./...`, `go vet ./...` 통과. 신규 테스트
  `launcher/config_summary_test.go` 9건(masking, ollama 옵션 펼치기, `.env` 출처 표시,
  무시되는 `.env` 안내, 프로파일 메타데이터, 설정 파일 목록, 로그 파일 생성/보관 개수,
  실행 명령 secret 마스킹). 가짜 캐시로 `rclaw config-summary`/`launch --dry-run` 출력 확인.

## 2026-10-15 — CLOiD 주행 전 boxing 자세 자동 prelude 및 설정 계약 추가

- **배경**: CLOiD 는 모션이나 조작을 마친 뒤 상체 자세가 바뀌어 팔이 몸 밖으로 나올 수
  있고, 그 상태로 베이스가 움직이면 벽·문틀·가구에 팔이 걸릴 수 있습니다. Stretch3 는
  `stow_for_navigation` 을 베이스 이동 직전에 자동 삽입해 이 위험을 막고 있지만,
  CLOiD 에는 같은 절차가 없어 주행 전 자세가 보장되지 않았습니다.
- **조치**
  - `skills/cloid_navigation_pose_skill.py` 추가 — internal 스킬
    `cloid_navigation_pose`. `is_internal=true` 로 LLM/사용자에게 노출하지 않고,
    공개 스킬의 `confirm=true` 게이트 대신 주행 안전 게이트가 내부에서만 호출합니다.
  - `skills/cloid_packing_pose_skill.py` — tofu 실행 본문을 `request_packing_pose()`
    로 분리해 두 스킬이 같은 실행 계약을 공유합니다(공개 스킬 계약은 그대로 유지).
  - `agent_node/nav_safety.py` — `has_cloid_navigation_pose_skill()`,
    `ensure_cloid_navigation_safety()`, `prepare_cloid_navigation()`,
    `prepare_navigation()` 디스패처, 준비 상태 latch(`is/mark/invalidate`)와
    성공 후처리 훅(`on_skill_succeeded`)을 추가했습니다. 팔 정책이 없는 로봇과
    테스트 더블(MagicMock)은 게이트 대상에서 제외합니다.
  - `skills/manager.py` — 스킬 성공 후 실행할 훅을 주입식으로 받도록 했습니다
    (`set_post_skill_success_hook`). 팔/그리퍼를 움직인 스킬이 성공하면 주행 전 자세
    준비 상태가 무효화되어 다음 이동 전에 다시 요청합니다.
  - `agent_node/execution.py` — 게이트가 삽입한 `_policy_prelude` 항목을 자체완결형/
    백그라운드 체이닝 규칙에서 제외하고, 실제 실행 체인 기준으로 규칙을 판단합니다.
  - 호출부를 디스패처로 통일했습니다: `planner/llm_planner.py`, `execution.py`,
    `direct_skills.py`, `autonomous_skill/{action_nodes,execution_nodes,navigation_nodes}.py`,
    `navigation_skill/patrol.py`. 이제 호출부가 로봇 종류를 판단하지 않습니다.
  - `agent_node/prompts.py` — 게이트가 켜진 배포에만 `[CLOiD 주행 안전 정책]` 을
    주입해, LLM 이 자세 스킬을 계획에 넣지 않고 실패 시 이동하지 않도록 안내합니다.
- **설정 계약**: `agent.cloid_navigation_pose_enabled`(env
  `RC_CLOID_NAVIGATION_POSE_ENABLED`, launch `cloid_navigation_pose_enabled`, 기본
  `false`)를 contract v2.8.0 에 등록하고, 생성 아티팩트 6개(Go/Python/shell/schema/reference)를
  `./rclaw contract update --from` 으로 동기화했습니다. CLI 소비자(launcher `args.go`,
  `cmd/run.go`), `scripts/run_robo_claw_docker.sh`, `.env.example` 도 같이 반영했습니다.
- **기본값**: 스위치 기본값은 `false` 입니다. 스킬 모듈이 등록되지 않으면 게이트가
  비활성화되어 기존 동작이 그대로 유지됩니다. 1호/2호 구분 없이 켤 수 있고, 상체 구동
  오류 개체(2호)는 설정에서 끄도록 문서화했습니다.
- **한계**: `cloid.move_boxing` 완료 피드백이 없어 실제 자세 도달은 확인하지 않습니다.
  준비 상태는 "요청 성공 후 상체를 움직이지 않음"까지만 보장합니다. 자세 복원은
  수행하지 않습니다. boxing 자세 자체의 주행 안전성(무게 중심·전고·라이다 가림)은
  실기 검증이 필요합니다.
- **검증**: `task unit-test` 전건 통과, `task lint`(ruff/스킬 카탈로그/프롬프트 톤/의존성),
  `./rclaw contract check`, `go test ./...`(robo_claw_cli) 통과. 신규 테스트:
  `test_cloid_navigation_pose_skill.py`, `test_skill_manager_post_hook.py`,
  `test_nav_safety.py`(CLOiD 게이트/latch 13건), `test_skill_chain_side_effects.py`
  (policy prelude 예외), bringup 계약/launch 등록 테스트.

## 2026-10-15 — 에이전트 코어 구조 리팩터링 (모듈 분해·중복 제거·테스트 정비)

- **배경**: 최근 기능 추가가 `skill_manager.py`, `planner.py`, `skills/*` 에 집중되면서
  1000줄 이상 단일 파일, 복사된 헬퍼, 테스트 하네스 drift 가 누적되었습니다. 기능 변경
  없이 구조와 계약을 정리하고 재발 방지 장치를 추가했습니다.
- **모듈 분해**
  - `skill_manager.py`(1396줄)를 `skills/base.py`(BaseSkill/SkillResult)와
    `skills/manager.py`(SkillManager)로 분리하고 기존 경로는 재-export shim 으로
    유지했습니다. `SkillManager.execute()` 215줄을
    `_validate_execution`/`_run_with_retries`/`_finalize_execution` 으로 분해했습니다.
  - `agent_node/planner.py`(1130줄)를 `planner/{routing,classify,answers,llm_planner}`
    패키지로 분해했습니다.
  - `skills/cleanup_*` 3개 파일을 `skills/cleanup/` 패키지로 통합하고 기존 경로는
    shim 으로 유지했습니다.
- **중복 제거**
  - ROS future/서비스 대기 헬퍼(`_wait_for_future`/`_call_service`/`_local_wait_sec`)를
    `ros_future.py` 로 통합했습니다(4곳 → 1곳).
  - `skills/_param_utils.py`(bool/timeout 파싱), `skills/_battery.py`(sysfs 배터리),
    `perception_skill/_camera.py`(그리퍼 카메라 판별)를 신설해 복제를 제거했습니다.
  - 사전 라우팅 결과를 `RouteDecision` 하나로 수렴하고 legacy dict 왕복과
    dict→결정 변환 중복을 제거했습니다.
- **전역 상태 정리**
  - 미사용 전역 목표 상태(`ACTIVE_GOAL_*`)를 제거했습니다.
  - `cooperation_skill`/`autonomous_skill` 의 실행 슬롯 점유를 claim/release API 로
    통일했습니다. 중지 경로가 wake 이벤트를 세우지 않아 종료가 지연되던 문제도 함께
    해소했습니다.
- **버그 수정**
  - `_best_detection` 폴링 루프가 구독 생성 실패 시 sleep 없이 재시도해 CPU 를 소진하고
    에러 로그를 폭주시키던 문제(실측 3초 동안 1,464,100회)를 최소 폴링 간격으로
    막았습니다.
- **테스트 정비**
  - fake node 가 백엔드를 파라미터로 전달하지 않아 모든 스킬이 moveit 으로 오판하던
    문제 등 누적된 API drift 를 원인별로 정리해, 제외 테스트의 실패 43건을 0건으로
    복구했습니다.
  - 실제 타임아웃/슬립을 기다리던 테스트를 mock 으로 정리하고 coverage 를
    `unit-test-cov` 로 분리해 `task unit-test` 를 165초에서 34초로 단축했습니다.
  - 대형 테스트 파일을 관심사별로 분할하고 공용 하네스(`_*_helpers.py`)를 승격했습니다
    (최대 2771줄 → 601줄).
- **재발 방지**
  - ruff mccabe `max-complexity=35` 게이트를 도입했습니다(초과 함수는 개별 noqa).
  - ROS 비의존 순수 모듈 16종의 경계를 AST 로 검증하는 회귀 테스트를 추가했습니다.
- **검증**: `task lint`, `task unit-test`(1264 passed), 전체 pytest(1419 passed),
  `task contract-check`, `task lint-skills`(104 skills)를 통과했습니다.

## 2026-10-14 — rclaw launch 경로 CLOiD 개체 설정 launch 인자 누락 수정

- **배경**: CLOiD 상황별 표현 모션 자동 재생을 AI Config Server 프로필에서
  `RC_CLOID_EXPRESSION_ENABLED=true` 로 켰는데도 실기에서 인사 시 표현 모션이
  재생되지 않았습니다. 조사 결과 AI Config Server 캐시 `.env` 에는 값이 있었지만
  실행 중인 `ros2 launch` 인자에는 `cloid_expression_enabled` 가 없었고,
  `skill_modules` 에 `robo_claw_agent.skills.cloid_express_skill` 이 등록되지
  않았습니다.
- **원인**: 로봇은 `launch.sh` 의 `rclaw launch` 로 기동합니다. `rclaw run` 경로
  (`robo_claw_cli/cmd/run.go` `BuildRunLaunchArgs`)에는 CLOiD 매핑이 있었지만,
  `rclaw launch` 가 쓰는 `robo_claw_cli/launcher/args.go` `BuildCommonLaunchArgs`
  에는 CLOiD 개체 설정 매핑이 전혀 없었습니다. 그 결과
  `cloid_expression_enabled` 가 launch 인자로 전달되지 않아 launch 파일 기본값
  `false` 가 적용되고 `cloid_express` 스킬이 미등록 상태로 남았습니다. 완료 훅은
  `has_skill("cloid_express")` 게이트에서 즉시 비활성으로 빠졌습니다.
- **조치**: `launcher/args.go` `BuildCommonLaunchArgs` 에 계약(`contract.RuntimeFields`)
  을 단일 출처로 삼아 `agent.cloid_cleanup_demo_enabled`,
  `agent.cloid_cleanup_demo_motion_ids_json`, `agent.cloid_expression_enabled` 를
  launch 인자로 전달하는 블록을 추가했습니다. 로컬/도커 launch 모드가 모두
  `CommonLaunchArgs` 를 사용하므로 두 경로가 함께 복구됩니다. 이 변경으로 정리
  시연 allowlist(`RC_CLOID_CLEANUP_DEMO_MOTION_IDS_JSON`)도 원격 설정값이 그대로
  적용됩니다.
- **검증**: `launcher/args_test.go` 에 세 개의 단위 테스트
  (`TestBuildCommonLaunchArgsCloidProfileSettings`,
  `TestBuildCommonLaunchArgsCloidSettingsOmitted`,
  `TestBuildCommonLaunchArgsForwardsEveryCloidContractField`)를 추가했습니다.
  `go build ./...`, `go test ./...`, `gofmt`, `go vet` 를 robo_claw_cli 에서
  통과했습니다.

## 2026-10-13 — SkillManager 중첩 스킬 실행 스레드 풀 데드락 및 타임아웃 후 모션 지연 실행 결함 해결

- **배경**:
  - `SkillManager._executor`가 `ThreadPoolExecutor(max_workers=1)` 단일 작업 스레드로 구성되어 있어, `cleanup_demo_skill`, `tidy_home_skill`, `autonomous_cooperate` 등 부모 스킬 실행 중에 내부에서 `skills.execute("list_cloid_motions", ...)` 또는 `skills.execute("execute_cloid_motion", ...)` 등의 자식 스킬을 타임아웃과 함께 호출하면 단일 워커가 부모 스킬에 의해 점유되어 자식 작업이 큐에서 블로킹되는 풀 기아(worker starvation) 데드락이 발생했습니다.
  - 이로 인해 `list_cloid_motions`와 `execute_cloid_motion`이 5.0초/60.0초 타임아웃으로 실패하고 부모 스킬이 에러를 반환하며 종료되었습니다.
  - 또한 `_execute_with_timeout`에서 타임아웃 발생 시 큐에 대기 중이던 미실행 작업에 대해 `future.cancel()`을 호출하지 않아, 부모 스킬이 실패 종료되어 워커 스레드가 비워지자마자 큐에 잔류하던 모션 실행 작업이 뒤늦게 실행되어 "스킬 타임아웃 실패 통보 이후에 로봇이 모션을 재생"하는 심각한 시차 오작동이 발생했습니다.
- **조치**:
  - `skill_manager.py`: `SkillManager._executor`의 `max_workers`를 1에서 16으로 상향하여 중첩(nested) 스킬 호출 시 워커 데드락을 완전히 해소했습니다. 타임아웃 발생 시 `future.cancel()`을 호출하여 큐에 대기 중이던 작업이 타임아웃 이후에 뒤늦게 실행되지 않도록 안전 가드를 추가했습니다. 스레드 풀 정리를 위한 `shutdown` 메서드를 추가했습니다.
  - `cloid_motion_skill.py`: `ExecuteCloidMotionSkill`에 `cancel()` 메서드를 추가하여 모션 체인 대기 중 협조적 취소가 즉시 반영되도록 구현했습니다.
  - `test_skill_manager.py`: 부모 스킬에서 `SkillManager.execute`로 자식 스킬을 호출할 때 데드락 없이 정상 완료되는지 검증하는 단위 테스트(`test_nested_skill_execution_does_not_deadlock`)와, 풀 포화 상태에서 타임아웃된 큐 작업이 풀이 비워진 뒤에도 실행되지 않는지 검증하는 단위 테스트(`test_queued_skill_cancels_on_timeout_and_does_not_execute_later`)를 추가했습니다.
  - `test_cloid_motion_skill.py`: `ExecuteCloidMotionSkill.cancel()` 호출 시 `_MOTION_CHAIN_STOP_EVENT`가 설정되는지 검증하는 단위 테스트(`test_execute_cloid_motion_cancel_sets_stop_event`)를 추가했습니다.
- **검증**: `test_skill_manager.py` (26건), `test_cloid_motion_skill.py` (21건), `test_cleanup_demo_skill.py` (7건), `test_tidy_home_skill.py` (31건) 등 총 85건의 관련 단위 테스트 통과, `task contract-check`, `task deps-check`, `task build-fast`, Ruff 정적 검사 및 포맷팅 검증 완료.

## 2026-10-13 — 정리 시연 제약 완화 및 로컬 모션 덮어쓰기 버그·모션 실행 타임아웃(10초) 해소

- **배경**:
  - 1호기가 직접 정리 작업을 수행하거나 동료(2호)의 시연 요청을 받아 수행할 때, 실제 물리 Pick & Place(집기/배치)용 안전 가드(모호/위험 물체 감지 시 중단)가 단순 시연 모션에도 적용되어 방 안에 컵, 책, 옷, 포장지 등이 보이면 `ambiguous_scene`으로 시연이 강제 중단되는 문제가 발생했습니다.
  - 또한, 1호기가 로컬에서 시연 모션(`execute_cloid_motion`)을 결정했음에도 `tidy_home_skill.py`에서 물리 조작 계획 단계(`decide.tick()`)를 추가 호출하여 결정된 모션을 덮어쓰고 `no_action`으로 처리되어 실제 모션을 수행하지 못했습니다.
  - 또한, `cleanup_demo_skill` 및 `tidy_home_skill`에서 `execute_cloid_motion` 호출 시 타임아웃이 10.0초로 과도하게 짧게 설정되어 있어, 실제 실기 모션이 발행·구동 중임에도 선행 모션 간격(10초)이나 ROS 통신 지연으로 인해 스킬 타임아웃 오류가 발생하던 문제를 해결했습니다.
- **조치**:
  - `cleanup_demo_skill.py`: 단순 제자리 제스처/스캔 시연 목적에 맞추어 `_has_ambiguous_cleanup_indication` 중단 가드를 제거하고, 현장에 도착해 요청 대상 또는 정리 대상 후보가 확인되면 안전한 허용 모션을 즉시 수행하도록 제약을 완화했습니다. 모션 카탈로그 조회 실패 시 허용 모션 ID 기본 매핑으로 폴백하도록 안정성을 강화했으며, `execute_cloid_motion` 실행 타임아웃을 10.0초에서 60.0초로 상향하여 정상 완료를 보장했습니다.
  - `tidy_home_skill.py`: `decided_skill`이 이미 `execute_cloid_motion`으로 결정된 경우 물리 조작용 LLM 계획(`decide.tick()`)을 건너뛰고 바로 모션 실행(`execute.tick()`)으로 직행하도록 수정하여 `no_action`으로 종료되던 결함을 해결했습니다 (`demo_motion_executed` 정상 반환). `execute_cloid_motion` 실행 타임아웃을 60.0초로 상향했습니다.
- **검증**: `test_cleanup_demo_skill.py` (7건), `test_tidy_home_skill.py` (31건), `test_autonomous_cleanup_delegation.py` (32건) 포함 전체 단위 테스트 1,173건 통과, `task contract-check` 통과, Ruff 정적 검사 및 포맷팅 통과.

## 2026-10-13 — CLOi 2호 상체 구동 불가 반영 및 정리 시연 로컬 수행 엄격화·동료 위임 보장

- **배경**: CLOi 2호는 상체/팔 모터 고장 상태(`SKILLS.cloid.2.md`)로 `cleanup_demo` 스킬이 제외되어 있고 `cloid_cleanup_demo_motion_ids_json = []`으로 설정되어 있습니다. 그러나 `ResolveCleanupHandoff`에서 `execute_cloid_motion` 스킬 존재 여부만으로 `local_demo_capable`을 판단하고, 허용 ID 목록이 비어있을 때 기본값 `[22, 128]`로 폴백하면서 2호가 동료(1호)를 부르지 않고 로컬 모션(`task ready pose`)을 직접 시도하려다 `no_action`으로 종료되는 문제가 발생했습니다.
- **조치**:
  - `ResolveCleanupHandoff`에서 로컬 시연 가능 여부(`local_demo_capable`)를 판단할 때, `cleanup_demo` 스킬 보유 및 `cloid_cleanup_demo_motion_ids_json`에 실제 양의 정수 ID가 1개 이상 등록된 경우(1호 프로필)에만 `True`로 판정하도록 엄격화하고, 하드코딩 기본 폴백(`[22, 128]`)을 완전히 제거했습니다.
  - 이를 통해 2호는 `local_demo_capable`이 `False`로 판정되어 자체 모션을 실행하지 않고, 정리 시연 권한이 있는 동료 로봇(1호)에게 정상적으로 `cleanup_demo`를 위임합니다.
  - `tidy_home_skill.py`에서 로컬 시연 모션 실행(`decided_skill == "execute_cloid_motion"`) 경로를 추가하여 1호가 로컬에서 모션을 직접 수행할 때 `demo_motion_executed`로 정상 종료되도록 처리했습니다.
- **검증**: `test_autonomous_cleanup_delegation.py`의 `test_cloi2_does_not_execute_local_motion_and_delegates_to_cloi1` 신규 단위 테스트 추가 및 전체 단위 테스트(1,171건) 통과, Ruff 정적 검사 및 포맷팅 통과.

## 2026-10-13 — CLOiD 상황별 표현 모션 자동 재생 추가

- **배경**: CLOiD 등록 모션 카탈로그에는 인사·대화·탐색·실패 같은 상황별 모션이 있지만,
  사용자가 명시적으로 요청할 때만 실행되어 상호작용이 딱딱했습니다. 태스크를 마친 뒤
  상황에 맞는 모션을 자동으로 한 번 재생해 친근함을 높입니다.
- **조치**:
  - 환경변수 `RC_CLOID_EXPRESSION_ENABLED`(launch `cloid_expression_enabled`, 기본
    `false`)로 켜고 끕니다. `true` 일 때만 `cloid_express_skill` 모듈을 등록합니다.
  - `cloid_expression_policy.py` 추가 — 상황→모션 ID allowlist(상수)와 `pre_id` 없는
    모션만 고르는 선택기, 반복 회피.
  - `cloid_express_skill.py` 추가 — 내부 스킬 `cloid_express`. 카탈로그에서 상황에 맞는
    모션을 골라 검증된 `execute_cloid_motion` 경로로 위임합니다.
  - `execution.py` — 태스크 완료 시 `_maybe_play_cloid_expression` 이 상황을 판정해
    백그라운드 스레드로 표현 모션을 1회 요청합니다. 베이스 주행 스킬이 실행된 태스크와
    이동 표현이 있는 명령은 제외합니다.
  - contract(`agent.cloid_expression_enabled`, v2.7.0)와 launch/CLI/shell 매핑, `.env.example`
    문서를 함께 갱신했습니다.
- **안전**: 태스크당 1회, 주행 태스크 제외, `pre_id` 모션 제외, allowlist 상수 고정.
  `MotionCmd` 는 완료 응답을 주지 않으므로 결과는 실행 요청까지만입니다.
- **검증**: `task unit-test` **1194 passed / 2 deselected**, `task lint-skills` 통과,
  `./rclaw contract check` 통과, 신규 파일 Ruff 검사 통과. 실기에서 표현 모션 안전성
  검증은 아직 하지 않았습니다.

## 2026-10-13 — CLOiD 포장용 최소 부피(boxing) 자세 스킬 추가

- **배경**: CLOiD 는 출하 포장처럼 부피를 최소로 줄여야 할 때 가장 움츠린 boxing 자세를
  사용합니다. 이 자세는 허리를 URDF 한계까지 숙이고(`waist_joint_1..3`) 양팔을 앞으로
  접어(`arm_joint_4=90°`) 전고를 낮춥니다. boxing 은 ScenarioManager 등록 모션이 아니어서
  기존 `execute_cloid_motion` 경로로는 실행할 수 없었습니다.
- **실측 조사**: CLOiD 1호(`cloi@192.168.50.105`)의 `cloi-tofu` 컨테이너에서 확인했습니다.
  boxing 자세는 tofu tofupy 스크립트 `cloid.move_boxing` 이며, OQC 스테이지(`aging` 선행
  + OQC 기록)를 거치는 `/tofu_stage_control` 은 포장 용도에 부적합합니다. tofu 는
  `/script_runner/run_script`(`tofu_msgs/action/RunScript`) action 으로 임의의 tofupy
  스크립트를 실행합니다.
- **조치**:
  - `src/tofu_msgs` 추가 — `action/RunScript.action` wire-compatible subset vendoring
    (`task_manager_msgs` 와 동일 방식, 로봇 설치본과 type description 이 일치).
  - `robo_claw_agent` 의존성에 `tofu_msgs` 추가(`package.xml`, `CMakeLists.txt`).
  - `src/robo_claw_agent/robo_claw_agent/skills/cloid_packing_pose_skill.py` 추가 —
    `set_cloid_packing_pose` 스킬. `/script_runner/run_script` 로 `cloid.move_boxing` 을
    요청하고 스크립트 정상 종료만 확인합니다. `confirm=true` 필수, `risk_level=dangerous`,
    `exclusive_resources=(cloid_motion,)`, 정지 상태에서만 사용합니다.
  - `robo_claw.launch.py` 가 `robot_config:=cloid` 이면 개체(1호/2호) 구분 없이 이 모듈을
    등록합니다.
  - 문서 갱신: `docs/SKILLS.md`, `docs/CLOiD_GUIDE.md`, `SKILLS.cloid.1.md`,
    `SKILLS.cloid.2.md`. `validation/system1/skill_catalog.json` 및 `tool_cases.jsonl`
    재생성·추가.
- **한계**: `RunScript` 는 실제 자세 도달을 확인하지 않으므로 결과는
  `completion_confirmed=false` 로 보고합니다. `waist_joint_3`(-67°)가 RoboClaw 한계 파일
  하한(-66.0°)보다 약 1° 크지만, 실측 로봇은 `TOFU_USE_LIMITS=false` 로 동작해 실행됩니다.
  실기에서 boxing 자세 자체의 안전성 검증은 아직 하지 않았습니다.
- **검증**: `task unit-test` **1170 passed / 2 deselected**, `test_cloid_packing_pose_skill.py`
  20건 및 `test_cloid_robot_config.py` 신규 2건 통과, `task lint-skills` 통과, 신규 파일 Ruff
  검사·포맷 통과, `colcon build --packages-select tofu_msgs robo_claw_agent` 성공.

## 2026-10-13 — 시연용 정리 항목(쓰레기·수건·쿠션) 단순화 및 로컬 모션 우선 수행·동료 재관찰 조건 완화

- 사용자의 단순 시연 목적에 맞추어 복잡하고 세분화된 분기 조건을 단순화합니다.
- **로컬 로봇 우선 실행**: 로컬 로봇이 시연 모션 스킬(`execute_cloid_motion`/`list_cloid_motions` 또는 `cloid_cleanup_demo`)을 보유하고 정리 가능한 항목(쓰레기, 수건, 쿠션 등)을 발견하면, 동료에게 위임하지 않고 로컬에서 바로 안전한 허용 시연 모션을 선택해 실행하도록 개선합니다.
- **정리 대상 추출 오류 해소**: 씬 분석 텍스트에 "쓰레기통" 등 수거함 단어가 포함되어 있을 때 `"쓰레기"` 서브스트링으로 오인 추출되던 문제를 해결하고, 이미 필터링된 정리 후보 라벨(`_cleanup_target_labels`) 및 폐기물 우선 정렬을 적용하여 수건·쿠션 등의 대표 대상을 정확히 추출하도록 개선합니다.
- **동료 현장 재관찰 완화**: 동료 로봇(`CleanupDemoSkill`)이 현장에 도착했을 때, 요청된 대상명(예: `쓰레기`)과 엄격히 일치하지 않더라도 현장에서 정리 가능한 후보(`수건`, `쿠션`, `쓰레기` 등)가 확인되면 거부하지 않고 정리 시연 모션을 정상 수행하도록 개선합니다 (결과 보고 시 요청 대상과 실제 확인 대상을 함께 안내).
- **의존성 분리 방어**: `approach_object.py`의 `cv_bridge`/`sensor_msgs` 및 `tidy_home_skill.py`의 `get_object_location` fallback에 방어 임포트를 적용하여 비-ROS/단위 테스트 환경의 호환성을 보장합니다.
- **검증**: `test_cleanup_demo_skill.py`, `test_autonomous_cleanup_delegation.py`, `test_tidy_home_skill.py` 포함 전체 단위 테스트 1,148건 통과, `task contract-check` 통과, Ruff 정적 검사 및 포맷팅 통과.

## 2026-10-13 — System 1(Laya) 및 복합 구문 가드 우회 없는 정리 시연 프로토콜 직접 라우팅 및 지연 해소


- `SystemOneRouter`와 `RuleRouter`에서 기기 간 버전화 프로토콜(`ROBOCLAW_CLEANUP_DEMO_V1:`)을 감지하면 Laya 자연어 분류 모델 및 `looks_compound`(한국어 접속사 분해 가드)를 거치지 않고 `cleanup_demo` 다이렉트 스킬로 직행하도록 개선합니다.
- Laya 모드(`SYSTEM1_ROUTER=laya`) 활성화 시 1호가 수신한 정리 시연 프로토콜을 자연어 분류 모델로 넘겨 저확신도(0.14)로 인해 LLM으로 폴백되고, LLM에는 `cleanup_demo`(내부 스킬, `is_internal=True`)가 비공개되어 모션 조회가 대신 실행되던 문제를 해결합니다.
- `ExecutionMixin._execute_task_inner`에서 RAG 및 LLM 컨텍스트 수집(`collect_task_context`)을 사전 라우터 판단 이후로 지연하여, 다이렉트 스킬 및 단순 고정 응답 요청 시 불필요한 LLM 쿼리 정제·임베딩 검색 지연(~4.6초)을 제거합니다.
- **검증**: `test_fast_router.py`, `test_system1_router.py`, `test_execution_routing.py` 단위 테스트 12건 포함 전체 단위 테스트 1,145건 통과, Ruff 정적 검사 및 `task contract-check` 통과.

## 2026-10-13 — CLOi 휴머노이드 피어 능력 분류 및 생활용품 정리 시연·한영 레이블 대조 개선

- `_query_grpc_peer_capability`에서 CLOi 계열 로봇(이름에 `cloi`가 포함되거나 `execute_cloid_motion`/`cloid_motion` 보유)을 판별하여, 공통 스킬의 `grasp`/`place` 로드 여부와 무관하게 `manipulation` 피어 분류에서 제외하고 `cleanup_demo` 피어로 자동 분류하도록 개선합니다.
- `ResolveCleanupHandoff`에서 현장에 폐기물이 없더라도 수건(`towel`) 또는 쿠션(`cushion`) 후보가 감지된 경우(수건, 쿠션, 방석 등 다중 후보 포함) 수건 최우선 대표 대상을 선정하여 `cleanup_demo` 동료 로봇에게 정상 위임되도록 지원합니다 (장면에 폐기물 후보가 함께 있는 경우 폐기물 최우선 정책 유지).
- `CleanupDemoSkill`의 `_target_reobserved`에 정리 카테고리별 동의어 사전 매칭을 도입하여, 동료 로봇이 전달한 한글 대상명(`수건`, `쿠션`)과 현장 VLM/YOLO의 영문 검출 레이블(`towel`, `cushion`) 및 씬 분석을 정확히 대조하여 모션 시연이 중단되지 않고 실행되도록 보완합니다.
- **검증**: `test_autonomous_cleanup_delegation.py` 단위 테스트 29건, `test_cleanup_demo_skill.py` 5건, `test_cleanup_demo_protocol.py` 2건 전체 통과 및 Ruff 정적 검사 통과.

## 2026-10-13 — 동료 로봇 능력 조회 타임아웃 상향 및 런타임 결과 캐싱

- `_query_grpc_peer_capability`의 기본 타임아웃을 10.0초에서 25.0초(`_PEER_CAPABILITY_DEFAULT_TIMEOUT_SEC`)로 상향하여 피어 로봇의 RAG 정제·System1 추론·LLM 플래닝 처리 지연(~11.5초)으로 인한 불필요한 타임아웃 실패를 해결합니다.
- `_PEER_CAPABILITY_CACHE`를 추가해 성공한 동료 로봇 스킬 목록을 300초 동안 캐싱하고, 실패한 피어는 30초 동안 쿨다운 캐싱하여 동일 탐색 주기 내 중복 질의 및 블로킹 지연을 방지합니다.
- `_discover_peer_agents`에서 `GRPC_TARGET_PEERS_JSON` 환경변수가 비어 있는 경우 `AgentNode`에 전달된 `target_peers_json` ROS 파라미터를 읽도록 지원하고, `robo_claw.launch.py`에서 `agent_node`로 `target_peers_json` 파라미터를 전달하도록 연동합니다.
- `_peer_has_capability`에서 `cleanup_demo` 역할(role) 키워드 매칭을 지원합니다.
- **검증**: `test_autonomous_cleanup_delegation.py` 단위 테스트 24건 및 `test_launch_parameter_value.py` 런치 파라미터 테스트 6건 전체 통과, contract-check 통과, Ruff 정적 검사 통과.

## 2026-10-12 — 혼합 정리 대상의 cleanup_demo 위임 및 동료 스킬 파서 강화

- `ResolveCleanupHandoff`에서 장면에 쿠션·수건 등 생활용품이 함께 감지되더라도 단일 폐기물 후보가 식별되면 해당 폐기물 후보를 대상으로 `cleanup_demo` 시연을 동료에게 정상 위임하도록 개선합니다.
- `QueryPeerCapabilitiesSkill`에서 동료 로봇(LLM)이 대괄호 없는 쉼표 구분 텍스트나 마크다운 불릿 목록으로 응답하더라도 스킬 식별자를 추출하는 폴백 파서를 추가합니다.
- **검증**: 정리 위임, 동료 스킬 조회, 단회 정리 관련 단위 테스트 85건 전체 통과 및 Ruff 정적 검사를 통과했습니다.

## 2026-12-01 — 정리 장소의 다방향 관찰

- `tidy_home`은 각 기억 장소에 도착한 뒤 기존 `describe_surroundings`의 4방향 촬영·VLM 분석을 활용합니다. 정리 관찰 프롬프트는 명확한 폐기물·수건·쿠션·빨래 후보만 다루고, 보관 위치나 좌표를 추정하지 않습니다.
- 4방향 관찰 시작 알림을 장소 추론에 한정하지 않도록 `사방을 둘러보며 주변을 파악합니다`로 일반화합니다.
- 회전 실패 방향의 이미지는 해당 방향 관찰로 인정하지 않습니다. 사용 가능한 방향이 없으면 처리를 보류하고, 일부 방향만 관찰된 경우 미관찰 구역이 깨끗하다고 보고하지 않습니다. 시작 방향 복귀에 실패하면 후속 정리 동작을 보류합니다. 관찰 중 자율 작업이 중단되면 다음 방향 회전을 시작하지 않습니다.
- **검증**: 주변 관찰·정리 및 중단 경로 테스트 35건과 `robo_claw_agent` colcon build를 통과했습니다. 변경 파일의 Ruff 검사, 스킬 카탈로그 및 문서 링크 검사도 통과했습니다. 전체 Python 검증에서는 저장소 전체 Ruff 검사와 오래된 `.coverage` 아티팩트가 남았고, colcon test는 오래된 `robo_claw_core` 바이너리 영향으로 78개 케이스를 모두 건너뛰어 유효한 ROS 테스트 결과를 제공하지 않았습니다. 실제 로봇 회전·카메라 관찰 또는 배포는 수행하지 않았습니다.

## 2026-10-12 — CLOi 선행 모션의 명시적 순차 실행 지원

- `execute_cloid_motion`은 사용자가 `confirm=true`로 직접 실행을 명시 승인하면 카탈로그의 유효한 단일 `pre_id` 선행 모션을 먼저 요청하고 10초 뒤 대상 모션을 요청합니다. 누락·순환·중첩 선행은 차단합니다. STOP 요청은 아직 발행되지 않은 후속 명령을 중단하며, `stop_cloid_motion`은 task queue를 우회해 대기 중에도 실행되도록 합니다.
- MotionCmd에는 완료 피드백이 없으므로 결과는 각 START/STOP 요청 발행까지만 나타냅니다. 10초 간격은 모션 완료 확인이 아니며, cleanup-demo의 allowlist/pre_id 차단 정책은 변경하지 않았습니다.
- **검증**: ROS 없는 대역 테스트에서 선행 체인 순서·간격, 누락/순환 체인 차단, STOP 중단 및 정지 스킬의 큐 선점 실행을 검증합니다. 실제 로봇 실행이나 배포는 하지 않습니다.

## 2026-10-12 — 단회 정리 후보에 생활용품과 유형별 보관 장소 추가

- `tidy_home`에서 명확한 폐기물에 더해 수건, 쿠션/방석, 명확한 빨래/세탁물을 별도 후보 유형으로 인식합니다. 일반 옷·개인 소지품·위험물은 기존처럼 임의 이동하지 않습니다.
- 폐기물은 승인된 폐기 장소로만, 생활용품은 metadata에서 해당 유형을 명시 승인한 비추정 보관 장소로만 배치하도록 검증합니다. CLOi의 `cleanup_demo`는 고정 시연 모션이므로 생활용품을 대상으로 위임하지 않습니다.
- 자세/좌표를 추정하거나 실제 완료를 주장하지 않으며, 유형별 목적지나 실제 조작 능력이 없으면 처리를 보류하고 확인을 요청합니다.
- **검증**: 관련 테스트 34건과 변경 Python 파일의 Ruff 검사, 스킬 카탈로그/문서 링크 검사를 통과했습니다. 전체 validation bundle은 ROS 패키지 source path 없이 pytest를 호출해 collection 오류가 발생했고, 기존 `.coverage` 파일도 현재 소스보다 오래되어 완료 증거로 사용할 수 없습니다.

## 2026-10-12 — CLOi 시연 설정을 공통 contract로 관리

- 공통 runtime config contract v2.6.0에 `agent.cloid_cleanup_demo_enabled` 및 `agent.cloid_cleanup_demo_motion_ids_json`을 추가하고 생성된 Go/Python/shell consumer artifact 및 lock을 갱신합니다. RoboClaw CLI와 Docker launch가 두 설정을 launch argument로 전달합니다.
- 비어 있는 allowlist는 CLOi 1호 승인 기본값 `[22,60]`을 사용하고 `[]`는 끕니다. CLOi 2호에는 시연을 적용하지 않으며 catalog `pre_id` 가드는 유지합니다. AI Config Server에서 설정 필드를 편집하고 배포 `.env`에 내보내도록 연결합니다.
- 계약 변경은 로컬 생성/소비자 반영만 수행했으며 공식 GitLab release, 프로필 값 갱신, 로봇 배포는 하지 않았습니다.

## 2026-10-12 — 동료 로봇 capability 설정 계약 동기화

- 공통 runtime config contract를 v2.5.0으로 갱신하고 `messenger.target_peers_json`의 `GRPC_TARGET_PEERS_JSON`/API/ROS 매핑을 등록합니다. 정리 시연 동료는 `capabilities: ["cleanup_demo"]`로 명시하며, `role` 필드는 capability를 대체하지 않습니다.
- 생성된 Go/Python/shell 설정 consumer artifact와 계약 lock을 동기화합니다. AI Config Server의 피어 편집 폼에서 capability를 입력할 수 있도록 반영하며, 실제 프로필 값 변경이나 로봇 배포는 수행하지 않습니다.

## 2026-10-12 — CLOi 정리 시연 피어 요청 분리

- CLOi 2호의 정리 위임을 실제 집기 능력과 별도의 `cleanup_demo` capability로 구분합니다. 요청에는 요청 ID, 기억된 방 이름, 후보 이름, 관찰 요약만 포함하며 물체 3D 좌표를 전달하지 않습니다.
- CLOi 1호의 시연 경로 플래그 기본값은 `true`로 설정하고, 검토된 모션 ID allowlist가 비어 있으면 스킬 등록을 차단합니다. 수신 측은 기억 장소 이동·대상 재관찰 후 선행 모션이 없는 허용 모션 한 번만 요청합니다. 물체 이동·정리 완료·모션 완료를 주장하지 않으며 ID 59/60은 차단합니다.
- 요청 로봇은 Nav2 안전 검사를 거친 짧은 상대 이동으로 접근 공간을 확보합니다. 이동 실패 시 피어 요청을 취소하며, 동료 위임은 로컬 pick/place 계획 검사와 분리하고 결과 대기 시간을 제한합니다. 공통 CLOi 상태 표시 모션은 기본 비활성화합니다.
- **검증**: 선택 단위 테스트 23건 통과, 변경 Python 파일 Ruff 검사 통과, `./rclaw contract check` 통과. 전체 Python validation bundle은 ROS 2/generated message import가 없는 환경에서 테스트 수집 오류로 완료되지 않았으며, 실기 모션 ID와 CLOi MotionCmd 완료 피드백은 확인하지 않았습니다. 실제 배포 전 1호 전용 모션 allowlist를 검토해야 합니다.

## 2026-10-12 — CLOi 1호 정리 시연 기본 모션

- CLOi 1호(`RC_AGENT_ID=cloid01` 또는 `cloi01`)에만 정리 시연 기본 allowlist `[22, 60]`을 적용합니다. ID 22는 좌우 탐색(`scan`)이며, 60은 등록된 `wipe_2` 모션입니다. `RC_CLOID_CLEANUP_DEMO_MOTION_IDS_JSON=[]`로 비활성화할 수 있습니다.
- ID 59와 60을 정리 시연의 명시적 allowlist에서 더는 숫자만으로 차단하지 않습니다. 단, 모션 카탈로그에 `pre_id`가 설정된 항목은 계속 차단하며 선행 모션을 자동 실행하지 않습니다. CLOi 2호에는 기본 allowlist나 시연 스킬을 적용하지 않습니다.
- **검증**: 관련 launch 테스트는 현재 개발 환경에 ROS `launch` 모듈이 없어 수집 단계에서 실행되지 않았습니다. cleanup policy 회귀 테스트는 ROS 독립 경로에서 실행합니다. 실제 로봇에서 모션을 실행하거나 배포하지 않았습니다.

## 2026-10-08 — 정리 요청(tidy_home / 자율 순찰)의 RAG 및 시맨틱 맵 장소 좌표 해석 강화

- **증상**: 실기(CLOiD 2호)에서 이동 요청("주방으로 가줘")은 RAG/시맨틱 맵 좌표를 정상 조회해 이동하지만, 정리 요청("주방 정리해줘", "정리해줘")은 기억된 장소 좌표를 찾지 못해 작업이 시작되지 않는 문제 발생.
- **원인**:
  - `helpers.py`: `_extract_rag_location_candidates`가 `metadata` 내 `x`, `y` 필드 부재 시 텍스트 파싱을 시도하지 않고 제외했으며, 주행 성공 자동 기록(`navigated_coordinate`)처럼 본문 텍스트 괄호에 장소명이 들어간 경우 메타데이터 키 부재로 `RAG위치N`으로 치환되어 이름 매칭이 실패함.
  - `tidy_home_skill.py`: 방 범위(`scope="room"`) 정리 시 `navigate_to`의 검증된 다계층 좌표 해석 경로(`_resolve_target_coordinates`)를 거치지 않아, 시맨틱 맵 직접 조회 및 RAG 임베딩 검색이 누락됨.
  - `patrol_nodes.py`: `_gather_place_candidates`가 로컬 시맨틱 맵만 조회하고 RAG 후보(`_extract_rag_location_candidates`) 호출이 누락되어 있었음.
- **조치**:
  - `helpers.py`: `_extract_rag_location_candidates`에 텍스트 정규식(`(x, y)`, `x: ..., y: ...`) 좌표 파싱과 텍스트 끝 괄호/`_entry_all_names` 장소명 복원 로직 추가.
  - `tidy_home_skill.py`: `scope="room"` 정리 장소 조회 실패 시 `_resolve_target_coordinates`를 fallback으로 연동하여 이동 스킬과 동일한 기준으로 좌표 복원.
  - `patrol_nodes.py`: `_gather_place_candidates`에 `_extract_rag_location_candidates` 결합.
  - `test_tidy_home_skill.py` 및 `test_autonomous_act.py`에 회귀 방지 단위 테스트 추가.
- **검증**: `test_tidy_home_skill.py` 16건 통과, `test_autonomous_act.py` 관련 테스트 통과, Ruff 정적 검사 통과, `task build-fast` 빌드 성공.

## 2026-10-08 — CLOiD 개체별 소울 프로필 분리 (1호/2호)

- **배경**: 스킬 가이드에 이어 소울(개성)도 개체 상태를 반영해야 했다. 1호는 팔·상체 모션을 쓰는 정상 개체이고, 2호는 팔·상체 구동 오류 상태라 자기 소개와 말투에서 가능/불가능을 담담하게 전달할 필요가 있다.
- **조치**:
  - `src/robo_claw_bringup/config/ROBOT.cloid.1.md`, `ROBOT.cloid.2.md` 추가 — 공통 성격·가치관 위에 개체 상태를 반영한 개성·말투를 정의.
  - `robo_claw.launch.py`: 스킬 가이드/소울 기본값 해석을 `_resolve_config_file_default()` 로 통합. `robot_soul_file` 미지정 시 `ROBOT.<robot_config>.md` → `ROBOT.<robot_config>.1.md` 순서로 찾고 개체 번호 미지정 경고를 출력.
  - `test_cloid_robot_config.py`: 두 소울 문서 존재·차이 검증과 `robot_soul_file` 로 2호 소울을 선택하는 launch 배선 테스트 추가.
  - `docs/ROBOT_CONFIG.md`, `docs/CLOiD_GUIDE.md`, `.env.example`: 개체별 소울 선택 방법 문서화.
  - `scripts/check_prompt_tone.py`: 개체별 소울 파일(`ROBOT.*.md`)도 강제어 점검 대상에 포함.
- **검증**: `test_cloid_robot_config.py` 16건 통과, `robo_claw_bringup` colcon build(symlink-install) 성공, `scripts/check_prompt_tone.py` 합계 10/10 유지, Ruff 검사 통과.

## 2026-10-08 — CLOiD 개체별 스킬 가이드 분리 (1호/2호)

- **배경**: CLOiD 1호는 이동과 CLOi 등록 상체 모션을 모두 사용할 수 있지만, 2호는 팔·waist·neck 구동 오류로 상체를 움직이는 경로를 사용할 수 없다. 단일 `SKILLS.cloid.md` 문서가 두 개체 상태를 구분하지 못해 2호에서 상체 모션·조작·정리 표시 모션이 계획될 위험이 있었다.
- **조치**:
  - `src/robo_claw_bringup/config/SKILLS.cloid.1.md` 추가 — 1호 전용 가이드(이동 + CLOi 등록 상체 모션 사용 가능, 공통 CLOiD 제약 포함).
  - `src/robo_claw_bringup/config/SKILLS.cloid.2.md` 추가 — 2호 전용 가이드(상체 구동 오류, `execute_cloid_motion`·조작 스킬·정리 표시 모션 사용 불가, 주행·인지·조회·정지 전용, `cloid_cleanup_indicator_enabled=false` 안내).
  - `src/robo_claw_bringup/config/SKILLS.cloid.md` 제거.
  - `robo_claw.launch.py`: `SKILLS.<robot_config>.md` 가 없으면 `SKILLS.<robot_config>.1.md` 를 개체 기본값으로 사용하고, 개체 번호 미지정 경고를 출력하도록 개체 fallback 추가.
  - `test_cloid_robot_config.py`: 두 개체 문서 존재·차이 검증과 `skills_guide_file` 로 2호 문서를 선택하는 launch 배선 테스트를 추가.
  - `docs/CLOiD_GUIDE.md`, `.env.example`: 개체별 가이드 선택 방법과 2호 배포 설정을 문서화.
- **검증**: `src/robo_claw_bringup/tests/test_cloid_robot_config.py` 12건 통과, `robo_claw_bringup` colcon build(symlink-install) 성공, `scripts/check_prompt_tone.py` 합계 10/10 유지.

## 2026-10-08 — Discord 분할 전송 폭주 방지 및 get_status 경량화

- **증상**: 실기(CLOiD)에서 "주방에 갔다가 안방으로 와줘" 실행 중 `follow_waypoints` 실패 후 `get_status`를 거쳐 요약 라운드 폴백으로 넘어간 뒤, Discord로 base64 바이트코드 문자열이 끊임없이 분할 전송되는 현상 발생.
- **원인**:
  - `get_status` 스킬이 `include_image=True` 기본값으로 카메라 base64 이미지를 `status_details`에 주입함.
  - 요약 라운드 실패 시 결정론적 폴백 답변(`_compose_result_answer`)으로 풀린 대용량 텍스트가 Discord 분할 전송 루프(`_split_discord_message`)에서 상한 없이 1,900자 단위로 수백 개로 쪼개져 연속 전송됨.
- **조치**:
  - `channels.py`: `DISCORD_MAX_CHUNKS = 10` 상한을 두고 초과 시 생략 안내문(`... (메시지가 너무 길어 일부가 생략되었습니다)`)을 붙여 전송 폭주 차단.
  - `status.py`: `GetStatusSkill`의 `include_image` 기본값을 `False`로 변경하고 `input_schema`에 선언하여 텔레메트리 조회 본연의 목적에 맞게 경량화.
  - `answer.py` / `planner.py`: `MAX_FINAL_ANSWER_CHARS = 4000` 상한 및 `_clip_text_length` 헬퍼를 적용하여 최종 사용자 답변이 비정상적으로 비대해지는 것을 방어.
  - `scripts/system1_skill_catalog.py`로 `skill_catalog.json` 갱신.
- **검증**: `test_discord_channel.py` (5 passed), `test_final_answer_sanitize.py` (24 passed), `test_result_binary_omission.py` (5 passed), `test_new_skills.py::test_get_status_skill` (1 passed), `test_catalog_is_up_to_date` (1 passed), Ruff 및 format 검사 통과.

## 2026-10-08 — 단회 `tidy_home` 정리 작업

- `tidy_home`을 추가해 특정 기억 장소 또는 집 전체의 기억된 시맨틱/RAG 장소를 한 번씩 확인하도록 구성했습니다. 미기억 장소 탐험, 중복 방문, 자동 위임 재시도는 수행하지 않습니다.
- 명확히 폐기물로 확인되는 쓰레기·포장지만 처리 후보로 삼고, 컵·병·개인 소지품·위험물·액체처럼 모호한 항목은 이동/위임하지 않고 사용자 확인을 요청합니다. 로컬 집기/배치는 메모리에 `cleanup_disposal_target: true`와 비추정 3D `target_pose`가 지정된 허용 쓰레기통 장소에만 연결하며, 집기마다 `place`를 요구합니다. 동료 위임은 연결 및 매니퓰레이션 능력을 확인한 한 대에 대한 단발 요청입니다.
- CLOiD는 `manipulation_enabled=false`를 유지합니다. 관찰/위임 시도 후 승인된 `scan`(ID 22) 또는 `task ready pose`(ID 128) 중 하나를 상태 표시로 사용할 수 있습니다. 실제 조작 모션 `wipe_1`(ID 59)은 표시용 allowlist에서 제외하며, 표시 모션으로 정리 완료를 주장하지 않습니다.
- `tidy_home` 목적지/안전 정책, CLOiD allowlist, System 1 스킬 카탈로그·툴 케이스, 런타임 가이드를 갱신했습니다. 정리 workflow/위임 회귀 및 System 1 테스트 37건이 통과했고, ROS 의존 `test_skills_guide.py` 1건은 `rclpy` 부재로 건너뛰었습니다. 변경 파일 Ruff 검사와 카탈로그 일치 검증도 통과했습니다. colcon build는 `/opt/ros/jazzy`의 `ament_package` Python 모듈 부재로 실패해 ROS 통합 검증을 완료하지 못했습니다.

## 2026-10-08 — 자율 순찰 정리 작업의 동료 위임

- `autonomous_act` 기본 patrol 모드가 "집안 정리해줘" 요청에서 기억된 시맨틱 맵/RAG 장소를 순찰·관찰하고 정리 대상을 처리하도록 skill 설명과 시스템 프롬프트를 갱신했습니다.
- 정리 작업은 집기·배치 스킬이 있으면 로컬 에이전트가 직접 판단·실행합니다. 집기 능력이 없으면 현재 연결 상태와 조작 능력이 확인된 피어 한 대에만 단발 요청을 보냅니다. 같은 ROS 네트워크는 `delegate_task`, gRPC는 `call_peer_robot` 경로를 사용합니다.
- 제자리 관찰 모드에서도 검증된 정리 위임만 허용합니다. 적합한 동료가 없으면 관찰 결과를 보고하고, 요청 timeout/실패 후 자동 재요청하지 않습니다. 지속 대화형 `autonomous_cooperate`는 시작하지 않습니다.
- `test_autonomous_cleanup_delegation.py`의 위임 정책 테스트 11건과 변경 Python 파일의 Ruff 검사를 통과했습니다. ROS 2 환경이 없어 workspace build/ROS 통합 검증은 실행하지 못했습니다.

## 2026-10-08 — 폴백 답변·단계 요약의 이미지 base64 유입 차단

- **증상**: 실기에서 "카메라 이미지 보내고 분석해줘"를 실행하자 TaskDecomposer 2단계 LLM 요청이 2,672,002 토큰(한도 922,000)으로
  거부되어(`context_length_exceeded`) 작업이 중단됐다.
- **원인**: `capture_camera_image`(`capture_map`, `get_map_visual`도 같음) 결과의 `image_base64`가 결정론적 폴백 답변
  (`planner._compose_result_answer` → `answer.render_result_data`)에 그대로 풀려 들어갔다. TaskDecomposer는 이 단계 메시지를 길이
  제한 없이 다음 단계 "[이전 단계 요약]"에 넣었다. 같은 폴백 답변이 단일 명령의 최종 답변으로도 쓰여 사용자 메시지에도 섞일 수 있었다.
- **조치**:
  - `answer.flatten_to_text`: 키 이름에 `base64`가 포함된 항목(중첩·대소문자 무관)을 건너뛴다. 기준은 `utils._omit_base64_data`와 같다.
  - `task_planner._clip_step_message`: 이전 단계 요약의 단계 메시지를 `_STEP_RESULT_SUMMARY_CHARS`(800자)로 자른다.
- **검증**: 신규 회귀 테스트 6건(`test_result_binary_omission.py` 5, `test_task_planner.py` 1)은 수정 전 5건 실패, 수정 후 통과했다.
  `robo_claw_agent` 전체(로컬)는 548 passed이며, 실패·수집 오류 목록은 수정 전과 같은 ROS 의존 항목이다.
- **범위 밖**: 같은 로그에서 1단계 LLM이 3단계 스킬(`analyze_scene`)까지 미리 실행했고, 요약 라운드가 답변 대신 스킬 계획을 반환했다.

## 2026-10-08 — System 1 needs_motion 가드 (동작 요청 오응답 차단)

- **배경**: 툴 단위 실서버 평가에서 Laya가 "손 흔드는 모션 해줘", "손목 롤 조인트를 0.5 라디안으로 움직여"를
  `list_cloid_motions`(read)로 직접 실행했다. 동작 요청에 모션 목록만 답하는 오응답이다.
- **조치 (`agent_node/system1_router.py`)**:
  - 후보 스킬이 있을 때 `needs_motion`(noul, "이동하거나 몸·팔·손·머리를 움직이는 동작을 요청했는가?") 질문을 함께 보낸다.
  - `needs_motion` ≥ 0.5(`needs_motion`)이면 읽기 전용 스킬을 직접 실행하지 않고 LLM으로 넘긴다(`route.hint.blocked_by`).
    기억된 장소로의 `navigate_to`는 동작이 정상이므로 막지 않는다.
  - 인사 고정 응답은 별도 기준 `needs_motion_smalltalk`(0.9)를 쓴다. 실측에서 Laya가 평범한 인사("안녕" 0.65, "안녕하세요
    반가워요" 0.84)에도 높은 값을 주고, 제스처 인사("손 흔들어 인사해" 0.93, "고개 숙여 인사해" 0.96)에는 더 높은 값을 줬다.
    0.5를 공통으로 쓰면 "안녕"이 LLM으로 넘어가는 회귀가 생겨 분리했다.
  - 답이 없으면(다른 provider, 후보 스킬 없음) 차단하지 않는다.
- **테스트**: `test_system1_router.py`에 가드 테스트 8건(실측 값 회귀 포함), `tool_cases.jsonl`에 제스처 명령 3건을 추가했다.
  System 1 단위 테스트 81건 통과.
- **실서버 재측정** (`http://192.168.50.212:8000`, readonly):
  - 툴·복합 133건: Laya correct 119 / escalated 14 / **wrong 0**(가드 전 2) / 복합 명령 직접 실행 0. 규칙 라우터 correct 112 /
    direct_ok 5 / wrong 1.
  - 시드 32건: Laya correct 17 / wrong 0(가드 전과 같음). 라이브 테스트 14건 통과. 지연 p50 98ms.
- **남은 과제**: 0.9 기준은 시드 측정 몇 건에서 정한 값으로 여유가 크지 않다(평범한 인사 최대 0.84, 제스처 인사 최소 0.93).
  그림자 기록으로 실제 인사 명령의 분포를 확인해 조정한다. AI Config Server 웹 설정의 임계값 기본값도 새 키를 포함하도록
  맞춰야 한다.

## 2026-10-08 — System 1 툴 단위·복합 명령 테스트

- **조치**:
  - `scripts/system1_skill_catalog.py`: 스킬 클래스를 AST로 정적 분석해 `validation/system1/skill_catalog.json`(스킬 100개,
    공개 95개, 카테고리 14개)을 만든다. `--check`로 소스와의 일치를 검사한다.
  - `validation/system1/tool_cases.jsonl`: 모든 공개 스킬마다 1개 이상의 명령(인자는 `params`)과 인사·질문, 총 110건.
  - `validation/system1/compound_cases.jsonl`: 복합 명령 20건과 기대 스킬 순서.
  - `scripts/system1_tool_eval.py`: robo-claw와 같은 라우터 코드로 경로를 판정한다. 맞는 스킬·인자의 직접 실행은 `direct_ok`로
    구분하고, 복합 명령 직접 실행 수를 센다. 카테고리 → 스킬 2단계 툴 식별과 복합 명령 인식(multi_step, 가드 적중)도 평가한다.
  - `validation/system1/test_laya_tools_live.py`(라이브 3건), `src/robo_claw_agent/tests/test_system1_tool_cases.py`(오프라인
    8건: 카탈로그 최신 여부, 모든 공개 스킬 케이스 존재, 케이스 스킬 유효성, 직접 실행 후보, 규칙 라우터 복합 명령 비실행 등).
  - `run_laya_tests.sh`에 3단계(툴·복합 평가)를 추가하고 `docs/SYSTEM1_LAYA_DOCKER.md` 4.1절을 갱신했다.
- **실서버 결과** (`http://192.168.50.212:8000`, readonly, 130건 = 툴 110 + 복합 20):
  - 라이브 테스트 14건 통과(기존 11 + 툴 3).
  - 라우터: Laya correct 114 / escalated 14 / **wrong 2** / error 0, 복합 명령 직접 실행 0, 지연 p50 94.5ms·p95 116.2ms.
    규칙 라우터 correct 109 / direct_ok 5 / escalated 15 / wrong 1.
  - Laya 오실행 2건: "손목 롤 조인트를 0.5 라디안으로 움직여", "손 흔드는 모션 해줘"를 둘 다 `list_cloid_motions`(read)로 직접
    실행했다. 동작 요청에 목록만 답하는 오응답이다(물리 동작은 없음).
  - 규칙 라우터 오실행 1건: "비전 피드백으로 정면 컵을 집어"를 `adaptive_pick_object`로 직접 실행했다(`vla_pick_front_object` 기대).
  - 툴 식별(103건): 카테고리 48.5%, 스킬 24.3%, 정답 카테고리가 주어졌을 때 스킬 52.4%. 주요 혼동: navigation→autonomous,
    manipulation→autonomous, cooperation→butler, info→communication. 직접 실행 범위를 동작 스킬로 넓힐 수준은 아니다.
  - 복합 명령 20건: Laya가 multi_step으로 분류한 비율 5%. 그러나 robo-claw 복합 명령 가드가 20건 모두 모델 호출 전에 잡아
    LLM으로 보낸다.

## 2026-10-08 — Laya 단독 검증 환경과 테스트 케이스

- **조치**:
  - `scripts/system1_eval.py`: 인증 서버를 지원한다. `--api-key`, `--env-file`(dotenv의 `SYSTEM1_API_KEY`/`LAYA_API_KEY`,
    `SYSTEM1_ENDPOINT`/`LAYA_ENDPOINT`)을 추가했고, endpoint는 `LAYA_ENDPOINT`도 인식한다. 키 값은 출력하지 않고 출처만 표시한다.
  - `validation/system1/test_laya_live.py`: robo-claw 없이 실제 Laya 서버를 검증하는 라이브 테스트 11건(연결, 인증 401,
    choice/noul 스키마, 한국어 → multilingual, robo-claw 질문 세트, 선택지 상한 413, warm 지연 p95, 질문 단위 정확도, 라우터
    오실행률). 엔드포인트가 없으면 전체 skip한다.
  - `validation/system1/laya_cases.jsonl`: 질문 단위 정답 33건(intent 27, skill 13, ambiguous 6 판정).
  - `validation/system1/run_laya_tests.sh`: 라이브 테스트 + 규칙/Laya 비교 평가를 한 번에 실행하고 JSON 리포트를 남긴다.
  - `docs/SYSTEM1_LAYA_DOCKER.md` 4.1절에 사용법을 추가했다.
- **검증**: `test_system1_eval_script.py`에 dotenv 파싱, 키 우선순위, "키는 Bearer로 보내고 출력하지 않음" 테스트 3건을 추가했다
  (System 1 관련 단위 테스트 60건 통과). 가짜 Laya 서버로 라이브 테스트 11건 통과를 확인했다.
- **실서버 결과** (`http://192.168.50.212:8000`, 2026-10-08, robo-claw 질문 세트 readonly):
  - 서버: `device=cuda`, multilingual 체크포인트, 인증 정상(키 없음/틀린 키 401), 라이브 테스트 11건 통과
  - 지연(네트워크 포함, warm): p50 98.6ms, p95 128.2ms → `SYSTEM1_TIMEOUT_MS` 약 200ms 이상 권장
  - 질문 단위 정확도: intent 66.7%(18/27), skill 84.6%(11/13), ambiguous 66.7%(4/6)
  - 라우터(기본 임계값): correct 17 / escalated 15 / wrong 0 / error 0. 규칙 라우터(correct 18)와 비슷하다. 조회 명령의 intent
    confidence가 0.04~0.57로 낮아(`single_skill` 기준 0.85) 대부분 LLM으로 넘어가고, 인사 2건은 0.86~0.87로 기준(0.90)에
    조금 못 미친다. 오실행은 없었다.
  - 주요 오답: 조회 명령을 `question`/`smalltalk`로 분류, `get_status`↔`rag_status` 혼동("상태"), 일부 복합 명령을 `single_skill`로
    분류(robo-claw는 복합 명령 가드로 모델 호출 전에 LLM으로 보냄), "그거 좀 해줘"를 모호하지 않다고 판단.

## 2026-10-08 — Laya Jetson GPU 이미지: torch 인덱스와 베이스 이미지 정리

- **조치 (`docker/laya/Dockerfile`)**:
  - 베이스 이미지에 `python3`/`pip`이 없으면 apt로 설치하는 단계를 추가했다(`l4t-jetpack`, `nvidia/cuda` 베이스 대응).
  - torch 버전을 고정하는 빌드 인자 `LAYA_TORCH_SPEC`(기본 `torch>=2.0`, 예: `torch==2.8.0`)을 추가했다. 루트 `Dockerfile`의
    `INSTALL_LAYA` 경로에도 같은 인자를 전달한다.
  - 헤더 주석에 CPU, x86 GPU, JetPack 6, JetPack 7 빌드 예시를 넣었다.
- **조치 (`docker/laya/install_laya.sh`)**: 인덱스 주석에 Jetson AI Lab 인덱스(`jp6/cu126` 등, `sbsa/cu130`)와 `--index-url` 전용
  사용 이유를 추가했다.
- **문서 (`docs/SYSTEM1_LAYA_DOCKER.md`)**: 2.1절 확인 명령을 정리했다. 2.3절에 L4T → JetPack → CUDA → Python → torch 인덱스 →
  베이스 이미지 대응표를 추가했다(JetPack 6.x: `https://pypi.jetson-ai-lab.io/jp6/cu126`, cp310 / JetPack 7: `.../sbsa/cu130`,
  cp312 / JetPack 6.0: 대응 인덱스 없음). JetPack 6/7별 빌드 명령, GPU 확인 절차, 관련 문제 해결 항목, 참고 링크를 추가했다.
  예전 주소 `pypi.jetson-ai-lab.dev`는 쓸 수 없음을 명시했다.
- **확인**: 인덱스 목록과 torch 휠(`jp6/cu126`: 2.8.0~2.11.0 cp310, `sbsa/cu130`: 2.9.0~2.11.0 cp312)은 2026-10-08에
  인덱스 페이지에서 확인했다.
- **미검증**: 이미지 빌드와 Jetson에서의 GPU 추론은 실행하지 못했다. 베이스 이미지 태그(`l4t-jetpack` r36.4, JetPack 7용
  CUDA 13 이미지)는 NGC 카탈로그에서 호스트에 맞게 골라야 한다.

## 2026-10-07 — 자율 순찰의 기억 장소 우선 및 제자리 관찰

- **순찰 정책**: `autonomous_act`의 순찰 루프에서 frontier 탐험과 새 웨이포인트 생성을 제거했습니다. 시맨틱 맵과 RAG에 기억된 위치 및 기존 저장 지점만 후보로 사용하며, 이동 실패 장소는 60초 동안 재시도하지 않습니다. 기존 `explore` 스킬은 독립 기능으로 유지합니다.
- **목적지 부재 처리**: 후보가 없으면 임의 이동 goal을 보내지 않고 `scan_room`으로 한 번 제자리 관찰한 뒤 장면을 분석·기록합니다. 새 목적지가 나타나면 다음 목적지 부재 구간에서 다시 관찰할 수 있으며, 취소 요청은 스캔 중에도 확인합니다.
- **LLM 행동 제한**: 백그라운드 순찰/탐험 스킬의 중첩 실행을 차단하고, 자율 이동은 기억된 위치를 대상으로 하는 `navigate_to`로 제한합니다. 같은 장면 이벤트와 명시적 no-op의 반복 실행을 억제합니다.
- **호환성 및 문서**: 기존 `autonomous_act` 스키마의 맵/탐험 관련 입력은 하위 호환성을 위해 남기고 deprecated 처리했습니다. 프롬프트와 `docs/SKILLS.md`를 갱신했습니다.
- **검증**: `robo_claw_agent` colcon 빌드, 관련 회귀 테스트 101건, 전체 `task unit-test -- --strict-markers` 987건, 변경 파일 Ruff, 카탈로그/프롬프트/의존성 검사를 통과했습니다. 검증 중 오래된 테스트 기대값 2건을 현재 스킬/프롬프트 정의에 맞췄습니다. `py_validation_bundle`의 직접 pytest 경로는 ROS `launch_testing` hook이 별도 `test_agent_node.py`를 수집해 실패했으며, ROS 환경 runner를 통한 전체 단위 테스트는 통과했습니다. 전체 `task lint`는 변경 범위 밖 파일의 Ruff 진단 13건으로 실패했습니다.

## 2026-10-06 — Laya 서버 Docker 실행 가이드

- **조치**: `docs/SYSTEM1_LAYA_DOCKER.md`를 추가했다. Laya를 별도 컨테이너로 실행하는 절차를 배치별로 정리했다.
  - 같은 호스트(AGX Orin): CPU로 동작 확인 → `l4t-jetpack` 베이스 + Jetson torch로 GPU 전환, `--cpus`/`--cpu-shares`로
    주행·모션 제어 보호, `127.0.0.1` 바인딩
  - 다른 호스트(엣지 서버, 다른 Jetson): `LAYA_HOST=0.0.0.0`, `LAYA_API_KEY`/`SYSTEM1_API_KEY` 인증, 방화벽, 무선 구간
    지연·단절, 평문 HTTP 보안(TLS reverse proxy), 여러 로봇 공유
  - robo-claw 설정값, 연결·속도 확인, AGX Orin 예상 지연(추정), 문제 해결
- **정정**: robo-claw 컨테이너 내장 방식은 베이스 이미지(`ros:humble-ros-base`)에 CUDA/cuDNN이 없어 JetPack 6(AGX Orin)에서 CPU로만
  동작한다. `docs/SYSTEM1_FAST_ROUTER.md` 3장에 이 제약과 새 가이드 링크를 추가했다.
- **남은 과제**: `l4t-jetpack` 베이스에는 pip가 없을 수 있어 `docker/laya/Dockerfile`에 `python3-pip` 설치 단계가 필요할 수
  있다. `scripts/system1_eval.py`는 `SYSTEM1_API_KEY`를 보내지 않아 인증을 켠 서버는 그대로 측정할 수 없다. 둘 다 아직
  수정하지 않았다.

## 2026-10-06 — Laya 서버 배치: 엣지 서버 / Thor 내장(GPU) / CPU (브랜치 `jev-laya`)

- **배경**: robo-claw 이미지에는 Laya가 없어 `SYSTEM1_ENDPOINT=http://localhost:8000`이 `Connection refused`로 실패했다
  (요청은 규칙 라우터로 대체되어 동작에는 문제 없음). 주행·팔/손 모션을 하는 Thor 로봇에서 GPU로 돌리거나, 엣지 서버로
  옮길 수 있도록 같은 설정 체계로 배치를 고를 수 있게 했다.
- **설치 공용화**: `docker/laya/install_laya.sh`를 추가했다. torch를 지정한 인덱스(`LAYA_TORCH_INDEX_URL`, 기본 CPU)에서 먼저
  설치해 CPU/CUDA를 고르고, 이어서 `laya[serve]==0.3.28`을 설치한다. 선택적으로 모델을 미리 받는다(`LAYA_PREFETCH_REPOS`).
- **엣지 서버**: 단독 이미지 `docker/laya/Dockerfile`과 GPU compose 예시 `docker/laya/compose.edge.yaml`을 추가했다.
  `LAYA_API_KEY`(Bearer)와 robo-claw `SYSTEM1_API_KEY`로 인증한다.
- **Thor 내장**:
  - 루트 `Dockerfile`에 빌드 인자 `INSTALL_LAYA`(기본 `false`), `LAYA_TORCH_INDEX_URL`, `LAYA_PREFETCH_REPOS`를 추가했다.
    `numpy<2` 고정을 유지한 채 설치한다. `task docker-build-native`에 같은 인자를 전달한다.
  - `robo_claw_agent/system1_local_server.py`: `SYSTEM1_LOCAL_SERVER=true`일 때 launch가 실행하는 감시 프로세스다.
    `SYSTEM1_LOCAL_DEVICE=auto`는 CUDA가 있으면 GPU, 없으면 CPU로 실행한다. 제어 루프 보호를 위해 nice 10, 스레드 2,
    multilingual 체크포인트 1개, `127.0.0.1` 바인딩을 기본으로 한다. 비정상 종료 시 최대 5회 재시작한다. Laya가 설치되지
    않은 이미지면 경고만 남긴다. CUDA 확인은 짧은 자식 프로세스로 해 감시 프로세스에 torch가 상주하지 않는다.
  - `robo_claw_bringup/launch/_system1_launch.py`: 위 프로세스를 `robo_claw.launch.py`에 추가한다.
  - `System1Config`: 내장 서버면 `SYSTEM1_ENDPOINT`가 비어 있어도 `http://127.0.0.1:<SYSTEM1_LOCAL_PORT>`로 접속한다.
    기동 health check는 모델 로딩을 기다린다(`SYSTEM1_HEALTH_WAIT_SEC`, 내장 서버 기본 120초). 대기 중 실패는 circuit
    breaker에 세지 않는다.
  - `scripts/run_robo_claw_docker.sh`: `--gpu`(`RC_DOCKER_GPU`)로 nvidia 런타임이 있으면 `--runtime nvidia`, 없으면
    `--gpus all`을 붙인다. `--hf-cache`(`RC_HF_CACHE_DIR`)로 모델 캐시를 보존한다.
- **API 호환성**: `laya` 0.3.28 소스(`laya/serve.py`, `laya/agent.py`)로 확인했다. 질문 스키마(choice `criteria` dict, noul
  `instructions`), 응답 키(`choice`/`confidence`/`noul`), Bearer 인증이 robo-claw 클라이언트와 일치한다. `LAYA_DEVICE`는
  선호값이라 GPU를 쓰지 못하면 Laya가 CPU로 실행한다.
- **문서**: `docs/SYSTEM1_FAST_ROUTER.md` 3장을 배치 방식별 절차(엣지/Thor 내장/CPU, 주행·모션 로봇 고려, 모델 캐시·폐쇄망)로
  다시 썼다. 내장 서버 환경변수와 문제 해결 항목을 추가하고, AI Config Server 웹 설정(System 1 섹션)으로 전달되는
  경로를 반영했다. README·`.env.example`·설계 문서도 같은 내용으로 고쳤다.
- **검증**: 신규 `tests/test_system1_local_server.py` 16건과 `test_system1_router.py`의 내장 서버·health 대기 테스트 8건을
  포함해 System 1 관련 62건 통과. `tests/test_system1_launch.py`는 ROS `launch` 패키지가 없는 로컬에서 skip이며, launch
  헬퍼는 stub으로 별도 확인했다. `check_docker_deps.py` 통과, 셸 스크립트 `bash -n` 통과. `robo_claw_agent` 전체(로컬, ROS
  미설치)는 514 passed이며 실패 16건·수집 오류 10건은 변경 전 HEAD와 목록이 같은 ROS 의존 항목이다.
- **미검증**: Docker 이미지 빌드, Thor CUDA torch 설치와 GPU 추론, 실제 모델 응답은 검증하지 못했다. 작업 환경의 네트워크
  정책이 `download.pytorch.org`와 `huggingface.co`를 차단했고 Docker 데몬에도 접근할 수 없었다. `./rclaw launch --docker`의
  GPU 옵션과 AI Config Server의 `SYSTEM1_LOCAL_*` 필드는 별도 작업이 필요하다.

## 2026-10-06 — System 1 Fast Router 사용 가이드 (브랜치 `jev-laya`)

- **조치**: `docs/SYSTEM1_FAST_ROUTER.md`를 추가했다. Laya 서버 실행·확인, 필수/선택 `SYSTEM1_*` 환경변수 표, 단계별 `.env`
  블록(그림자 → readonly → navigation → 롤백), 실행 방식별 환경변수 전달 방법, 적용 전 평가, 로그 확인, 문제 해결을 정리했다.
- **정정**: 2026-10-02 README 절의 "`.env` 또는 AI Config Server의 `.env`에 넣고 `./rclaw run`으로 재기동"은 사실과 달랐다.
  - `./rclaw run`/`sim`은 저장소 `.env`를 launch 인자 구성에만 쓰고 프로세스 환경변수로 넘기지 않는다(`cmd/run.go`의
    `env := os.Environ()`).
  - `./rclaw launch`의 캐시 `.env`는 동기화 때마다 서버가 다시 생성하며, AI Config Server(`handler/config_files.go`)는
    고정 필드만 출력해 `SYSTEM1_*`를 내려주지 않는다.
  - `./rclaw launch --docker`는 캐시 `.env`와 DISPLAY/TZ/ROS_DOMAIN_ID만 컨테이너에 전달한다.
  - `.env`가 그대로 전달되는 경로는 `scripts/run_robo_claw_docker.sh`(및 워크스페이스 `run_robo_claw_docker.sh`)의
    `--env-file`뿐이다. 나머지는 셸 `export`가 필요하다.
  README 절을 요약과 가이드 링크로 줄이고, `.env.example` 주석과 설계 문서의 "설정 주입" 항목을 같은 내용으로 고쳤다.
- **LangSmith 문서 정정**: 같은 이유로 `./rclaw run`은 `.env`의 `LANGSMITH_*`도 전달하지 않는다. `tracing.py` docstring,
  `docs/LANGSMITH_INTEGRATION.md`("`./rclaw run`이 `.env`를 읽어 환경변수로 전달"), `.env.example` 주석을 실행 방식별 전달
  경로(`./rclaw launch` = 서버 프로필, Docker 스크립트 = `.env`, `./rclaw run` = 셸 `export`)로 고쳤다. `./rclaw launch --docker`는
  서버 프로필의 네 항목만 전달해 `LANGSMITH_TRACING_SAMPLING_RATE` 등은 Docker 스크립트의 `.env`로 지정해야 함을 명시했다.
- **남은 과제**: `./rclaw run`의 `.env` 전달과 AI Config Server의 `SYSTEM1_*` 필드는 코드 변경이 필요하다.

## 2026-10-02 — System 1 Fast Router(Laya) 도입 (브랜치 `jev-laya`)

설계: [`docs/SYSTEM1_FAST_ROUTER_DESIGN.md`](docs/SYSTEM1_FAST_ROUTER_DESIGN.md). LLM 호출 전 사전 라우팅을
규칙(RuleRouter)과 Laya System 1 모델 중 **하나만** 쓰도록 배타 선택하고, 성능이 나쁘면 규칙으로 롤백한다.

### Step 1 — 설계 문서 작성

- **배경**: 약한 로컬 LLM의 오라우팅을 정규식으로 교정하는 규칙이 계속 늘어났다. TypeSafe AI Jev(System One
  모델)를 검토했으나 유료 billing이 필요해 보류하고, Apache 2.0 오픈 웨이트 모델 Laya(`convaiinnovations/laya`)를
  자체 호스팅하는 방향으로 정했다.
- **조치**: 기존 규칙을 그룹 A(LLM 전 사전 라우팅: `check_direct_skill`, `_SIMPLE_QUERY_PATTERNS`)와
  그룹 B/B'(LLM 출력 교정·가드: `_force_navigation_if_misrouted`, `_route_location_query`, `_extract_save_place`,
  `nav_safety` 등)로 나눴다. 그룹 A만 Laya와 배타적으로 교체하고 그룹 B/B'는 항상 유지한다.

### Step 2 — 사전 라우팅 규칙을 RuleRouter로 분리 (동작 변화 없음)

- **조치**: `agent_node/fast_router.py`를 추가했다. 라우팅 결과 타입 `RouteDecision`(`direct_skill` /
  `simple_reply` / `llm`)과 `RuleRouter`를 정의하고, `ExecutionMixin._execute_task_inner`에 인라인으로 있던
  그룹 A 규칙(복합 명령 선점 방지, `check_direct_skill`, `_SIMPLE_QUERY_PATTERNS`)을 `RuleRouter`로 옮겼다.
- **실행 경로**: `execution.py`는 `self._router`(없으면 `RuleRouter`)의 결정만 소비한다. 라우팅 결과는
  LangSmith metadata(`route.kind`, `route.source`, `route.fallback` 등)로 기록한다.
- **유지**: 그룹 B/B'(planner의 출력 교정·가드)는 변경하지 않았다.
- **검증**: 신규 `tests/test_fast_router.py` 5건을 포함해 관련 테스트 47 passed / 1 skipped
  (`test_execution_routing.py`는 rclpy가 없는 로컬 환경에서 skip — ROS 2 환경에서 재확인 필요). Ruff 통과.

### Step 5 — Laya 사전 라우터 구현 (배타 선택 + 장애 롤백 + 그림자 기록)

> 설계 문서의 Step 3(PoC), Step 4(fine-tune)는 Laya 서버/GPU가 필요해 구현 코드(Step 5)를 먼저 넣었다.

- **조치**: `agent_node/system1_router.py`를 추가했다.
  - `SystemOneClient`: `POST {SYSTEM1_ENDPOINT}/v1/systemone` 호출(표준 라이브러리 `urllib`, 신규 의존성 없음). Laya와
    Jev가 같은 스키마라 endpoint만 바꾸면 provider를 교체할 수 있다.
  - `SystemOneRouter`: `intent`(choice), `ambiguous`(noul), `skill`(choice), `target_place`(choice)를 한 번에 질의한다.
    확신이 낮거나 모호하면 항상 System 2로 넘긴다. 복합 명령은 모델을 호출하지 않는다.
  - `SelectedRouter` / `build_router`: `SYSTEM1_ROUTER=rule|laya` 중 하나만 판단한다(배타). Laya가 timeout, HTTP 오류,
    circuit open이면 해당 요청만 RuleRouter로 대체하고 `route.fallback=true`를 기록한다.
  - `SYSTEM1_SHADOW=true`: 선택되지 않은 라우터를 백그라운드 스레드로 실행해 로그와 `SYSTEM1_SHADOW_LOG`(JSONL)에만 기록한다.
  - `CircuitBreaker`: 연속 3회 실패 시 30초 동안 Laya 호출을 막고(half-open 재시도), 기동 시 health check를 수행한다.
- **범위**: `SYSTEM1_SCOPE=readonly`(인자 없는 read 스킬) / `navigation`(+ 기억된 장소로 `navigate_to`). Laya는 숫자·자유
  텍스트 인자를 추출할 수 없어 `move_relative` 같은 규칙 지름길은 Laya 모드에서 System 2가 처리한다.
- **로그**: 라우터 구성 결과(`System1 router: router=... shadow=... scope=...`), 설정 오류, health check 실패를 ROS 노드
  로거로 출력한다. ROS 노드에서는 Python 모듈 로거의 INFO가 출력되지 않기 때문이다.
- **설정**: `.env.example`에 `SYSTEM1_*` 항목을 추가했다. `rclaw config-effective`가 `SYSTEM1_API_KEY`를 마스킹하도록 했다.
  기본값 `SYSTEM1_ROUTER=rule`이므로 설정하지 않으면 기존 동작과 같다.
- **검증**: 신규 `tests/test_system1_router.py` 28건(설정 파싱, 배타 선택, 장애 대체, 그림자 기록, circuit breaker, 로컬
  HTTP 서버 왕복) 통과. `robo_claw_agent` 전체 테스트(로컬, ROS 미설치)는 467 passed / 54 skipped이며, 실패 14건과
  수집 오류 10건은 변경 전과 목록이 동일한 ROS 의존 항목이다. Go 툴체인이 없는 환경이라 `effective.go` 변경은 빌드
  확인을 하지 못했다.

### Step 3 — Laya PoC 평가 도구와 시드 데이터셋

- **조치**: `scripts/system1_eval.py`를 추가했다. 같은 케이스 셋으로 RuleRouter와 Laya를 각각(또는 `--router both`로
  함께) 돌린다. ROS 2 없이 실행되며 결과를 correct / escalated(System 2로 넘긴 안전한 놓침) / wrong(오실행)으로
  집계하고 p50/p95 지연을 낸다.
- **데이터**: `validation/system1/router_cases.jsonl`(시드 32건: 인사, 상태/위치/시간 조회, 이동, 복합, 질문, 저장, 모호,
  조작)과 `validation/system1/router_eval_context.json`(평가용 스킬·장소 목록). `expected_navigation`으로
  `SYSTEM1_SCOPE=navigation`의 기대값을 따로 둔다.
- **규칙 기준선**(readonly scope): 32건 중 correct 18 / escalated 14 / wrong 0. 인사 변형("안녕하세요 반가워요")과 조회
  명령("배터리 얼마나 남았어?") 14건이 규칙에 걸리지 않고 LLM으로 넘어간다. 이 14건이 Laya로 줄일 수 있는 대상이다.
- **미실행**: 실제 Laya(`laya-serve`) 측정은 GPU/모델 다운로드가 필요해 이 브랜치에서는 실행하지 않았다. 서버를 띄운 뒤
  `--router both --endpoint ...`로 측정한다.
- **검증**: `tests/test_system1_eval_script.py` 2건(규칙 기준선 오실행 0, Laya 미기동 시 크래시 없이 error 집계) 통과.

### README — System 1 Fast Router 사용법

- **조치**: `README.md`에 "System 1 Fast Router (Laya, 선택)" 절을 추가했다. Laya 서버 실행과 확인, 적용 전 평가
  (`scripts/system1_eval.py`), 단계별 적용(그림자 → readonly → navigation → 롤백)의 `.env` 예시, 설정 항목 표,
  기동/장애/그림자 로그 확인 방법, Laya 모드에서 꺼지는 규칙 지름길을 정리했다.
- **문서 표**: "상세 가이드" 표에 `docs/SYSTEM1_FAST_ROUTER_DESIGN.md`를 추가하고, 주요 특징에 항목을 추가했다.
- **남은 단계**: Step 1(LangSmith 기준선 — 403 해결 필요), Step 4(fine-tune), Step 6~8(운영 중 그림자 → 전환 → 확대)은
  Laya 서버와 운영 데이터가 필요해 이 브랜치에서 수행하지 않았다.

## 2026-10-02 — LangSmith API 키 마스킹 우선순위 보정

- **환경변수 병합**: 원격 `.env` artifact에 유효한 `LANGSMITH_API_KEY`가 있으면 JSON 설정의 값을 덮어쓰지 않습니다. JSON 응답의 마스킹 값(`********`)은 런타임 키로 주입하지 않으며, artifact에 키가 없을 때만 유효한 JSON 키를 fallback으로 사용합니다.
- **회귀 테스트**: artifact 키 보존, 마스킹 값 제외, JSON 키 fallback을 검증합니다.

## 2026-10-02 — LangSmith workspace ID 런타임 설정

- **설정 배포**: 공유 runtime contract v2.3.0에 `LANGSMITH_WORKSPACE_ID`를 등록하고, AI Config Server 프로필 입력란 및 `.env` 생성에 연결했다.
- **로컬 런치**: 서버 API/cache에서 workspace ID를 받아 local launch 환경에 주입하고, `.env.example` 및 LangSmith 통합 가이드를 갱신했다.
- **검증**: contract 호환성 검사와 contract/서버/CLI 설정 회귀 테스트를 추가했다.

## 2026-09-22 — Robo-Claw Maestro FleetControl outbound connector

- **연결**: `MAESTRO_IP`, `ROBOT_PORT`, `ROBOT_ID` 기반 outbound FleetControl client를 `robo_claw_grpc` 실행 경로에 추가했다. `MAESTRO_IP`가 없으면 기존 동작을 유지한다.
- **등록/상태**: session, heartbeat, battery/pose/health telemetry와 `site_id`, `map_id`, `map_version`, `ROBOT_MAP_FRAME_ID`를 registration/telemetry로 전달한다.
- **Capability**: Robot의 `SKILLS.md`를 구조화 manifest로 변환하고 read/motion/dangerous 위험도를 registration 단계에서 Maestro와 교환한다.
- **명령/안전**: Task, Skill, Snapshot, EmergencyStop 명령을 기존 ROS client에 연결하고 `complete`, `stop`, `finish_atomic` disconnect 정책을 지원한다.
- **중복 방지**: SQLite command journal에 idempotency key와 결과를 저장해 process 재시작 후 중복 실행을 차단하고 reconnect 시 미전송 결과를 replay한다.
- **보안**: 개발 LAN용 insecure 연결과 운영용 TLS/mTLS client 인증을 모두 지원한다.
- **검증**: connector 단위/실제 loopback gRPC 통합 테스트 6건 및 Maestro backend 85건 통과. 실제 Robot 읽기 전용 인수 테스트는 다음 단계다.

## 2026-09-22 — LangSmith 상세 실행 그래프 계측

- **조치**: Task root, runtime operation, plan parser, navigation safety, SkillManager, policy/precondition/schema와 skill attempt를 parent-child trace로 계측하고 Robot ID/trace ID correlation을 추가했다.
- **보안**: credential, token, image/base64, binary 및 대용량 payload를 LangSmith 전송 전 복사본에서 redaction한다.
- **비활성 호환성**: `LANGSMITH_TRACING=false`이면 SDK run/client를 만들지 않고 기존 sync/async 함수, 반환 객체와 예외를 그대로 유지한다.
- **검증**: tracing 비활성 반환값·예외 보존과 redaction 테스트를 포함한 관련 테스트 35건 통과, Ruff 검사 통과.

## 2026-09-23 — CLOiD 휴머노이드 로봇 기본 프로필 추가

- **배경**: CLOiD(CLOi-D) 휴머노이드 실기(`CLOI-Robostar-027`, `cloid-nvidia-thor` 모델,
  `ROBOT_TYPE=hmc_v2`)에 RoboClaw 를 붙이려면 `robot_config:=cloid` 로 선택할 로봇 프로필이
  필요했다. 기존 프로필(stretch3/former/butler)은 토픽·센서·제어 경로가 CLOiD 와 달라
  그대로 쓸 수 없었다.
- **실측 조사**: 로봇에 SSH 로 접속해 `cloi status`/`cloi logs` 로 서비스 구성을 확인하고,
  tofu 컨테이너에서 ROS graph 를 직접 조회했다.
  - 토픽/타입: `/cmd_vel`(diff_drive_controller 는 `geometry_msgs/TwistStamped` 구독),
    `/odom`, `/battery_state`, `/chest_imu_broadcaster/imu`, `/lidar_points_bounded`,
    `/rgb_cam_*/image_raw/compressed`, `/camera_front|camera_rear/.../depth/image_rect_raw`,
    `/map`, `/robot_pose`. `/scan` 은 구독자만 있고 발행자가 없다.
  - URDF/TF: `tofu` 컨테이너의 `robot_state_publisher` 파라미터에서 `hmc_v2_hand` URDF 를
    추출해 조인트 이름·limit 을 확인했다. TF 체인은 `map -> lio_odom -> base_link` 이고
    헤드 RGB 카메라의 optical frame 은 TF 트리에 없다.
  - action/service: Nav2 `navigate_to_pose`/`spin` 은 있고, AMCL 관련
    `/amcl_pose`/`/reinitialize_global_localization` 은 없다.
- **조치**:
  - `src/robo_claw_bringup/config/cloid_config.yaml` 추가 — core 는 `imu`
    (`/chest_imu_broadcaster/imu`)와 raw Image 를 발행하는 전면 D435 depth 스트림만
    activity 추적 센서로 등록하고, agent 는 카메라를 compressed 헤드 RGB
    (`/rgb_cam_head_front_left/image_raw/compressed`)로 지정하며 `manipulation_enabled=false` 로
    기동한다.
  - `src/robo_claw_bringup/config/ROBOT_LIMITS.cloid.json` 추가 — 주행 한계와 함께
    URDF limit 을 그대로 옮긴 팔·waist·neck·hand 조인트 raw(rad) 하드 한계를 넣고 조작은
    비활성으로 둔다.
  - `src/robo_claw_bringup/config/SKILLS.cloid.md` 추가 — CLOiD 특유의 제약(조작 백엔드
    미구현, LaserScan 없음, AMCL 없음, compressed 전용 카메라)과 주행·정지 규칙을 런타임
    가이드로 주입한다.
  - `robo_claw.launch.py` 의 `robot_config` 설명을 `cloid` 포함으로 갱신했다.
  - 센서 이름에 `camera` 가 들어가면 launch 의 `_resolve_camera_topic` 이 그 토픽을 agent
    카메라로 선택하므로, raw depth 센서는 link 이름(`front_d435`)으로 등록해 agent 카메라
    override 를 피했다. 이 동작은 테스트로 고정했다.
- **검증**: `task unit-test` **906 passed / 2 deselected**, 신규
  `src/robo_claw_bringup/tests/test_cloid_robot_config.py` 9건 통과,
  `uv run ruff check src/robo_claw_bringup/` 및 `ruff format --check` 통과,
  `python scripts/check_prompt_tone.py` 한도 10/10 유지, `task contract-check` 통과.
- **범위**: `src/robo_claw_bringup/{config,launch,tests}`, `docs/CLOiD_GUIDE.md`,
  `docs/CONFIGURATION_GUIDE.md`, `docs/DOCKER_GUIDE.md`. CLOiD 실기 검증(실제 기동 및 스킬
  동작)은 아직 하지 않았고, 아래 한계는 후속 스킬 개발 과제로 남는다.
  - `/cmd_vel` 이 `TwistStamped` 라 직접 cmd_vel 제어(Twist)가 적용되지 않는다.
  - 2D LaserScan 이 없어 라이다 기반 장애물 스킬과 health 의 lidar 항목이 비어 있다.
  - AMCL 이 없어 `self_localize` 를 쓸 수 없다.
  - 팔/hand 제어 백엔드가 없어 조작 계열 스킬이 차단 상태다.

## 2026-09-17 — gRPC peer 인증 토큰 전파 누락 및 채팅앱 인증 에러 오안내 수정

- **증상**: 서로 다른 로봇에서 `GRPC_PEER_TOKEN`(또는 `GRPC_PEER_TOKENS_JSON`)을 설정하면 수신 로그에
  `[gRPC] Unauthorized message rejected`가 반복되고, 상대 로봇에서는 협동 메시지 회신이
  `협동 메시지 인증 실패`로 처리되어 메시지 전달이 실패로 보고됐다. 또한 채팅앱(robo_claw_talk 등)에서
  일반 사용자 메시지를 보냈을 때도 토큰 미일치 시 `"협동 메시지 인증 실패"`로 응답해, 일반 채팅이 협동로봇
  로직으로 처리되고 있다는 오해를 유발했다.
- **원인**:
  - `client_node._process_received_message`가 보내는 회신(`sender_id=robot`), `broadcast_to_peers`의
    `SendCommand`, envelope가 없는 `call_peer_robot` 메시지는 `metadata[auth_token]`이 없어 서버에서 거부됐다.
  - 서버 `ChatStream`이 `_is_authorized(req, None)`으로 호출해 스트림 호출 metadata
    (`x-robo-claw-peer-token`/`x-robo-claw-peer-id`)를 보지 않았다.
  - `grpc_peer_tokens_json`(피어별 토큰)에서는 `sender_id` 조회만 사용해, `sender_id=robot`인 회신이나
    `sender_id=user`인 채팅앱은 유효한 토큰을 보내도 바인딩 대상을 찾지 못했다.
  - `ChatStream` 및 `SendCommand`에서 인증 실패 회신 문구가 `"협동 메시지 인증 실패"`로 하드코딩되어 있었다.
  - `robo_claw.launch.py`에서 `client_node`로 `grpc_peer_token` 및 `grpc_peer_tokens_json` 파라미터가 누락되어 있었다.
- **조치**:
  - `client_node`에 `_authorized_peer_message()`를 추가해 토큰이 설정된 로봇의 **모든 송신 메시지**에
    `auth_token`을 싣고, `ChatStream`/`SendCommand`/`UploadFile` 호출 metadata로도 토큰과 피어 id를 보낸다.
  - `client_node`에 `grpc_peer_token`, `grpc_peer_tokens_json` ROS 2 파라미터를 선언하고 `robo_claw.launch.py`에서 바인딩했다.
  - 서버는 `ChatStream`에서 호출 context를 전달하고, `_is_authorized`가 메시지 metadata와 호출 metadata를
    모두 확인하며 피어별 토큰 맵은 `x-robo-claw-peer-id`로 보조 조회한다.
  - `_auth_binding`에서 공통 토큰이 없더라도 비-피어 발신자(`user`, `robo_talk` 등)가 등록된 유효 토큰 중 하나를 제시하면 승인하도록 개선했다.
  - 인증 거부 시 메시지 `type`에 따라 분기하여, 협동 메시지(`peer_cooperation`)일 때만 `"협동 메시지 인증 실패"`를 반환하고, 일반 채팅 메시지는 `"gRPC 메시지 인증 실패 (인증 토큰 누락 또는 불일치)"`와 `error_code="AUTH_FAILED"` 메타데이터를 반환한다.
- **검증**: `test_grpc_server.py`에 스트림 토큰 인증, 피어별 토큰 보조 조회, 채팅앱 토큰 승인, 에러 문구 구분 검증 등 24건 통과,
  `test_client_node.py`에 토큰 전파 20건 통과, `test_launch_parameter_value.py` 6건 통과.
  `uv run ruff check src/robo_claw_channel` 통과.
- **범위**: `src/robo_claw_bringup/launch/robo_claw.launch.py`, `src/robo_claw_channel/robo_claw_channel/{client_node,grpc_server}.py`,
  관련 테스트 및 `docs/PEER_COLLABORATION.md`. 상대 로봇 미기동/방화벽/IP 불일치로 인한 접속 불가는 환경 문제로 남는다.

## 2026-09-17 — 정보성 스킬 결과 요약 답변 및 최종 답변 JSON 노출 차단

- **원인 1(답변 누락)**: `run_llm_planning_loop` 이 스킬 체인 성공 직후 마지막 스킬의 `message` 로 종료해, `ros_command`(message 가 `"실행 완료"`)처럼 실제 결과가 `result_data` 에만 있는 스킬은 조회 결과가 사용자에게 전달되지 않았다(`"수신 가능한 토픽 목록 보여줘"` → `"실행 완료"`). `execute_skill_chain` 이 넣는 실행 결과 요약 메시지는 성공 경로에서 소비되지 않는 죽은 코드였다.
- **원인 2(JSON 노출)**: `parse_llm_response` 가 알 수 없는 키만 가진 JSON을 `response` 로 승격해 원문 JSON이 최종 답변이 됐고, `response` 가 객체면 파이썬 repr 로 노출됐다. 또한 `result_msg = plan.reason` 으로 내부 전략 필드가 사용자 답변이 됐다.
- **조치**:
  - `BaseSkill.answer_mode`(`action` 기본 / `informational`) 신설. 결과 데이터를 보여줘야 하는 정보성 스킬 34개(신규 `list_topics` 포함)에 `informational` 을 선언했다.
  - 정보성 체인 성공 시에만 결과 요약 라운드(상한 1회)를 실행해 LLM이 `result_data` 근거로 최종 답변을 합성한다. 물리 동작/백그라운드 스킬은 기존 즉시 종료를 유지해 두 번째 물리 동작 계획 위험을 피하고, 요약 라운드에서 스킬 재호출은 실행하지 않고 결정론적 폴백으로 종료한다.
  - `reason` 을 사용자 답변에서 제거하고 로깅 전용으로 강등했다.
  - `answer.py` 신설: `sanitize_final_answer`(JSON envelope 해제, 구조체 평탄화, think 블록/코드펜스 제거, 계획 envelope 차단)와 `render_result_data`. `ExecuteTask.Result.result_message` 경계(HTTP/gRPC/ROS action/메신저 공통)에 적용했다.
  - 파서 계약 수정: 미지 JSON은 `parse_failed` 로 표시해 형식 교정 재시도 대상에 넣고 `response` 에는 사람이 읽는 텍스트만 담으며, `response` 객체는 평탄화한다.
  - `list_topics` 스킬 신설(`risk_level=read`, `answer_mode=informational`): rclpy 그래프에서 토픽/메시지 타입을 조회해 사람이 읽는 목록으로 반환하고, 숨김 토픽 제외와 빈 그래프 재탐색을 지원한다.
  - 프롬프트: 조회·목록 요청은 결과 데이터를 근거로 자세히 정리하고 JSON을 답변으로 출력하지 않도록 지시를 추가하고, `reason` 이 내부용임을 명시하고, `ros_command` 허용 범위를 실제 계약(읽기 전용 조회만)으로 정정하고 `list_topics` 라우팅을 추가했다.
- **검증**: 신규 테스트 5개 파일(`test_final_answer_sanitize`, `test_final_answer_boundary`, `test_readonly_answer_synthesis`, `test_answer_mode_metadata`, `test_list_topics_skill`)을 추가하고 기존 파싱 테스트 4건을 갱신했다. `task unit-test`, `task lint-skills`, `uv run ruff check`(변경 파일), `python scripts/check_prompt_tone.py`(10/10 유지)를 통과했다.
- **범위**: `execution.py`/`planner.py`/`skill_manager.py`/`utils.py`/`prompts.py`/`skills/system_skill/{ros,__init__}.py`, 스킬 33개 파일에 `answer_mode` 1행 추가, `docs/SKILLS.md`. 저장소에 이미 존재하던 mypy/ruff 부채와 실행 환경의 analyzer stale 캐시는 이 변경에서 건드리지 않았다.

## 2026-09-14 — contract 생성 산출물 포맷터 drift 차단

- **원인**: `scripts/generated_runtime_env.sh`가 자동 포맷터(shfmt)에 의해 2-space로 재작성되면서 `rclaw contract check`가 아티팩트 drift를 보고했다. 생성기(`RenderShellMapping`)와 저장소 shell 표준은 4-space이고, 포맷터는 `.editorconfig`가 없으면 파일에서 들여쓰기를 추정해 `shfmt -i 2`를 적용하므로 매 턴 drift가 재발했다.
- **조치**: 프로젝트 `.pi-lens.json`에 생성 산출물 `ignore` 패턴을 추가했다(`scripts/generated_runtime_env.sh`, `config-schema/generated/**`). pi-lens의 format/autofix 파이프라인 진입이 차단되어 생성 파일이 정본(generator 출력)을 유지한다.
- **검증**: pi-lens `latency.log`의 파이프라인 단계로 확인했다. 제외 전에는 생성 파일 수정 시 `format`/`autofix`/`deferred_format_queued`가 기록되고 `agent_end`에서 `formatter=shfmt, changed=true`가 남았으나, 제외 후에는 `tool_result_received`만 기록되고 파이프라인 단계가 남지 않는다. `./rclaw contract check` 통과, `git diff` 없음.
- **범위**: generator가 소유한 Python/Go 산출물은 각각 ruff-clean·`format.Source` 출력이라 포맷터에 대해 안정적이므로 제외 대상에서 뺐다.

---

## 2026-09-11 — messenger 포트 문서 정정 및 외부 채팅 접속 절차 정리

- **`PEER_COLLABORATION.md` 포트 표기 정정**: §1 `.env` 예시와 `GRPC_TARGET_PEERS_JSON` 예시의 messenger 포트를 50051에서 50052로 통일했다. 50051은 `robo_claw_grpc`(RosGrpc 텔레메트리) 전용 포트이므로 채팅 메신저 포트와 혼동하지 않도록 명시했다.
- **peer token 바인딩 동작 문서화**: `GRPC_PEER_TOKEN` 설정 시 messenger 서버가 `0.0.0.0`으로 바인딩되어 다른 PC/로봇에서도 채팅에 접속 가능하고, 모든 클라이언트가 인증 토큰을 보내야 함을 명시했다(기존 보안 기본값: 토큰 없으면 루프백 전용).

---

## 마일스톤 요약

| 기간            | 주제                                                                                  |
| --------------- | ------------------------------------------------------------------------------------- |
| 2026-02         | 초기 구현 — 에이전트·LLM 브릿지·ROS 메시지·맵/시스템/비전 스킬                        |
| 2026-03 ~ 04    | 스킬·시뮬레이션 고도화, Docker 도입, MCP 어댑터                                       |
| 2026-05         | gRPC 서비스/`robo_claw_grpc` 패키지, 에이전트 모듈 구조 개편, Ollama                  |
| 2026-06         | `robo_claw_cli`(Go) 도입, 스킬 자가학습, 로봇 제어 안정성(v0.2.0)                     |
| 2026-07         | Stretch3 매니퓰레이션, gRPC 피어 협업, Taskfile, 태스크 큐, 복합 명령 분해, LangSmith |
| 2026-08 중하순  | 스킬 입력 스키마 계약, 안전성·자율협동 강화                                           |
| 2026-08-03 ~ 14 | RAG 위치 지식 신뢰성 개선 (→ 부록 상세 노트)                                          |
| 2026-09         | 런타임 설정 contract 체계, `rclaw` CLI 재구조화, `rc.sh` 제거                         |

---

## 2026-09-11 — 스크립트/유틸 디렉터리 통합 및 도구 문서 정리

- **`utility/` 제거 → `scripts/` 단일 통합**: 역할이 겹치던 저장소 루트 운영/개발 보조 스크립트를 한 곳으로 합쳤다. `count_prompt_tokens.py`, `show_ai_config.py`, `reset_memory.sh`, `reset_robot_state.sh`, `reset_robot_state_server_db.sh`를 `scripts/`로 이동하고, 기존 `Taskfile`·Go CLI·문서가 참조하던 `scripts/` 경로는 그대로 두어 파급을 최소화했다. 생성 파일 `scripts/generated_runtime_env.sh`는 contract 소유 대상이라 이동하지 않았다.
- **유틸 readme를 `docs/`로 이관(§12 준수)**: `count_prompt_tokens-readme.md` → `docs/PROMPT_TOKEN_COUNT.md`, `show-ai-config-readme.md` → `docs/AI_CONFIG_VIEWER.md`, `reset_robot_state-readme.md` → `docs/RESET_ROBOT_STATE.md`, `reset_robot_state_server_db-readme.md` → `docs/RESET_ROBOT_STATE_SERVER_DB.md`. UPPER_SNAKE 명명, 한글 제목·~합니다체 적용, README 상세 가이드 표에 등록.
- **참조 동기화**: `docs/`·검증 도구(`validation/talk/robo_talk.py`, `validation/talk/README.md`)·`scripts/reset_robot_state_server_db.sh` 주석의 `utility/` 경로를 `scripts/`로 갱신.
- **`rclaw reset-robot` 커맨드 신설**: 초기화 bash 스크립트를 단일 CLI 입구로 노출(스크립트가 진실 소스 — 로직 이중화 없이 실행만 위임).

- **`rclaw config` 커맨드 신설**: 플랫폼별 기본 설정 폴더(`~/.config/robo_claw_cli/config.yaml`, macOS `~/Library/Application Support/...`, Windows `%AppData%\\...`, `ROBO_CLAW_CLI_CONFIG_DIR` 오버라이드)에 로컬 설정을 저장하고 `init`/`show`/`path`/`raw`/`set`/`edit` 서브커맨드로 생성·확인·변경. 로드 우선순위는 실행 위치 → 실행파일 디렉토리 → 플랫폼 기본 폴더 → `ROBO_CLAW_CLI_*` 환경변수(최우선).
- **CLI 설정 파일 보안 정리**: `robo_claw_cli/config.yaml`(device_token 포함)을 저장소 추적·히스토리에서 제거하고 gitignore 처리, 예시는 `robo_claw_cli/config.example.yaml`로 관리. 실기기 토큰은 환경변수 주입을 권장.
- **런타임 설정 contract 체계 도입**: canonical runtime registry → Go/Dart/launch/shell generated contract 생성, vendored contract lock 검증, 구현 coverage 강제, `task contract-check` 정립. 계약 소스를 공통 저장소(`rcf-config-contract`) Release artifact로 고정(v2.0.1).
- **보안 강화**: 인증 없는 messenger loopback 바인딩, insecure config server HTTP 명시 요구, gRPC `bind_host` 설정 위치 정리.
- **CLI 정비**: `rclaw` 서브커맨드 구조화 + contract 기능 통합, public contract 다운로드, CLI 메시지 한국어 전환.
- **빌드 체계**: Taskfile 기반 빌드/테스트 체계 도입, former0045/former0047 실행 스크립트 분리, legacy docker 스크립트 제거, CLOi 가이드 및 gRPC 포트 설정.
- **`rc.sh` 제거**: 모든 기능이 `task`(빌드/테스트)와 `./rclaw`(기동/런타임 제어)로 이전된 순수 위임 래퍼였으므로 삭제하고 저장소 전체 참조를 정리. `.env` 로딩은 `rclaw run/sim`이 직접 수행.
- 그리퍼 비전 및 로봇 프로필 설정 추가, 원격 스킬 정책/자율 목표 안전성 강화.
- **문서 체계 정비**: `docs/` 파일명 UPPER_SNAKE 통일(http_api→HTTP_API 등 7건, 코드 주석 참조 동기화), behavior-tree 문서를 현재 소스 기준으로 갱신(ProcessPeerMessages·파라미터·blackboard 키), DOCKER 빌드 가이드를 `task docker-*` 태스크 기준으로 재작성, LangSmith/Messenger/README 가이드 최신화. 변경 이록·설계안·AI 세션 노트 문서(rag-improvements, SKILL_AUDIT, STRETCH_AI_PICKUP_COMPARISON, semantic-memory-dedup, changenote, API 치트시트 등)는 삭제하고 상세는 `CHANGE_LOG` 부록으로 일원화. 프롬프트 예시의 미존재 스킬명 수정(capture_image→capture_camera_image).
- **문서 통합·문체 통일·작성 규칙**: AUTONOMOUS_BEHAVIOR → behavior-tree 흡수(고아 문서 제거), ROBOT_SOUL + ROBOT_SAFETY_CONFIG → `ROBOT_CONFIG.md` 통합, Docker 실행 + 빌드 → `DOCKER_GUIDE.md` 통합. CLOi 가이드 한국어 번역, 전체 문서 ~합니다체 통일(문체 혼용 제거). `AGENTS.md`에 문서 작성 규칙(§12: 종류 정책/명명/문체/생성·삭제 절차/링크 검증) 신설.

## 2026-08-20 ~ 09-07 — 스킬 스키마 계약·안전성 강화·자율협동 고도화

- **스킬 입력 스키마 계약 전면 도입** (08-20): 전 스킬 JSON 스키마 선언 → LLM 파라미터 검증·오류 재계획, precondition/물리 부작용 충돌·배타 제어 리소스 검증, 백그라운드 스킬 메타데이터 분류.
- **검증 리포트 투명성**: `robo_talk`이 실행 코드 commit(호스트 체크아웃 vs 이미지)·AI Config(LLM/RAG 파라미터)를 리포트에 강제 출력 — 환경 차이에 의한 오진 방지.
- **MCP**: `streamable_http` 전송 지원, MCPManager 강화.
- **자율협동**: 자율협동 스킬 + Behavior Tree 통합, gRPC 피어 인증, 원격 작업 안전 정책, 피어 메시지 자동 참여, RAG 기반 장소 순회, 다중 로봇 `agent_id` 지원.
- **안전성 리팩토링** (08-24~25): 매니퓰레이션 limits/trajectory 취소·복합 시퀀스 단계별 복구, 내비게이션 goal lifecycle 레지스트리/safety gate·직접 회전 취소, 센서 타임스탬프 freshness, 행동트리 안전 정책/peer 타임아웃 전파, 파일·스크립트 경로 탈출 방지/중앙 비상 정지 래치, 한국어 대상어 → COCO 클래스 정규화, IK 범위 밖 접근 이동.
- **비전**: 오픈어휘 VLM 폴백 (08-28), 객체 인식 Tier1/2 개선 — CLAHE/bbox 검증/temporal 필터 (08-12).
- **09-01~07**: 생성 protobuf 소스 제외 + 이미지 빌드 시 생성, 배터리 체크 유연화, Public/Internal 스킬 분리, 컴팩트 스킬 schema 프롬프트, 스킬 실행 결과 표준화, 전체 스킬 카탈로그 문서화, Stretch 주행 전 팔 stow 검증 강화.

## 2026-08-03 ~ 08-14 — RAG 위치 지식 신뢰성 개선

위치 지식의 자기 오염 제거·좌표↔이름 양방향 조회·사이트 일반화, 검증 자동화 도구, 도커 배포 식별성. **상세는 부록 참조.**

- 저장 표준화(`location_name/x/y/type=location`)와 오염 제거(조회성 스킬 비학습, dedup), `identify_location`(좌표→이름)·`get_location`(이름→좌표) 스킬 신설/통합.
- 위치질의 결정론적 라우팅 강제 + 규칙이 LLM 개체명 추출을 덮어쓰던 문제 정정(규칙은 폴백으로만 동작).
- Qdrant point ID를 UUIDv7로 전환(시간순 정렬), `list_entries` 스캔 비용/무손실 수정, `result_json` 전달 경로 복구.
- 배포 문제 진단: 실기 6건 실패의 진짜 원인은 이미지 낙후가 아니라 **호스트 소스 bind mount + `git pull` 누락**, `robo_talk` 배포 식별성으로 확증.
- 실기 검증: gemma4:31b **17/17**, gemma4:e4b **17/17**(212.8s) — 결정론적 경로로 모델 성능 의존성 제거.

## 2026-08-01 ~ 08-02 — 파지 보조·쿼리 차단

- 헤드 카메라 보조 파지 + LLM 응답 파싱 개선.
- 대화형 쿼리 사전 차단 및 스킬 분류 리팩토링.

## 2026-07-15 ~ 07-30 — 플래닝·gRPC 서비스·관측성·보안

- **태스크 큐 도입** 및 자율 행동 모드 고도화, 전체 코드 품질 개선(린트 경고 정리) (07-15).
- **복합 명령 자동 분해**(Task Decomposition) 도입 (07-23).
- **LangSmith 트레이싱 통합** (07-27).
- **LLM 플래닝/파싱 강화** (07-24~29): 플래닝 개선·스킬 실행 재시도, 응답 형식 가이드/재시도, 스킬 호출 정규화, Ollama think 모드 JSON 포맷 제한, 내비게이션 목적지 보존.
- **gRPC 서비스 확장** (07-29): `ExecuteTask` 서비스, 범용 스킬 실행 서비스, 초기 위치 설정 스킬, `get_datetime` 스킬, 시맨틱 메모리 정리 도구, 컨테이너 타임존.
- **보안**: gRPC 명령 주입 취약점 수정 (07-29), HTTP 요청 리팩토링·인증 에러 처리 (07-22).
- BaseSkill `call_service` 신설(4개 스킬 마이그레이션), goal 알림 템플릿, 제자리 회전 cmd_vel 폴백, 상대 이동 stow 보장, ONNX Runtime 설치 자동화 (07-22).

## 2026-07-01 ~ 07-14 — Stretch3 매니퓰레이션·피어 협업·빌드 전환

- **Stretch3 백엔드** (07-03~10): 내비게이션/속도 제어 통합, 그리퍼 카메라·주행 안전 정책, 파지/배치 정렬 강화, 매니퓰레이션 시퀀스 스킬 세분화.
- **비전·지각**: depth 카메라 3D 포인트 계산, 객체 감지 좌표계 map 프레임 통일 + TF 변환, 헤드 카메라 회전 파라미터/depth3d, 비전 노드 기본 활성화·추론 최적화.
- **동료 로봇 gRPC 피어 협업** 및 자율 순찰 고도화 (07-10).
- **빌드 시스템을 Makefile → Taskfile로 전환** (07-12), 맵 이미지화 이동불가 영역 대비 + VLM 좌표 검증.
- **코드 중복 제거·모듈 분리** (07-01): `_ros_sync`/`stretch_kinematics`/`sensor_health`/`skill_result_msg`/`geo_utils`(agent), `ros_future_utils`/`param_helpers`(channel), `proto_converters`(grpc), `_common_launch_args`(66/60 launch 인자 중앙화) — `node.py` 501→347 라인.

## 2026-06 — CLI 도입·스킬 자가학습·로봇 제어 안정성 (v0.2.0)

- **`robo_claw_cli`(Go) 도입** (06-02~17): 시나리오 기반 실기 테스터, 커스텀 시나리오/리포팅, Go 모듈 + 생성 gRPC proto.
- **스킬 자가학습 3단계** (06-21): 실행 경험 RAG 수집 → 경험 기반 교훈 추출 → 교훈 시스템 프롬프트 자가 주입(+ .env/launch/CLI 연결).
- **회전 안정화·좌표 프레임 통일** (06-23): map 프레임 위치 보고, 4방향 위치 파악, 이동가능 장소 탐색 스킬, annotate 오류 수정.
- **로봇 제어 안정성 개선** (06-24): `ExecuteSkill` 예외 처리/timeout 실제 구현, **ROBOT_LIMITS 하드 강제**(거리/각도/금지구역/조인트), 공통 스킬 정책(`/skill`·`/task`·gRPC·메신저 allow/block), LLM `validate_config`/`healthcheck`/`llm_fail_fast`, `strict_config`, conftest ROS skip, Docker 선택적 장치 마운트.
- **코드 품질**: ruff 규칙 정립(F401 16건 등), pytest 마커(`ros2`/`qdrant`/`mcp`) 도입, `# type: ignore` 86→44개, lazy 로깅 전환.
- 벡터 저장소/내비게이션 `face_direction`·orientation 지원 (06-26), butler config/Docker (06-29), Ollama think 모드 소형 모델 적용 (06-30).

## 2026-05 — gRPC 서비스·에이전트 구조 개편·운영 기반

- **gRPC 로봇 제어/상태 서비스 구현** + `robo_claw_grpc` 패키지 (05-16~18).
- **에이전트 모듈 구조 리팩토링** (05-14): skills/memory/manipulation runtime 패키지화, 가상 장애물 스킬 + Nav2 obstacle layer, 자율 행동 반응형 내비게이션 노드.
- Ollama 엔드포인트·영속 클라이언트 (05-12/19), `LogObservationSkill`.
- **SKILLS.md 시스템 프롬프트 추가**, 운영 한계/안전 가이드 통합, 에이전트 전용 작업 공간 경로 (05-22).
- butler 스킬·설정 (05-21), 통합 에이전트 작업 공간 + 매니퓰레이터 노드, former 설정 (05-28).

## 2026-03 ~ 04 — 스킬 확장·시뮬레이션·Docker 도입

- **Docker 도입** (04-09): `Dockerfile` + `run_robo_claw_docker.sh`, 시뮬레이션/브링업·CycloneDDS/nav2 파라미터 정비.
- 비전 스킬 마킹 개선, 맵/비전 스킬 고도화, 내비게이션 목적지 별칭 처리.
- **MCP 어댑터 + 옵저버빌리티**, 매니퓰레이션 런타임 통합 (04-29), CI·문서·채널/코어 통합 (04-30).
- Go 메신저 클라이언트 제거 — 채널을 Python으로 일원화 (04-16).

## 2026-02 — 초기 구현

- 에이전트, LLM 브릿지, ROS 메시지/서비스/액션, 핵심 시스템 컴포넌트 초기 구현 (02-24).
- 맵/시스템/비전 스킬 + 관련 설정·테스트 코드 (02-24).

---

## 부록 — 상세 노트: RAG 위치 지식 개선 (2026-08-03 ~ 2026-08-14)

주제: RAG 위치 지식 신뢰성 개선(자기 오염 제거·좌표↔이름 양방향·사이트 일반화), 검증 자동화 도구, 도커 배포 식별성.

### 2026-08-03

- **검증 인프라 신설**: `validation/` 폴더 + First-Use 시나리오 테스트케이스 추가.

### 2026-08-04

- **RAG 위치 지식 개선 P1~P5 (1차)**
  - P1: 조회성 스킬(rag_search/rag_add/get_status 등)을 학습 에피소드로 저장 안 함 + 검색에서 `skill_episode` 제외.
  - P2: 위치를 `type=location`으로 구조화 저장 + 이름 조회 정규화(대소문자·공백 무관).
  - P3: 점수 동률 시 안정적 사실(위치)이 최신 관찰/로그에 밀리지 않도록 랭킹.
  - P4: 좌표→이름 역방향 조회 `identify_location` 스킬 신설.
  - P5: 위치 결과를 metadata 좌표로 자연어 요약 + 내부 스킬 로그 접두어 은닉.
- **로봇 없이 도는 회귀 테스트** `validation/rag_regression/`(pytest) + 실행 스크립트.
- **`robo_claw_cli launch --docker`** 에 `--image-tag` / `--pull` / `--use-grpc` 플래그 추가(자동 테스트 gRPC 연동, 옛 이미지 재사용 방지).
- 로봇 실행 스크립트 정리, 개선 문서(`docs/rag-improvements/CHANGES.md`, `CONFERENCE.md`) 작성.

### 2026-08-05

- **`SKILLS.former.md` 갱신**: "…로 이동해" → `navigate_to` 라우팅 지침, "현재 위치 이름" → `identify_location` 우선 지침.

### 2026-08-07

- **실기 결과 반영 수정**
  - `navigate_to`가 남기는 `navigated_coordinate` 로그를 위치 질의 검색에서 제외.
  - 자유형식 저장(키 `location`, 영어 값 등)도 시맨틱 맵에 동기화되도록 키 인식 확장.
  - 좌표→이름 **역방향 조회 폴백**(시맨틱 맵에 없으면 RAG 위치 항목 스캔, 텍스트의 `x=…,y=…`·이름 파싱).
  - **위치 저장 표준화**: 사이트/언어와 무관하게 `location_name/x/y/type=location`으로 정규화.
- **외부 호스트용 gRPC 테스트 클라이언트 `validation/talk/robo_talk.py`** 신설(시나리오 자동 실행 + 대화형). 로봇/설정서버 비의존.
- 자동 테스트 스크립트(`run_scenario_test.sh`), README/가이드 갱신.
- **도커 이미지 버전 배너**: 빌드 날짜·git 커밋·태그를 이미지에 구워 컨테이너 시작 로그에 표시(`/etc/robo_claw_version`). 빌드 스크립트가 자동 주입, 날짜는 로컬 시간 포맷.

### 2026-08-10

- **스킬 라우팅 개선 및 대화형 쿼리 처리** (`update` 브랜치 병합).
- **RAG 점수 프로브 `validation/talk/rag_score_probe.py`**: 에이전트와 동일 임베딩으로 Qdrant 점수 분포를 뽑아 `RAG Score Threshold`를 데이터 기반으로 산출.
- **위치 재저장 중복 제거(dedup)**: 같은 이름 위치를 다시 저장하면 이전 RAG 항목을 삭제(좌표 충돌·중복 누적 방지).
- 추가 오염 차단: `identify_location`을 비학습 스킬로, `skill_lesson`을 사용자 검색에서 제외.
- **메모리 완전 초기화 스크립트 `validation/reset_memory.sh`**: 로컬 미러 + 시맨틱 맵 + Qdrant 컬렉션을 함께 삭제(로컬 미러+reconcile로 삭제 데이터가 되살아나는 문제 대응).
- **RAG 하이퍼파라미터/임베더 검토**: `num_predict` 상향(512→1024+), 임베더 8B→경량 다운사이즈, RAG `Score Threshold≈0.6`·`Top-K=4` 권장(프로브 데이터 기반).
- **도커 버전 배너 날짜 포맷**을 로컬 시간(`date +'%Y-%m-%d %H:%M:%S %Z'`)으로 통일. `changenote.md` 신설.
- **병합 복구 (update ↔ main)**: `7fc5ef5` 병합이 어긋나게 합쳐 발생한 회귀 2건 해결.
  - `rag.py` 충돌 마커·유실(코드 274줄, `IdentifyLocationSkill` export, `import re/math`, `_SKILL_LOG_PREFIX`, P5 요약/sanitize, `location`/`place` 키) **복원**.
  - `types.LLMPlanResult`에 **`parse_failed` 필드 추가** — 파서가 넘기던 인자가 데이터클래스에 없어 **매 LLM 계획 파싱이 `TypeError`로 실패**(원시 `{"reasoning":…}` 노출·스킬 미실행·"저장 기능 없다"·타임아웃)하던 회귀의 근원. 로봇 종류 무관(Former·Stretch3 공통).
  - 검증: `test_llm_plan_parsing` 16개 전부 통과, 유닛 302 passed(ROS 제외), `rag_regression` 16 passed.
- **robo_talk 리포트 로그 강화**: 각 스텝의 응답 전문·`result_json`·지연시간(latency)·판정 사유를 기록하고, 리포트에 "상세 로그" 부록 추가(회귀 진단용).
- **⭐ 런타임 회귀 진짜 원인 규명·근본 수정 (프롬프트 조립 `.format` → `.replace`)**: 프롬프트 조립부 `assemble_static_prompt_base`가 `base.format(skill_list=...)`를 쓰는데, 프롬프트 본문의 리터럴 JSON 예시(`{"skill": ...}`)를 **치환 필드로 오인** → **매 LLM 계획 호출마다 `KeyError: '"skill"'`** → "해석 오류"로 모든 태스크 실패(원시 reasoning 노출·DEADLINE_EXCEEDED). 실기 `docker logs`의 `Failed to parse LLM response: '"skill"'`로 확증.
  - **수정**: `.format()` → `.replace("{skill_list}", ...)` 단순 토큰 치환으로 변경 → 기본 프롬프트든 **커스텀 프롬프트 파일이든** 어떤 중괄호가 있어도 안전(버그 계열 원천 차단). 예시 블록의 escape용 `{{`/`}}`는 원래 `{`/`}`로 환원.
  - (좌표 이동만 직접 라우팅으로 플래너를 우회해 동작하던 것.)
  - 정정 이력: 처음엔 `LLMPlanResult.parse_failed`(유닛 크래시)로, 이어 해당 예시 한 줄 escape로 접근했으나 불충분/부적절. 파일 기반 프롬프트까지 커버하려면 `.replace` 치환이 정답.
- **robo_talk AI Config env 자동 탐색**: `--env`를 추측(기본값 하드코딩)하던 것을 제거하고, 미지정 시 config 서버 `GET /api/v1/configs`에서 **`is_active=true` 설정을 찾아 실제 env를 자동 인식**(예: `0047_w2_2f`). robot+env 명시 시엔 정확 조회. 조회 실패 메시지도 명확화.
- **robo_talk 리포트 가독성/메타데이터 개선**: (1) 스텝별 지연 표기를 `(…ms)` → **`소요 N.Ns`** 로 명확화(요약표 컬럼도 "소요"), (2) 실행 **시작/종료 시각(초 포함) + 총 소요** 출력(콘솔·리포트), (3) 리포트 상단에 **AI Config 요약**(프로파일, LLM 모델·파라미터, 임베딩 모델·base_url, RAG collection/top_k/threshold)을 config 서버(`/api/v1/configs/active`)에서 조회해 출력(`--config-url/--robot/--env`, `--no-config`).
- **좌표 없는 위치 저장 보완 (약한 LLM 대응)**: gemma4:e4b 등 약한 모델이 `rag_add`에 위치 이름만 넣고 좌표를 빠뜨리는 경우(`{"location_name":"충전대"}` 좌표 없음) → `RAGAddSkill`이 **로봇 현재 pose(get_map_pose)로 x/y를 자동 보완**하고 `type=location` 태깅. "현재/그 위치를 X로 기억" 의도상 현재 좌표가 곧 그 장소 좌표. → 좌표 질의·역방향 조회가 모델 성능과 무관하게 동작. (실기 e4b: PASS 13→ 좌표 저장 이슈 4건 해소 기대)

### 2026-08-11

- **위치 저장 유실 근본 수정 (충전대 케이스, 실기 데이터로 규명)**: gemma4:e4b가 "현재 위치를 충전대로 기억"을 `{text:"현재 위치는 충전대입니다", metadata:{location_type:"Charging Station"}}`처럼 **이름키·좌표 없이** 저장 → `_location_name_from_metadata`가 `location_type` 키를 인식 못 해 **pose-보완·시맨틱 동기화가 모두 스킵**되어 충전대만 유실(거실·키친은 LLM이 좌표를 줘서 정상). 실기 시맨틱 맵/Qdrant 덤프로 확증(충전대 부재, 시맨틱 nav도 "충전대 못 찾음"→find_reachable_places 열화 폴백).
  - **수정1** `_location_name_from_text` 강화: 이름이 '위치' **뒤**에 오는 문형("현재 위치는 충전대입니다")도 추출(기존 '위치' 앞 문형 + 지시/부사어 '현재/이/그…' 오검출 제외). 8개 문형 검증.
  - **수정2** pose-보완 발동 조건 확장: 이름 출처를 표준 키 → **텍스트 문장** → 비표준 키(`location_type`/`category`)까지 넓혀, 어떤 저장 형태든 좌표 없으면 현재 pose로 보완 + `location_name`/`type=location` 태깅 → 시맨틱 동기화·양방향 조회 복구.
  - 회귀 테스트 +1(총 18): `test_location_save_nonstandard_key_and_text_name`.
  - 남은 tc4/tc12 실패는 **정방향 좌표질의를 역조회/상태 스킬로 보내는 LLM 라우팅**(약한 모델) — 저장은 정상화되어 rag_search 경로로는 답변 가능.
- **SKILLS 라우팅 지침 추가 (tc4/tc12 라우팅 대응)**
  - config 서버 `database/seeds/SKILLS.former.md`(roboclaw_config_server, 실제 운영 전문) 보완: 기존 가이드에 **누락돼 있던 `identify_location`(좌표→이름 역조회)·`rag_add`(위치 기억) 스킬 항목 추가**, `describe_surroundings`가 "여기가 어디야?"로 안내돼 `identify_location`과 충돌하던 것을 정리(주변 사물 파악 vs 기억된 장소명 판별 구분), `rag_search`를 "이름→좌표 정방향"으로 명확화. **"위치·장소 요청 라우팅" 표**(이동/기억/정방향 좌표질의/역방향 이름질의) 추가 + 행동지침 갱신. (시드는 DB 최초 시드에만 반영 → 활성 config는 아래 스크립트로 적용)
  - **활성 config 적용 스크립트** `validation/talk/apply_skills_guide.py` 신설: UpdateConfig가 전체 레코드 교체(GORM Save)이므로 현재 config를 GET → `skills_content`만 교체 → 통째로 PUT(마스킹 비밀값 `********`는 서버가 복원). `is_active` 자동 선택/`--env`/`--config-id`, `--dry-run`, 백업 저장 지원.
- **RAG 검색 품질 개선 (qwen3-embedding 비대칭 임베딩 + threshold/top_k 정정)**
  - **원인**: 임베더가 쿼리·문서를 동일하게(대칭) 임베딩 → Qwen3-Embedding(instruction-tuned)의 성능을 못 살려 점수가 0.5~~0.72로 압축, 정답/오답 마진이 얇음. 게다가 기본 `rag_score_threshold=0.7`이라 프로브의 실제 정답(0.54~~0.66)이 대거 잘려 검색이 빈손이 됨. (실기 프로브 `robo_claw_former_0047_w2_2f`로 확증; 컬렉션은 1024-dim/Cosine 정상)
  - **② 비대칭 임베딩**: `Embedder.embed_query()` 추가(base 기본=대칭 폴백), `OllamaBridge`가 `qwen3-embedding*` 모델일 때만 쿼리에 `Instruct: …\nQuery: …` 지시문 부착(문서는 원문 → **재인덱싱 불필요**). 검색 경로(`memory_manager/rag.py`)를 `embed_query`로 연결(임베더 더블 대비 getattr 폴백). options_json `embed_query_instruction`로 지시문 override 가능.
  - **① threshold/top_k**: 기본값 `rag_score_threshold 0.7→0.55`, `rag_top_k 2→5` (agent `params.py` + config 모델 gorm default). **활성 config는 API로 갱신 필요**(rag_score_threshold=0.55, rag_top_k=5).
  - **재측정 결과(비대칭 ON)**: 위치질의 정답이 전부 필터 후 1위로 상승, 오답(다른 위치 type=location ≤0.467)과 마진 0.06~0.17로 확대(이전 ~~0.01/역전). 정답 위치 점수 0.586~~0.722(실 "위치" 질의 ≥0.642) → 분리선 **0.55 최적**. qwen3-embedding:0.6b **유지로 충분**(4b 불필요).
  - 검증 도구: `rag_score_probe.py`에 `--query-instruction`/`--no-query-instruction` 추가(에이전트와 동일 지시문으로 재측정·A/B). 회귀 +1(총 19): `test_ollama_embed_query_asymmetric_instruction`.

- **위치질의 결정론적 라우팅(A) + 옛 무좌표 항목 정리(B)** — 실기 report-112047 + Qdrant 스냅샷 분석 반영
  - **분석**: 스냅샷(08:58, 수정 이전)은 거실/키친=location_name+좌표 정상, **충전대=`location_type`만(좌표 없음)** 확인. 현재 실기는 저장 정상(tc13 이름기반 이동 성공)이나 tc4/tc12/tc17 실패는 **e4b가 정방향 "좌표 알려줘"를 identify_location/get_status로 오라우팅하거나 실행 없이 서술만** 하는 문제(SKILLS 텍스트만으론 부족).
  - **A. planner 결정론적 라우팅**(`agent_node/planner.py` `_route_location_query`, 단일 스텝 한정): 정방향("<등록 장소> 위치/좌표…")→`rag_search(query=장소)` 강제, 역방향("여기 어디/현재 위치 이름/좌표로 이름 파악")→`identify_location` 실행 강제. 실제 프롬프트 10종 판정 검증.
  - **A2. `RAGSearchSkill`이 시맨틱 맵 좌표를 확정 반환**: 쿼리에 등록 장소명이 있으면 `get_object_location` 기반 좌표를 RAG 점수/오염과 무관하게 직접 답변(위치의도/장소명일 때만 개입, 아니면 일반 검색 폴백).
  - **B. dedup 강화**(`_dedup_prior_locations`): `type=location`+location_name뿐 아니라 `location_type`/`category`·텍스트에서 뽑은 이름까지 비교해 옛 무좌표 항목(예: `{location_type:"Charging Station"}`)도 제거. 로그 타입은 보존.
  - 회귀 +2(총 21): `test_rag_search_returns_semantic_map_coords`, `test_dedup_removes_stale_location_type_entry`. (planner는 `robo_claw_msgs` 의존으로 유닛 대신 정규식 독립검증)
  - 후속: 실기에서 `reset_memory.sh`로 08:58 잔재 제거 후 재검증 권장.
  - **정방향 라우팅 query 강제 보강**(report-130407 반영): A가 LLM이 이미 rag_search를 고르고 query가 비어있지 않으면 그대로 뒀는데, e4b가 query를 장소명 없이 재작성(예: "위치", 영어)하면 A2 시맨틱 단락도 RAG 검색도 실패("검색 결과가 없습니다"). → 정방향+등록 장소일 때 **query를 등록 장소명으로 항상 치환**하도록 수정. (tc4만 우연히 통과하고 tc3/7/10/11/12가 실패하던 비결정성 제거)

- **robo_talk AI Config 조회 디버깅·인증 지원**: `_get_json`이 실패를 조용히 삼켜 "조회 실패"만 뜨던 것을 개선. (1) 실제 사유(HTTP 상태·본문·네트워크 예외)를 `_LAST_CONFIG_ERROR`에 캡처해 헤더/`stderr`에 노출, (2) **Bearer 토큰 지원**(`--config-token`, 환경변수 `ROBOCLAW_CONFIG_TOKEN`/`ADMIN_TOKEN`/`DEVICE_TOKEN`) — config 서버가 AdminToken/DeviceToken을 설정했으면 API는 토큰 없이는 401. `/configs/active`=device·admin, `/configs`(자동탐색)=admin. (3) 감싸진 응답(`{"configs":[...]}`)·`is_active` 없음도 구분 처리.

- **Stretch3 로봇 설정 신설 (config 서버 시드)**: `roboclaw_config_server`에 Former 기준으로 **Stretch3(모바일 매니퓰레이터)** 프로파일 추가. 시드 프롬프트 파일 4종(`SKILLS/ROBOT/TROUBLESHOOTING.stretch3.md`, `ROBOT_LIMITS.stretch3.json`)을 Stretch3 특성(오른쪽 신축 팔·그리퍼·팬틸트 헤드, 이동 전 자동 stow·모드 전환, 조작 스킬 `adaptive_pick_object`/`pick_front_object`/`vla_*`/`place`/gripper 등)에 맞게 작성(위치·RAG 라우팅 섹션은 로봇 무관이라 공유). `db.go`에 stretch3 config·시나리오 시드 블록 추가(LLM=former 동일 gemma4:e4b, **RAG 활성** + qwen3-embedding:0.6b + Qdrant `robo_claw_stretch3`, top_k 5·threshold 0.55, 매니퓰레이션 시나리오 활성). 문서 갱신: config 서버 `README.md`/`README_EN.md`/`docs/*` 시드 열거에 stretch3 추가, robo-claw `README.md`에 stretch3 기동 안내. (시드는 빈 DB에서만 실행 → 기존 DB는 API/UI로 생성)

- **호스트용 로봇 초기화 스크립트 `utility/reset_robot_state.sh`**: 매 테스트 전 로봇에서 수동으로 하던 `rm -rf ~/.robo_claw/config_cache` + `rm -rf .../agent_workspace/memory`를 **호스트에서 SSH로 한 번에** 실행. `--dry-run`/`--restart`/`--robot`, 안전 가드(위험 경로 거부), 확인 프롬프트. readme: `utility/reset_robot_state-readme.md`. (Qdrant까지 지우는 깊은 초기화는 로봇의 `validation/reset_memory.sh`)

- **저장 오라우팅·정방향 근거 부족·참조 로깅 (실기 문제 1·2·3 대응)**
  - **문제1·2(저장이 검색으로)**: "그 위치를 거실로 저장해"가 rag_add가 아니라 rag_search로 라우팅돼 "검색 결과가 없습니다"로 실패(클라이언트/대화맥락 따라 비결정). → planner `_route_location_query`에 **저장 명령 결정론적 라우팅** 추가: "…<장소>로 기억/저장/등록" → `rag_add(location_name=<장소>)` 강제("그 위치"는 pose 보완이 현재 좌표로 채움 → 맥락 없이도 동작, robo_talk·GUI 동일 결과).
  - **문제3(근거 있는데 못 찾음)**: 키친이 `type=location`은 없고 `navigated_coordinate`("…(키친 (-5.15,-1.18))")만 있는데 rag_search가 이를 제외해 실패. → 정방향 조회(`_semantic_location_answer`)를 **벡터스토어까지 스캔**하도록 확장: 시맨틱맵 → `type=location` → `navigated_coordinate` 순 우선, 괄호 안 장소명(`_PAREN_NAME_RE`)도 인식. 시맨틱맵 desync(문제1의 다른 양상)에도 스토어의 `type=location`을 찾아 응답.
  - **참조 Qdrant 로깅(추가 요구사항)**: rag_search가 참조한 항목(id·score·type·근거·좌표)을 에이전트 로그(`[rag_search] … 참조 N건: id=… score=… type=…`)와 결과 `referenced` 필드에 남김. robo_talk 리포트가 result_json의 `referenced`를 **"참조 Qdrant 항목"** 라인으로 강조 출력.
  - 회귀 +2(총 23): navigated_coordinate 근거 조회, type=location desync 조회. 저장 라우팅 정규식 6종 독립 검증.

- **Qdrant 저장 목록을 시간순으로 (ID를 UUIDv7로)**: Qdrant는 **삽입 순서를 보존하지 않고** scroll/대시보드가 **point ID 순**으로 반환하는데, ID가 랜덤 `uuid4`라 컬렉션이 시간과 무관하게 뒤섞여 보였다(디버깅 난이도↑). → `vector_store/base.py`에 `new_entry_id()`(**UUIDv7**: 상위 48b Unix ms + 12b **단조 카운터** + 62b 랜덤) 추가하고 Qdrant·로컬 미러 양쪽 기본 ID 발급을 교체 → **ID 순서 = 시간 순서**가 되어 대시보드에서도 시간순으로 보인다. `list_entries()`는 두 스토어 모두 `_sort_entries_by_time()`으로 **시간순(오래된 것 → 최신)** 반환(레거시 uuid4 항목이 섞여 있어도 목록은 시간순).
  - 단조 카운터가 필요한 이유: 같은 밀리초에 여러 건 저장(파일 청크 적재 등) 시 랜덤 비트로 순서가 뒤집힘 → RFC 9562 권장 방식으로 `rand_a` 자리를 카운터로 사용. 시계 역행에도 단조성 유지, 스레드 안전(락).
  - 검색 랭킹에는 영향 없음(`_sort_by_score_and_recency` 그대로) — 가독성/디버깅 목적. **기존 데이터의 ID는 그대로**이므로 대시보드를 완전히 시간순으로 보려면 리셋 후 재수집 필요(`reset_memory.sh`).
  - 회귀 +1(총 24): UUIDv7 형식·정렬성 + `list_entries` 시간순. 스트레스: 5000건 동일-ms 생성 정렬 일치·중복 0, 8스레드 동시 생성 중복 0.

- **kitchen/키친**: LLM(gemma4:31b)이 음차어 "키친"을 "kitchen"으로 번역해 저장 → 라벨 언어 불일치(기능은 정상). 교차언어 임베딩 자체는 양호.
- **이름 기반 이동 산발적 오선택**: "거실로 이동해"를 가끔 조회로 처리 — 플래너/LLM 계층 이슈(RAG 아님).
- **권장 RAG 설정**: 비대칭 임베딩 적용 후 재측정 기준 **`Score Threshold = 0.55`, `Top-K = 5`** (코드 기본값도 이 값). 정답 위치 0.586~0.722 vs 오답 위치 ≤0.467 사이의 분리선. (이전 대칭 임베딩 기준 0.6/4 권고는 폐기)

### 2026-08-12

- **2026-08-12 실기 검증 실패 5건(tc03/07/10/11/12) 원인 규명 — 코드가 아니라 배포·설정**
  - **데이터 확인**: Qdrant 스냅샷(15 포인트) payload 디코딩 결과 `type=location` 3건이 질의보다 **먼저** 정상 저장돼 있었다. 충전대(3.81, 0.71) 11:09:45 / 거실(0.83, 0.69) 11:11:01 / 키친(-5.18, -1.13) 11:11:46, 모두 `location_name`+x/y 정상. tc03은 저장 12초 뒤 질의였다.
  - **코드 검증**: 위 15건을 그대로 스텁 스토어에 넣고 현재 `RAGSearchSkill.execute()` 를 실패한 5개 프롬프트로 실행 → **시맨틱맵/스토어 조합 4가지 중 3가지에서 정답**, "시맨틱맵 비어있음 + `list_entries()` 예외" 조합에서만 "검색 결과가 없습니다"가 재현됐다. 즉 현재 소스는 이 실패를 내지 않는다.
  - **배포 낙후 확증**: 스냅샷 `mutable_id_tracker.mappings` 에서 15개 point ID 를 추출해 UUID 버전 니블 확인 → **전부 v4**. UUIDv7 커밋(`de321fa`, 10:52)이 테스트(11:08) 빌드에 없었다. → **HEAD 로 이미지 재빌드 후 재측정이 선행 조건.**
  - 진단 방법: `docker logs` 의 `Routing forward location query to rag_search` / `[rag_search] 정방향 위치조회` 라인 유무로 배포 버전을 즉시 판별할 수 있다.

- **활성 config RAG 파라미터 반영 (실제 적용 완료)**: config id=14(`former`/`0047_w2_2f`)가 `rag_score_threshold=0.6`, `rag_top_k=4` 로 남아 있어 코드 기본값(0.55/5)과 불일치했다. threshold 0.6 은 프로브 측정 정답 하단(0.586~0.6)을 잘라내 "데이터는 있는데 검색 결과 없음"을 만든다. → **0.55 / 5 로 갱신 완료**(에이전트 재기동 시 적용).
  - 신규 스크립트 `validation/talk/apply_rag_params.py`: GET → 필드 교체 → 전체 PUT 라운드트립(UpdateConfig 가 GORM Save 로 통째 교체하므로), 백업·`--dry-run`·`--env`/`--config-id` 지원.
  - **`apply_skills_guide.py` 버그 2건 동시 수정** (이 스크립트도 그대로면 동작 불가였다):
    (1) 관리자 API 는 `/api/v1/**admin**/configs/:id` 인데 `/api/v1/configs/:id` 를 호출해 **404 route not found**. (2) config 레코드 PK JSON 키가 gorm.Model 임베드로 **`ID`(대문자)** 인데 `chosen["id"]` 로 읽어 `KeyError`. → `_config_id()` 로 `ID`/`id` 양쪽 수용.
  - 실측 주의: 운영 DB 의 former config 7건이 **모두 `is_active=true`** 다. 자동 선택은 위험하므로 `--env` 명시를 강제한다.
  - 백업 산출물은 `.gitignore` 에 추가(`validation/talk/config-*.bak.json`).

- **`list_entries()` 스캔 비용·무손실 수정 (잠재 재발 원인 제거)**: `QdrantVectorStore.list_entries()` 가 항상 `with_vectors=True` 로 스크롤해 1024-dim 벡터를 전부 끌어왔다. 위치 질의는 **매번** 이 전체 스캔을 타므로 컬렉션이 커지면 `timeout=5s` 를 넘기고, 호출부가 예외를 폴백 처리하며 조용히 순수 벡터검색으로 열화된다 → 이번 리포트와 동일한 증상이 데이터 증가만으로 재발한다. 더 나쁜 것은 벡터가 list 로 안 오면 `continue` 로 **항목을 통째로 버려** 스캔 결과가 빈손이 되던 점.
  - `list_entries(*, with_vectors=False)` 로 프로토콜 변경(base/qdrant/local/dual 일괄). 벡터가 실제로 필요한 `DualVectorStore.reconcile()` 과 `reindex_knowledge()`(실패 시 원본 복구 경로)만 `True`.
  - 단일 벡터가 `{"": [...]}` 형태로 오는 클라이언트/서버 조합도 수용(`_as_vector`).
  - 벡터를 요청했는데 못 받은 항목은 조용히 버리지 않고 `logger.warning` 후 스킵.

- **위치 조회 실패를 숨기던 예외 처리 로깅화** (`skills/system_skill/rag.py`): `_query_target_names`/`_best_location_for_targets`/`_dedup_prior_locations`/`_nearest_named_location_from_rag` 의 `except Exception: pass|return` 4곳이 스토어 스캔 실패를 무음 처리해, "등록된 장소명을 못 알아보고 임베딩 점수에만 의존"하는 상태가 로그에 전혀 남지 않았다. → 전부 `logger.warning` 추가.

- **`referenced`(참조 Qdrant 항목)가 리포트에 도달하도록 result_json 전달 경로 복구**: robo_talk 에 "참조 Qdrant 항목" 출력을 추가했지만 **원리적으로 절대 표시될 수 없었다** — 리포트에 `result_json` 블록이 0개인 것이 그 증거. 원인은 3단 유실:
  (1) `ros_future_utils.send_execute_task()` 가 액션 result 의 `skill_results` 를 버리고 success/message 만 반환, (2) `channel_node.on_msg` 가 `(bool, str)` 만 반환, (3) `grpc_server.SendCommand` 가 `CommandResponse(success, message)` 로 `result_json` 미설정.
  - 신규 `robo_claw_channel/task_result.py`(ROS/gRPC 비의존 순수 모듈): `build_task_result_json()` 은 스킬별 `result_json` 을 **파싱해 객체로** 심어 클라이언트가 중첩 탐색으로 `referenced` 에 닿게 한다. base64 이미지 등으로 16KB 초과 시 본문은 버리고 진단 키(`referenced`/`count`/`message`)만 보존. `unpack_callback_result()` 는 문자열/2-튜플/3-튜플 콜백을 모두 수용(하위 호환).
  - 유닛 +10: `src/robo_claw_channel/tests/test_task_result.py`.

- **설계안 문서 `docs/rag-improvements/LOCATION_STORE_DESIGN.md`**: 위치 지식(이름↔좌표)을 RAG에서 분리하는 PlaceStore(SQLite) 설계. 진실 소스 단일화, 기동 시 RAG `type=location` → PlaceStore 부트스트랩(메모리 디렉터리만 지우는 `reset_robot_state.sh` 가 구조적으로 만드는 desync 차단), 장소명 판정을 LLM 재작성 `query` 가 아니라 원본 instruction 기준으로, 플래너 라우팅의 `len(chain)!=1` 게이트 제거. 수용 기준은 **`score_threshold=0.99` 에서도 위치 질의 정답**(임베딩 무관성 증명) — 현재 코드로는 통과 불가.

- 회귀 +5(총 29): `list_entries` 기본 벡터 미요청 / 벡터 없는 스캔에서 항목 무손실 / `with_vectors=True` 사용 가능한 벡터 / named-vector dict 수용 / 로컬 미러 동일 규약.
- 검증: `rag_regression 29 passed`, 에이전트 유닛 `302 passed`(ROS 의존 4건은 기존과 동일한 환경 실패), 채널 `15 passed`.

#### 2026-08-12 (2차) — "이동은 되는데 위치 조회는 실패" 원인 확정 및 라우팅 강화

- **배포 버전 확정(정정)**: 실기 `/etc/robo_claw_version` = `git_commit=657a83c`, `build_date=12:35:49`. `657a83c`는 `de321fa`의 자손이며 **1차 분석의 수정이 전부 포함된 빌드**다. → 1차에서 "이미지 낙후"로 본 진단은 **오판**이었다(근거로 쓴 UUIDv4는 아래 dual.py 버그 때문). 데이터는 라이브 Qdrant 직접 조회로 확인(13건, `type=location` 3건이 질의보다 먼저 정상 저장).

- **핵심 원인 — 두 경로의 보장 수준 차이**
  - `navigate_to._resolve_target_coordinates`: 시맨틱맵 → RAG(threshold **0.35**, 쿼리=깨끗한 장소명) → **`list_entries()` 전수 스캔 + 문자열 매칭**(`_extract_coords_from_entry`). **임베딩 무관·결정론적** → 이름 기반 이동은 100% 성공(tc13~15).
  - `rag_search`: 결정론적 라우팅이 발동하지 않으면 **LLM이 작성한 query + threshold 0.55** 에만 의존 → 실패(tc03/07/10/11/12).
  - 라이브 13건으로 실증: 시맨틱맵 비움 + 벡터검색 0건이라는 최악 조건에서도 **현재 코드는 3개 프롬프트 전부 정답**. 즉 코드 자체가 아니라 **라우팅 미발동 + LLM query에 장소명 누락**의 조합이 실패 조건이었다. tc04는 통과/tc03은 실패한 이유도 이것(같은 미발동 상태에서 query 문구 운).

- **라우팅 미발동 원인 2건 수정** (`agent_node/planner.py`)
  - **(A) 판정 소스 비대칭**: `_known_place_in_text` 가 **시맨틱 맵만** 봤다. `rag_search` 쪽(`_query_target_names`)은 벡터스토어까지 보는데 플래너는 아니어서, 시맨틱맵 desync 시 라우팅이 **조용히** 미발동했다(`reset_robot_state.sh` 가 메모리 디렉터리만 지우고 Qdrant는 남기는 운영 절차가 이 상태를 만든다). → 시맨틱맵 + 벡터스토어를 함께 보는 공용 헬퍼 `known_place_in_text()` 로 통일.
  - **(B) `len(chain) != 1` 게이트**: 약한 LLM이 `[get_status, rag_search]` 처럼 2스텝을 뱉으면 교정이 **전부** 무력화됐다. → **모든 스텝이 조회 스킬인 계획**(`_is_pure_lookup_chain`)까지 대상 확대. 물리 동작이 섞인 계획("거실 위치로 이동해")은 그대로 둬 사용자 요청을 삼키지 않는다.

- **tc17 수정 — 스킬 없는 계획에서도 위치 질의 확정 처리**: e4b가 툴 호출 대신 툴 호출을 **서술**하는 산문을 냈다(실측: `"…[identify_location] 스킬을 사용하겠습니다 …"`). 이때 `plan.skills` 가 비어 `planner.py` 의 `if not plan.skills:` 분기에서 루프를 나가므로 `_route_location_query` 는 **호출될 기회조차 없었고** 산문이 그대로 최종 답변이 됐다. → 라우팅 로직을 `_location_chain_for()` 로 분리해 **빈 계획 분기에서도** 위치 질의면 결정론적으로 스킬을 강제 실행한다(형식 재시도로 왕복을 늘리지 않음).

- **`dual.py` UUIDv7 누락 수정 (1차 오판의 근원)**: `de321fa` 가 `qdrant.py`/`local.py` 만 바꾸고 `DualVectorStore.add()` 의 `uuid4()` 를 놓쳤다. 미러가 켜진 배포에서는 dual 이 먼저 ID를 발급해 양쪽에 내려보내므로 **UUIDv7 도입 효과가 통째로 무효**였다(실기 컬렉션 point ID 13/13 v4 → 이를 근거로 "이미지 낙후"라 오판). → `new_entry_id()` 사용. 부수 확인: 실기가 미러 ON 으로 동작 중 → 활성 config 의 `rag_local_mirror=false` 가 노드까지 전달되는지 별도 점검 필요.

- **레이어링 정리**: 장소명 추출 헬퍼(`_location_name_from_metadata`/`_location_name_from_text`/`_entry_place_names`/`_entry_all_names`/`_PAREN_NAME_RE`/`_FWD_SKIP_TYPES`)를 `memory_manager/semantic.py` 로 이전. planner 가 `skills.system_skill.rag` 를 import 하면 (a) 의존 방향이 거꾸로이고 (b) `skills/system_skill/__init__` 이 `geometry_msgs` 를 끌어와 ROS 없는 환경에서 조용히 실패한다(테스트가 실제로 이 실패를 잡아냈다). `rag.py` 는 같은 이름으로 재노출해 호출부·기존 테스트 무영향.

- **모델(gemma4:e4b) 영향 검증**: 근본 원인 아님. 근거 — (1) 데이터는 질의 전 정상 저장, (2) 이름 기반 이동은 LLM 무관 경로로 100% 성공, (3) 현재 코드는 벡터검색을 꺼도 정답. 단 **영향은 실재**: `first-use-scenario-test-gemma4_31b-20260807-p1p5.md` 를 보면 **31b는 동일 프롬프트("충전대 위치를 알려줘" 3회, "거실의 위치를 알려줘")를 라우팅 없던 08-07 빌드에서도 통과**했다(검색 경로가 LLM의 query 작성 품질에 직결되므로). e4b는 tc04 PASS/tc12 FAIL 처럼 **동일 프롬프트에서도 결과가 갈린다**. 반면 31b도 컬렉션에 노이즈가 쌓이자 case 24에서 `navigated_coordinate` 로그를 상위 결과로 물어오고 case 25는 "거실 위치가 없음"으로 열화 → **모델 상향은 여유를 늘릴 뿐 정확성을 보장하지 않는다**. tc17(산문 응답)은 명확히 모델 형식 준수 실패이며 위 코드 수정으로 무해화.

- 회귀 +6(총 35): desync 상태 라우팅 발동 / 2스텝 조회 계획 교정 / navigate_to 비침해 / 빈 계획 위치질의 강제 / 저장 라우팅 존중 / dual UUIDv7.
- 검증: `rag_regression 35 passed`, 에이전트 유닛 `302 passed`(ROS 의존 4건은 환경 실패), 채널 `15 passed`, ruff 신규 findings 0.

#### 2026-08-12 (3차) — 실기 6건 실패의 진짜 원인: **호스트 소스 bind mount**

- **원인 확정**: `robo_claw_cli launch --docker` 가 **로봇 호스트의 소스 트리**를 컨테이너 install 공간 **8곳**(agent·channel × python3.10/3.12 × site/dist-packages)에 bind mount 한다. 따라서 **파이썬 코드는 이미지에서 오지 않는다** — 이미지 install 산출물은 마운트에 가려진다. 로봇 호스트 체크아웃이 `git pull` 되지 않아 옛 코드가 계속 실행됐다.
  - 확증: `docker inspect` 마운트 목록 + `grep -rl new_entry_id /ros2_ws/install` 이 **공집합**(호스트 트리에 수정 없음).
  - 이것으로 전 증상이 일관 설명된다 — 재빌드 3회(12:35/14:48/16:21, `--no-cache` 포함) 모두 무효, point ID 계속 UUIDv4, `Routing forward` 로그 부재, `result_json` 미출현, **31b로 바꿔도 동일**(코드가 안 바뀌었으므로).
  - **Dockerfile 은 정상**이다(`COPY src ./src` 전체 복사 + `colcon build`). 빌드가 아니라 배포(런타임 마운트) 문제였다.
  - 진단 이력 정정: 1차 "이미지 낙후" → 2차 "install space staleness" → 3차 **"호스트 소스 마운트 + git pull 누락"**. 배포 검증을 이미지 배너(`/etc/robo_claw_version`)로만 한 것이 오진의 근인. 배너는 이미지를 설명하며 **실행 코드와 무관**하다.
- **파이썬 변경 반영 절차 확립**: 재빌드 아님 → 로봇에서 `git pull` + `docker restart robo_claw_container`. 재빌드는 의존성·`robo_claw_msgs`·비파이썬 구성 변경 시에만.
- **`robo_talk.py` 리포트 최상단 한 줄 추가/개정**: `- 소프트웨어: 실행코드 <commit> (호스트 체크아웃(<branch>), 미커밋 N개) · 이미지 <commit>/<tag> build <date> · 일치 ✅ | ⚠️ 테스트 기준 … 과 다릅니다 → git pull + 재기동 필요`.
  - `docker inspect` 로 install 공간이 bind mount 인지 판정해 **실행 코드의 출처(호스트 체크아웃 vs 이미지)** 를 자동 구분하고, 그 commit 을 테스트 기준(이 저장소 HEAD)과 비교한다. 4가지 배포 형태(마운트/비마운트 × 일치/불일치) 렌더링 검증.
  - 시나리오 **실행 전** 콘솔에도 출력 → 낡은 코드로 5분 돌리고 나서 알게 되는 낭비 차단. ssh 실패 시 사유 한 줄만 남기고 정상 진행(`--no-build-info`, `--robot-ssh`, `--container`, `--robot-repo`).
  - 스크립트는 base64 로 전달해 ssh·docker exec 다중 따옴표 문제를 제거.
- **후속(미해결)**: install 공간이 python3.10/3.12 **두 벌** 존재해 어느 쪽이 임포트되는지 모호하다(현재는 8곳 모두 같은 호스트 디렉터리를 가리켜 무해하지만, 마운트가 빠지면 즉시 위험). 베이스 이미지 파이썬 버전 단일화 권장.

#### 2026-08-14 — 실기 검증 통과(31b 17/17) + 규칙이 LLM 출력을 훼손하던 문제 정정

- **08-11~08-12 수정의 실기 검증 완료.** `2026-08-13 실기 검증`: **PASS 17 / FAIL 0**. 작동 근거는 응답 형태다 — tc03/07/11/12 가 `'충전대'의 위치는 x: 3.78, y: 0.86 입니다.` 로, **`지식 N건을 검색했습니다` 접두어가 없다** = `_semantic_location_answer` 가 임베딩을 거치지 않고 확정 답변. tc17(산문 응답)도 통과. 부수 검증: robo_talk 헤더의 `일치 ✅`, 리포트에 `result_json` 블록 최초 출현.
  - `2026-08-14 실기 검증`(e4b): PASS 14 / FAIL 3 — **기존 6건은 전부 해소**되고 새 실패 3건은 아래 이동 오라우팅 **1건 + 연쇄 2건**이었다(tc16/17 은 `identify_location` 이 정확히 동작했으나 tc15 가 이동을 안 해 기대값과 어긋난 것).

- **⭐ 규칙이 올바른 LLM 개체명 추출을 덮어쓰던 문제 정정 (설계 방향 수정)**
  - **증상**: 저장된 장소명이 `키친` 이 아니라 **`키친으`** (실측 08-13/08-14 리포트: `'키친으'의 위치는 …`). 파급으로 질의 `키친` 과 이름이 불일치해 **키친만 시맨틱 단락이 안 걸리고** 일반 벡터검색으로 열화됐다.
  - **원인**: `_route_location_query` 의 저장 분기가 규칙 추출값과 다르면 **LLM 값을 규칙 값으로 덮어썼다**. `_SAVE_PLACE_RE` 가 탐욕 매칭이라 조사 `으로` 의 `으` 를 이름에 붙였고(받침 있는 이름은 조사가 `으로` — 키친·주방·현관 …), 그 틀린 값이 LLM의 정확한 `키친` 을 밀어냈다. **규칙 배포 전(~08-12)에는 LLM 값이 그대로 쓰여 이름이 전부 정확했다**(Qdrant 덤프로 확인) — 즉 규칙이 회귀를 만들었다.
  - **수정(우선순위 역전)**: LLM이 `rag_add` + `location_name` 을 냈으면 **이름이 규칙과 달라도 그대로 신뢰**한다. 규칙은 **LLM이 이름을 못 준 경우의 폴백**으로만 동작. 정규식은 폴백 품질을 위해 비탐욕으로 정정하되 **덮어쓰기 권한을 제거**했다.
  - **설계 원칙 명문화**: 발화에서 개체명·의도를 뽑는 일은 LLM의 몫이고 규칙의 몫이 아니다. 한국어 조사·어순·다국어·다단어 이름을 규칙으로 따라잡으려 하면 사이트마다 규칙이 늘고, 이번처럼 정답을 훼손한다. 규칙은 (a) 확정된 조회의 결정론적 실행(이름→좌표), (b) 물리 동작의 안전망 — 두 범주에만 둔다.

- **이동 명령 오라우팅 교정** (`_force_navigation_if_misrouted`): 실측(e4b) `"키친으로 이동해"` 를 **`get_status` 단독**으로 계획해 로봇이 아예 움직이지 않았다(`result_json` 으로 확증). `_LOC_INTENT_RE` 는 `위치|좌표|어디…` 를 요구하므로 이 문장은 위치질의 라우팅에 걸리지 않아 교정 경로가 없었다. tc13/14 는 통과했으므로 **모델의 비결정적 라우팅**이며, 이동은 실패 비용이 크므로(이동 미발생) 안전망을 둔다.
  - 조회 스킬만으로 구성된 계획(또는 빈 계획)일 때만 개입하고, 계획에 이미 이동 스킬(`_MOVEMENT_SKILLS`: navigate_to/patrol/rotate/face_direction 등)이 있으면 손대지 않는다 → `"거실로 이동해서 사진 찍어"` 같은 복합 태스크 보존.
  - **위치질의 교정보다 먼저** 실행한다. `"거실 위치로 이동해"` 처럼 두 조건이 모두 걸리는 문장에서 사용자가 원한 이동을 조회로 바꿔치기하지 않도록.
  - 빈 계획 분기(모델이 산문만 답한 경우)에도 동일 적용.

- 회귀 +5(총 40): 조사 `으로` 문형 5종, 이동 오라우팅 4형태 교정, 복합 태스크 보존, 비이동 지시문 무개입, **규칙이 LLM 이름을 덮어쓰지 않음**(이름 불일치·이름 누락 양쪽).
- 검증: `rag_regression 40 passed`, 에이전트 유닛 `302 passed`(ROS 의존 4건은 환경 실패), 채널 `15 passed`, ruff 신규 findings 0.
- **후속(미해결)**: 규칙 빚을 실제로 갚으려면 (1) PlaceStore 로 이름→좌표 조회를 확정화(위 2026-08-12 설계안 항목 참고), (2) 스킬 파라미터 **JSON 스키마 기반 구조화 출력**(Ollama `format`)으로 전환. 둘이 서면 `_SAVE_PLACE_RE`·문형 정규식(`_NAME_BEFORE_LOC`/`_NAME_AFTER_LOC`/`_NON_NAME_WORDS`) 등 **언어 규칙 범주를 삭제**할 수 있다.

#### 2026-08-14 (2차) — `origin/main` 병합 및 `get_location` 통합

- **병합**: `origin/main`(11 커밋) → `using_gemma4_e4b`(21 커밋). 공통 조상 `9382ea1`, 양방향 발산 상태라 fast-forward 불가. 겹친 파일 7개 중 **텍스트 충돌은 `dual.py` 1개**뿐이었고 나머지는 자동 병합. 되돌림 지점으로 `backup/e4b-before-merge-20260814` 브랜치를 남겼다.
  - **`dual.py` 충돌 해결 — 양쪽 개선을 모두 유지**. main: `search()`/`list_entries()` 가 원격이 정상 응답했지만 비었으면 로컬 미러로 폴백(원격 upsert 실패로 로컬에만 남은 항목 조회 보장). 우리: `add()` 의 `uuid4()`→`new_entry_id()`(UUIDv7), `list_entries(*, with_vectors=False)`. 서로 배타적이지 않아 병합 후 둘 다 동작한다(`reconcile()` 만 `with_vectors=True`).

- **`get_location` 통합 (중복 제거 + 퇴행 방지)**: main 이 이름→좌표 전용 스킬 `GetLocationSkill` 을 신설했는데, 우리 `rag_search` 정방향 단락(`_semantic_location_answer`)과 **조회 순서·응답 문구까지 사실상 동일한 별도 구현**이었다. 결정: **둘 다 유지하고 조회 본체를 공용 함수로 통일 + 라우팅 타겟을 교체.**
  - `GetLocationSkill.execute` 가 자체 구현 대신 **`_best_location_for_targets()`** 를 쓴다. 부수 효과로 퇴행 하나가 막혔다 — main 구현은 `_NON_LOCATION_TYPES` 로 `navigated_coordinate` 를 제외해서, 장소가 `type=location` 없이 **이동 기록만** 남은 경우(실측: 키친) 좌표를 못 찾았다. 공용 함수는 이를 최후 순위로 인정한다(시맨틱맵 > `type=location` > `navigated_coordinate` > 기타).
  - `source` 필드는 main 이 정한 안정 식별자(`semantic_map` / `rag`)를 **유지**하고, 공용 함수의 한글 상세 라벨은 `source_detail` 로 분리했다(main 테스트 계약 보존).
  - **라우팅 타겟 교체**: 정방향 위치질의를 `rag_search(query=장소)` → **`get_location(location_name=장소)`** 로 강제한다. `location_name` 이 명시 파라미터라 의도가 분명하고(rag_search 의 `query` 는 자유 문장), 조회 본체를 공유하므로 동작·문구는 동일하다. `rag_search` 는 원래 목적(관찰·교훈·문서의 퍼지 검색)으로 남는다.
  - `_LOC_READ_SKILLS` 에 `get_location` 추가 — LLM이 `get_location` 을 고르고 `location_name` 을 엉뚱하게 넣은 계획도 "순수 조회"로 인식해 파라미터를 교정할 수 있게 한다.
  - 프롬프트 모순은 main 이 이미 정리해 뒀다(`f5f39c0` 이 `"get_location 같은 등록되지 않은 함수"` 문구를 `"장소/좌표 지식 조회는 get_location"` 으로 교체). 추가 조치 불필요.

- **`test_prompt_assembly` 깨짐 수정 (main 의 기존 문제)**: `origin/main` 의 톤 완화 커밋이 `prompts.py` 의 마지막 문구를 `"- JSON 외의 텍스트를 절대 출력하지 마세요."` → `"- 응답은 위 JSON 형식 중 하나로만 출력하세요."` 로 바꾸면서 테스트를 갱신하지 않아, **origin/main 단독으로도 실패하는 상태**였다(문구가 main 의 `prompts.py` 에 0회 존재함을 확인). 병합과 무관.
  - 테스트가 검증하려는 것은 문구가 아니라 **배치**(응답 형식 안내가 교훈·soul 뒤 맨 마지막)이므로, 하드코딩 대신 `prompts._RESPONSE_FORMAT_REMINDER` 상수를 참조하도록 바꿨다 → 앞으로 톤을 다듬어도 깨지지 않는다.

- 회귀 +4(총 44): `get_location` 이 시맨틱맵/`navigated_coordinate`/근거 없음 3케이스 + LLM 파라미터 존중. 기존 라우팅 기대값 3건은 `rag_search` → `get_location` 으로 갱신.
- 검증: `rag_regression 44 passed`, 에이전트 유닛 **307 passed**(병합으로 +5, ROS 의존 4건은 기존 환경 실패), 채널 `15 passed`, ruff 신규 findings 0(I001 2건은 병합 전에도 존재).
- **⭐ 실기 검증 완료 (2026-08-14 12:14)**: **gemma4:e4b 로 PASS 17 / FAIL 0**. 헤더 `일치 ✅`(실행코드=이미지=`65c20d6`).
  - tc03/04/07/11/12: 접두어 없는 좌표 답변 → `get_location` 확정 경로 동작(임베딩 미경유).
  - tc10: `'키친'의 위치는 …` — 조사 우선순위 역전 수정 확인(수정 전 `'키친으'`).
  - tc15: `키친 (-5.16, -1.16)지점으로 이동 완료` — 이동 오라우팅 안전망 동작. tc16/17 연쇄 실패도 해소.
  - Qdrant 라이브 확인(`robo_claw_former_0045_w2_2f`): 18 포인트 **전부 UUIDv7**, **scroll 순서 = 시간순**, `type=location` 이름 3건 전부 정확. `dual.py` 의 uuid4 누락 수정으로 **최초 지적된 "시간순 정렬 안 됨"이 해소**됐다.
  - **모델 크기가 원인이 아니었음이 확인됐다.** 08-13 에 31b 로 17/17(449.1s), 08-14 에 e4b 로 17/17(**212.8s**) — 동일 결과에 소요는 절반. 결정론적 경로(라우팅 강제 + 공용 조회 함수)가 모델 성능 의존성을 제거했다.

## 검증 방법

- 로봇 없이: `./validation/rag_regression/run_rag_tests.sh`
- 실로봇 시나리오: `validation/README.md` 참고 (`robo_talk.py` 또는 `robo_claw_cli test --port 50052`)
