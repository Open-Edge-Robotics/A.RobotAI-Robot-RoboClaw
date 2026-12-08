import os
import re
import ast
import yaml
from pathlib import Path

# --- Configuration ---
SOURCE_DOC = 'docs/SKILLS.md'
OUTPUT_DIR = 'docs/skills'
SKILLS_SRC_DIR = 'src/robo_claw_agent/robo_claw_agent/skills'
BACKENDS_SRC_DIR = 'src/robo_claw_agent/robo_claw_agent/manipulation_runtime'
CORE_SRC_DIR = 'src/robo_claw_core'
CONFIG_DIR = 'src/robo_claw_bringup/config'

# Mapping of backend to its configuration file
BACKEND_CONFIG_MAP = {
    'stretch': 'stretch3_config.yaml',
    'cloid': 'cloid_config.yaml',
}

def load_backend_interfaces():
    """Loads canonical ROS interfaces from robot configuration YAML files."""
    interfaces = {}
    for backend, config_file in BACKEND_CONFIG_MAP.items():
        path = os.path.join(CONFIG_DIR, config_file)
        if not os.path.exists(path):
            continue
        try:
            with open(path, 'r', encoding='utf-8') as f:
                config = yaml.safe_load(f)
            params = {}
            for node_name in ['robo_claw_core_node', 'robo_claw_agent_node']:
                node_cfg = config.get(node_name, {})
                params.update(node_cfg.get('ros__parameters', {}))
            b_info = {'topics': [], 'services': [], 'actions': [], 'note': ''}
            for k, v in params.items():
                if k.endswith('_topic') and isinstance(v, str) and v.startswith('/'):
                    b_info['topics'].append(v)
                elif k.endswith('_service') and isinstance(v, str) and v.startswith('/'):
                    b_info['services'].append(v)
            sensor_topics = params.get('sensor_topics', {})
            if isinstance(sensor_topics, dict):
                for topic in sensor_topics.values():
                    if isinstance(topic, str) and topic.startswith('/'):
                        b_info['topics'].append(topic)
            b_info['topics'] = sorted(list(set(b_info['topics'])))
            b_info['services'] = sorted(list(set(b_info['services'])))
            interfaces[backend] = b_info
        except Exception as e:
            print(f"Warning: Failed to load config for {backend} from {path}: {e}")
    return interfaces

def extract_ros_strings_from_ast(tree):
    """Helper to extract all string constants starting with '/' from an AST tree, excluding common OS paths."""
    ros_strings = []
    blacklist = ('/etc/', '/sys/', '/proc/', '/dev/', '/home/', '/var/', '/tmp/', '/root/')
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            val = node.value
            if val.startswith('/') and len(val) > 1 and not val.startswith(blacklist):
                ros_strings.append(val)
    return ros_strings

def extract_backend_code_interfaces(backend_name):
    """Scans the backend implementation for ROS interfaces."""
    interfaces = []
    file_path = os.path.join(BACKENDS_SRC_DIR, f"{backend_name}_backend.py")
    if not os.path.exists(file_path):
        return interfaces
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            tree = ast.parse(f.read())
            interfaces = extract_ros_strings_from_ast(tree)
    except Exception as e:
        print(f"Warning: Failed to scan backend code {file_path}: {e}")
    return interfaces

def extract_core_cpp_interfaces():
    """Scans C++ core source for ROS interface strings."""
    core_interfaces = []
    if not os.path.exists(CORE_SRC_DIR):
        return core_interfaces
    pattern = re.compile(r'\"(/[a-zA-Z0-9_/]+)\"')
    for root, _, files in os.walk(CORE_SRC_DIR):
        for file in files:
            if file.endswith(('.cpp', '.hpp', '.h')):
                try:
                    with open(os.path.join(root, file), 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                        core_interfaces.extend(pattern.findall(content))
                except Exception:
                    continue
    return sorted(list(set(core_interfaces)))

def parse_skils_doc():
    """Extracts skill definitions from the main SKILLS.md table."""
    skills = []
    if not os.path.exists(SOURCE_DOC):
        print(f"Error: {SOURCE_DOC} not found.")
        return skills
    with open(SOURCE_DOC, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        start_table = False
        for line in lines:
            if '| 카테고리 | 스킬 |' in line:
                start_table = True
                continue
            if start_table and line.strip().startswith('|'):
                if '---' in line: continue
                parts = [p.strip() for p in line.split('|')]
                if len(parts) >= 7:
                    skills.append({
                        'category': parts[1],
                        'name': parts[2].replace('`', ''),
                        'visibility': parts[3],
                        'risk': parts[4],
                        'backend': parts[5],
                        'description': parts[6]
                    })
    return skills

def extract_code_info(skill_name):
    """Scans source code using AST to find ROS interfaces and input schemas for a given skill."""
    info = {'schema': None, 'ros_local': []}
    for root, _, files in os.walk(SKILLS_SRC_DIR):
        for file in files:
            if file.endswith('.py'):
                path = os.path.join(root, file)
                with open(path, 'r', encoding='utf-8') as f:
                    try:
                        tree = ast.parse(f.read())
                    except SyntaxError:
                        continue
                    for node in ast.walk(tree):
                        if isinstance(node, ast.ClassDef):
                            is_target_skill = False
                            for item in node.body:
                                if isinstance(item, ast.Assign):
                                    for target in item.targets:
                                        if isinstance(target, ast.Name) and target.id == 'name':
                                            if isinstance(item.value, ast.Constant) and item.value.value == skill_name:
                                                is_target_skill = True
                                                break
                            if not is_target_skill: continue
                            for item in node.body:
                                if isinstance(item, ast.Assign):
                                    for target in item.targets:
                                        if isinstance(target, ast.Name) and target.id == 'input_schema':
                                            info['schema'] = ast.unparse(item.value)
                                            break
                            info['ros_local'].extend(extract_ros_strings_from_ast(node))
                            return info
    return info

def generate_wiki():
    """Generates the structured skill wiki based on the current source code and SKILLS.md."""
    skills_data = parse_skils_doc()
    if not skills_data:
        print("No skill data found to migrate.")
        return

    backend_interfaces = load_backend_interfaces()
    core_interfaces = extract_core_cpp_interfaces()

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    hub_content = [
        "# 🤖 RoboClaw 스킬 위키\n\n",
        "RoboClaw 에이전트가 사용하는 모든 스킬의 상세 명세서입니다. 이 문서는 소스 코드와 `docs/SKILLS.md`를 기반으로 **자동 생성**됩니다.\n\n",
        "## 📖 스킬 체계 가이드\n\n",
        "### 1. 공개 범위 (Visibility)\n",
        "- **`Public`**: LLM의 도구(Tool)로 노출되어 직접 호출될 수 있는 스킬입니다.\n",
        "- **`Internal`**: 상위 시퀀스나 특정 내부 로직에서만 사용하는 서브루틴입니다. 일반적인 LLM 호출 대상에서 제외됩니다.\n\n",
        "### 2. 위험도 (Risk Level)\n",
        "스킬의 영향도에 따라 다음과 같이 구분하며, 위험도가 높을수록 실행 전 엄격한 검증과 승인 절차가 필요합니다.\n",
        "- **`read`**: 시스템 상태 조회 및 단순 정보 획득 (위험 낮음)\n",
        "- **`action`**: 일반적인 로봇 동작 수행 (주의 필요)\n",
        "- **`dangerous`**: 물리적 충돌 위험이 크거나 복구 비용이 높은 동작 (명시적 승인 필요)\n",
        "- **`write`**: 시스템 설정 및 영구 데이터 변경 (관리자 권한 필요)\n\n",
        "### 3. 백엔드 (Backend)\n",
        "- **`공통`**: 로봇 플랫폼에 상관없이 범용적으로 사용 가능한 스킬입니다.\n",
        "- **`stretch`**: Stretch3 하드웨어 및 전용 드라이버 백엔드가 필요한 스킬입니다.\n",
        "- **`CLOiD`**: CLOiD 플랫폼 전용 인터페이스 및 모션 플레이어를 사용하는 스킬입니다.\n\n",
        "### 4. 카테고리 분류\n",
        "- **`Manipulation`**: 팔/그리퍼 제어, 물체 파지 및 배치\n",
        "- **`Navigation`**: 목적지 이동, 순찰, 좌표 기반 주행\n",
        "- **`Perception`**: 객체 탐지, 거리 측정, 주변 환경 인지\n",
        "- **`Vision`**: VLM 분석, 이미지 캡처 및 어노테이션\n",
        "- **`Map`**: 지도 생성, 분석 및 시각화\n",
        "- **`Autonomous`**: 자율 순찰, 반응형 행동, 탐험 루프\n",
        "- **`Motion`**: 전용 모션 카탈로그 실행 및 제어\n",
        "- **`Collaboration`**: 동료 로봇과의 협업, 작업 위임 및 통신\n",
        "- **`System/RAG`**: 시스템 상태 관리, 지식 베이스(RAG) 조회 및 수정\n",
        "- **`File`**: 로컬 작업 공간의 파일 조작\n",
        "- **`HRI`**: 사용자 메시지 전송 및 인터페이스 제어\n\n",
        "## 🛡️ 실행 결과와 안전 계약\n\n",
        "### 실행 상태 (Status)\n",
        "모든 스킬은 결과와 함께 다음과 같은 `status` 값을 반환합니다:\n",
        "- `completed`: 정상적으로 작업 완료\n",
        "- `started`: 백그라운드 작업 시작 수락\n",
        "- `failed`: 실행 중 오류 발생\n",
        "- `timeout`: 제한 시간 내 완료 실패\n",
        "- `cancelled`: 사용자 또는 시스템에 의해 중단\n",
        "- `partial`: 일부 단계만 수행됨\n\n",
        "### 답변 모드 (Answer Mode)\n",
        "- **`informational`**: 결과 데이터를 LLM에게 전달하여 최종 답변을 합성하게 합니다. (조회/분석용)\n",
        "- **`action`**: 실행 결과 메시지를 그대로 보고하며, 추가 LLM 라운드를 제한하여 위험한 연쇄 동작를 방지하기 위함입니다. (물리 동작용)\n\n",
        "### Mock Robot 모드\n",
        "`--mock-robot` 옵션으로 실행 시, 로봇 의존 스킬은 실제 동작 대신 가짜 성공을 반환합니다. 이때 결과 JSON에 `mocked=true`, `executed=false`가 표시됩니다.\n\n",
        "## 🔍 위키 읽는 법\n\n",
        "각 스킬 페이지는 다음과 같은 구조로 되어 있습니다:\n",
        "- **기본 정보**: 카테고리, 위험도, 백엔드 표시\n",
        "- **설명**: 스킬의 목적과 핵심 기능\n",
        "- **ROS 통신 인터페이스**: 스킬이 사용하는 토픽/서비스/액션 (디버깅 시 유용)\n",
        "- **상세 사양**: 코드에서 추출한 `input_schema` (파라미터 타입 및 제약 조건)\n",
        "- **주의사항 및 관련 스킬**: 실무 팁 및 연관된 스킬 링크\n\n",
        "--- \n\n"
    ]

    categories = sorted(list(set(s['category'] for s in skills_data)))

    for cat in categories:
        hub_content.append(f"## {cat}\n")
        cat_skills = [s for s in skills_data if s['category'] == cat]

        for s in cat_skills:
            visibility = 'public' if s['visibility'].lower() == 'public' else 'internal'
            cat_folder_name = s['category'].lower().replace('/', '_')
            folder = os.path.join(OUTPUT_DIR, visibility, cat_folder_name)
            os.makedirs(folder, exist_ok=True)

            file_path = os.path.join(folder, f"{s['name']}.md")
            code_info = extract_code_info(s['name'])

            content = f"# {s['name']}\n\n"
            content += f"**카테고리**: `{s['category']}` | **위험도**: `{s['risk']}` | **백엔드**: `{s['backend']}`\n\n"
            content += f"## 📝 설명\n{s['description']}\n\n"

            content += "## 📡 ROS 통신 인터페이스\n"
            backend_key = s['backend'].lower()

            # 1. Local skill-specific topics (from AST)
            local_topics = sorted(list(set(code_info['ros_local'])))
            if local_topics:
                content += "- **스킬 전용 인터페이스**: \n"
                for lt in local_topics:
                    content += f"  - `{lt}`\n"

            # 2. Backend-specific interfaces
            if backend_key != '공통':
                if backend_key in backend_interfaces:
                    b_info = backend_interfaces[backend_key]
                    if b_info['topics']:
                        content += "- **Topics**: \n"
                        for t in b_info['topics']: content += f"  - `{t}`\n"
                    if b_info['services']:
                        content += "- **Services**: \n"
                        for sv in b_info['services']: content += f"  - `{sv}`\n"
                    if b_info['actions']:
                        content += "- **Actions**: \n"
                        for a in b_info['actions']: content += f"  - `{a}`\n"

                backend_code_topics = extract_backend_code_interfaces(backend_key)
                if backend_code_topics:
                    yaml_topics = backend_interfaces.get(backend_key, {}).get('topics', [])
                    code_only = sorted(list(set(backend_code_topics) - set(yaml_topics)))
                    if code_only:
                        content += "- **백엔드 구현체 직접 참조**: \n"
                        for ct in code_only:
                            content += f"  - `{ct}`\n"

            # 3. Core C++ interfaces (Recursive fallback)
            if not local_topics and (backend_key == '공통' or backend_key not in backend_interfaces):
                if core_interfaces:
                    content += "- **Core 시스템 인터페이스 (C++)**: \n"
                    for ci in core_interfaces:
                        content += f"  - `{ci}`\n"

            if not local_topics and not (backend_key in backend_interfaces and (backend_interfaces[backend_key]['topics'] or backend_interfaces[backend_key]['services'])):
                if not core_interfaces:
                    content += "이 스킬은 직접적인 ROS 통신을 수행하지 않거나, 백엔드 내부 API를 통해 동작합니다.\n"
                else:
                    if backend_key == '공통':
                        content += "이 스킬은 플랫폼 공통 스킬이며, 필요 시 Core C++ 인터페이스를 통해 동작합니다.\n"

            content += "\n"

            if code_info['schema']:
                content += f"## ⚙️ 상세 사양\n- **입력 스키마**: \n```python\n{code_info['schema']}\n```\n\n"
            else:
                content += "## ⚙️ 상세 사양\n상세 스키마 정보는 코드의 `input_schema`를 참조하세요.\n\n"

            content += "## ⚠️ 주의사항 및 팁\n내용 없음\n\n"
            content += "## 🔗 관련 스킬\n내용 없음\n"

            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)

            rel_path = os.path.join(visibility, cat_folder_name, f"{s['name']}.md")
            hub_content.append(f"- [{s['name']}]({rel_path}) ({s['visibility']})\n")

        hub_content.append("\n")

    with open(os.path.join(OUTPUT_DIR, 'README.md'), 'w', encoding='utf-8') as f:
        f.write("\n".join(hub_content))

if __name__ == "__main__":
    generate_wiki()
    print("Skill Wiki updated with Recursive AST and C++ Core extraction!")
