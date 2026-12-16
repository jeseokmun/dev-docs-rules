# dev-docs-rules

개발 프로젝트의 문서를 같은 모양으로 쓰고 검사하는 패키지다. 처음 합류한 개발자와 AI 에이전트가 코드를 읽기 전에 이 프로젝트가 무엇을 하고 어떻게 나뉘는지 알 수 있는 마크다운 문서를 만드는 데 쓴다. 문서 규칙(헌법), 유형별 템플릿 34종, 형식 검사 도구, 채운 예제가 들어 있다.

## 5분 시작

1. 프로젝트에 문서 폴더를 만든다. 아래는 `docs`로 적는다.
2. [DEV-CONSTITUTION.md](DEV-CONSTITUTION.md)를 `docs/`에 복사한다.
3. [_templates/DOC-CONFIG.md](_templates/DOC-CONFIG.md)의 복사용 본문을 `docs/DOC-CONFIG.md`로 옮긴다.
4. [DEV-10 개요서 템플릿](_templates/DEV-10-개요서.md)과 [DEV-30 구조명세서 템플릿](_templates/DEV-30-구조명세서.md)을 연다. 맨 위의 「읽는 사람과 목적」을 읽고, 복사용 본문만 `docs/DEV-10-개요서.md`와 `docs/DEV-30-구조명세서.md`로 옮겨 채운다. 모르는 값은 `미결`로 두고 미결 표에 적는다.
5. 검사한다.

Python 3.10 이상이면 된다. 추가 패키지 설치는 필요 없다. 아래 블록은 `python3`로 적는다. Windows에서 `python3`가 없으면 그 자리만 `python`으로 바꾼다. 저장소 루트에서 실행한다.

```bash
python3 _tools/docs_lint.py ../my-app/docs --repo ../my-app --summary-only
```

`../my-app`은 문서를 둔 프로젝트다. `status=PASS`면 형식이 맞다. `open_required`는 아직 `미결`인 필수 칸의 수다. `--summary-only`를 빼면 실패한 곳이 한 줄씩 나온다.

## 무엇을 쓰나

`DOC-CONFIG.md`의 `required_profile`이 반드시 있어야 하는 문서를 정한다.

- `light`(기본): DEV-10, DEV-30
- `full`: DEV-10, DEV-30, DEV-20, DEV-50, DEV-90

나머지는 그 내용이 프로젝트에 있을 때만 쓴다. 34종을 다 쓰는 것이 목표가 아니다.

| 자주 쓰는 유형 | 언제 쓰나 |
|---|---|
| DEV-10 개요서 | 항상. 무엇을 만들고 누가 쓰는지 알릴 때 |
| DEV-30 구조명세서 | 항상. 코드가 어떻게 나뉘고 어디를 고쳐야 하는지 알릴 때 |
| DEV-20 요구사항명세서 | 만들 기능과 만들지 않을 것을 합의해야 할 때 |
| DEV-50 기술결정기록 | 되돌리기 어려운 기술 선택을 했을 때 |
| DEV-90 릴리즈변경기록 | 사용자에게 새 버전을 내보낼 때 |
| DEV-40 API명세서 | 다른 프로그램이 부르는 API가 있을 때 |
| DEV-35 데이터모델명세서 | 저장하는 데이터의 모양과 제약을 지켜야 할 때 |
| DEV-65 테스트명세서 | 무엇을 테스트해야 내보낼 수 있는지 정해야 할 때 |
| DEV-80 배포및장애절차서 | 배포하거나 되돌리는 절차를 사람이 따라 해야 할 때 |

나머지 유형의 이름은 [헌법](DEV-CONSTITUTION.md) §3에, 유형별 용도는 §5에 있다. AI 에이전트에게 맡길 때의 순서는 [_skills/docs-author.md](_skills/docs-author.md)다.

## 좋은 문서의 뜻

검사를 통과했다는 것은 형식이 맞다는 뜻이다. 좋은 문서는 읽는 사람의 질문에 답한다.

템플릿마다 맨 위 「읽는 사람과 목적」에 그 문서가 답해야 하는 질문이 있다. 문서를 쓴 뒤 그 질문을 하나씩 들고 문서만 읽어 본다. 답할 수 없는 질문이 있으면 내용을 보강하고, 아직 모르는 것이면 미결 표에 적는다.

채운 모습은 [예제 34종](_examples/INDEX.md)과 [full 프로필 데모](demo-docs/README.md)에 있다. 둘 다 가상 앱이다.

## 검사가 보는 것과 보지 않는 것

| 검사가 본다 | 사람이 본다 |
|---|---|
| 프로필이 요구하는 파일이 있는지 | 적은 내용이 사실인지 |
| 필수 절과 표의 열이 있는지 | 독자의 질문에 답하는지 |
| 필수 칸이 비었거나 자리표시인지 | 적은 이유가 맞는 이유인지 |
| 헤더의 상태, 날짜, 코드 | 빠뜨린 모듈이나 기능이 있는지 |
| 그림이 필요한 절에 Mermaid 블록이 있는지 | 그림의 문법과 뜻 |
| `--repo`를 줄 때, 백틱 안의 경로가 저장소에 있는지 | 링크 앵커와 외부 URL |
| 흔한 모양의 비밀 값 ([SECURITY.md](SECURITY.md)) | 개인정보, 그 밖의 비밀 값 |

## 저장소 구성

| 경로 | 내용 |
|---|---|
| `DEV-CONSTITUTION.md` | 문서 규칙 |
| `_templates/` | DEV 34종과 DOC-CONFIG 템플릿 |
| `_schemas/` | 검사가 읽는 유형별 명세. 설명은 [_schemas/README.md](_schemas/README.md) |
| `_tools/` | 검사와 초안 도구. 명령은 [_tools/README.md](_tools/README.md) |
| `_skills/` | AI 에이전트용 작업 순서와 명령. 시작은 [_skills/README.md](_skills/README.md) |
| `_examples/` | 가상 앱 HabitCheck로 채운 34종 예제 |
| `demo-docs/` | 같은 앱의 문서를 실제 프로젝트 폴더 모양으로 둔 것 |
| `docs/` | 이 패키지 자신의 [개요서](docs/DEV-10-개요서.md)와 [구조명세서](docs/DEV-30-구조명세서.md) |
| `tests/` | 도구의 테스트 |
| `VERSION` | 패키지 버전. 변경 내역은 [VERSION-CHANGELOG.md](VERSION-CHANGELOG.md) |

이 패키지를 고치는 절차는 [CONTRIBUTING.md](CONTRIBUTING.md), 확인한 범위는 [QUALITY-REVIEW.md](QUALITY-REVIEW.md)에 있다.
