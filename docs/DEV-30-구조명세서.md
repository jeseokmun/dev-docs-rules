# DEV-30 구조명세서 — dev-docs-rules

| 필드 | 값 |
|---|---|
| 상태 | draft |
| 코드 | DEV-30 |
| 마지막 갱신 | 2026-12-16 |
| 범위 | 저장소의 폴더와 `_tools/` 스크립트가 무엇을 맡는지, 누가 누구를 부르는지, 문서 검사가 도는 순서 |
| 비범위 | 패키지의 목적과 사용법(DEV-10), 템플릿 한 장 한 장의 내용 |

## 한 줄 구조 요약
`_schemas/`가 "문서에 무엇이 있어야 하는지"를, `_templates/`가 "사람이 무엇을 복사해 채우는지"를 데이터로 정하고, `_tools/`의 Python 스크립트가 그것을 읽어 일한다. 문서 검사, 패키지 검사, 보조 도구는 문서를 읽기만 하고, 문서 파일을 만들거나 고치는 것은 초안·갱신 스크립트뿐이다.

## 모듈/레이어
| 모듈 | 책임 | 비고 |
|---|---|---|
| 규칙 | 사람이 따르는 문서 규칙과 유형 34종의 목록 | `DEV-CONSTITUTION.md` |
| 템플릿 | 유형별로 독자가 물을 질문, 쓰는 법, 복사용 본문 | `_templates/` |
| 스키마 | 유형별 필수 절, 표의 열 이름, 최소 행, 헤더 키. 필수 절이나 열을 바꿀 때 고치는 곳 | `_schemas/DEV-{번호}.schema.json`. `_templates/`, `_examples/`, `demo-docs/`에서 같은 `DEV-{번호}`로 시작하는 파일이나 폴더를 같이 고친다. DEV-10·30의 열 이름은 `_tools/render_doc.py`, `_tools/extract_values.py`에도 있다 |
| 문서 검사 | 문서 폴더를 스키마와 대조해 실패 목록을 낸다. 새 실패 조건을 넣을 때 고치는 곳 | `_tools/docs_lint.py` |
| 초안·갱신 | 값 JSON으로 개요서·구조명세서를 만들거나, 기존 문서의 지정한 절만 바꾼다 | 파일별 역할은 그림 아래 표에 있다 |
| 패키지 검사 | 이 저장소 자신을 본다: 템플릿과 스키마의 일치, 예제, 템플릿의 모양, 링크, 예제 사이의 사실 일치 | `_tools/schema_sync_check.py`, `_tools/sample_schema_check.py`, `_tools/template_shape_check.py`, `_tools/template_unknown_check.py`, `_tools/check_links.py`, `_tools/fact_owner_check.py` |
| 회귀 실행기 | 패키지 검사, 예제 폴더와 `docs/`의 문서 검사, 테스트를 차례로 돌려 한 줄 요약을 낸다 | `_tools/regress_docs_pipeline.py`. `_tools/quality_regress_check.py`는 같은 것을 부르는 옛 이름 |
| 보조 도구 | 더 손볼 곳의 힌트를 내거나, 프로젝트에 적용하기 전에 준비됐는지 읽기 전용으로 본다 | `_tools/ideal_check_min.py`, `_tools/plant_light_preflight.py` |
| 공용 함수 | 마크다운을 절과 표로 읽기, `DOC-CONFIG.md` 읽기, 파일을 한 번에 저장하기, 하위 명령 실행 | `_tools/docs_common.py`. 위의 스크립트들이 import한다 |

## 구조도 (Mermaid)
화살표는 부르거나 읽는 방향이다.

```mermaid
flowchart TD
  R[회귀 실행기]
  E[초안·갱신]
  X[보조 도구]
  L[문서 검사]
  P[패키지 검사]
  S[(스키마)]
  T[(템플릿)]
  C[(규칙)]
  U[공용 함수]
  R -->|실행| P
  R -->|실행| L
  E -->|저장 전 검사| L
  X -->|실행| L
  X -->|실행| P
  L -->|읽음| S
  L -->|정합 확인을 맡김| P
  P -->|예제 검사에 빌려 씀| L
  P -->|읽음| S
  P -->|읽음| T
  P -->|읽음| C
  L --> U
  E --> U
  P --> U
  R --> U
  X --> U
```

초안·갱신은 파일 다섯 개가 일을 나눈다.

| 파일 | 하는 일 | 여기를 고치는 경우 |
|---|---|---|
| `_tools/docs_draft_cli.py` | 인자를 받아 `extract_values.py`, `render_doc.py`, `document_edit.py`를 부르고, 검사를 통과하면 저장한다 | 저장 조건이나 옵션을 바꿀 때 |
| `_tools/docs_refresh_cli.py` | 기존 문서를 지정해 `docs_draft_cli.py`를 부르는 얇은 진입점 | 갱신 명령의 옵션을 바꿀 때 |
| `_tools/extract_values.py` | 기존 마크다운의 절과 표를 값으로 읽는다 | 기존 문서를 읽는 방법을 바꿀 때 |
| `_tools/render_doc.py` | 값을 마크다운의 절과 표로 찍는다. 개요서·구조명세서의 열 이름이 이 파일에도 적혀 있다 | 초안이 만드는 표의 모양을 바꿀 때. 읽는 쪽인 `extract_values.py`도 같이 고친다 |
| `_tools/document_edit.py` | 받는 값의 키를 확인하고, 기존 문서에서 지정한 절만 새로 찍은 절로 갈아 끼운다 | 받는 키를 늘리거나 절을 갈아 끼우는 규칙을 바꿀 때 |

## 의존 규칙
| 방향 | 허용? | 설명 |
|---|---|---|
| 초안·갱신 → 문서 검사 | 허용 | 새 내용을 임시 폴더에서 먼저 검사하고, 통과했을 때 대상 파일을 바꾼다. `--skip-lint`를 주면 검사 없이 저장한다 |
| 문서 검사 → 패키지 검사 | 허용 | `docs_lint.py`는 템플릿과 스키마가 어긋났는지 `schema_sync_check.py`에 맡긴다. `--skip-schema-sync`로 뺄 수 있다 |
| 패키지 검사 → 문서 검사 | 허용 | `sample_schema_check.py`가 예제를 검사할 때 `docs_lint.py`의 `check_file`을 그대로 쓴다 |
| 문서 검사·패키지 검사·보조 도구 → 문서 파일 쓰기 | 금지 | 검사만 했는데 문서가 바뀌면 안 된다. CI가 회귀 뒤에 `git diff --exit-code`로 확인한다 |
| `_tools/` → 외부 Python 패키지 | 금지 | 저장소를 받은 그대로 설치 없이 돌아야 한다. 표준 라이브러리만 쓴다 |

## 건드리기 위험 구역
| 모듈 | 이유 | 경로 |
|---|---|---|
| 공용 함수 | 절과 표를 읽는 `sections()`, `tables()`를 모든 검사가 쓴다. 틀리면 멀쩡한 문서가 실패하거나 빈 문서가 통과한다 | `_tools/docs_common.py` |
| 스키마 | 절 이름이나 열 이름을 바꾸면, 이 패키지로 이미 문서를 써 둔 프로젝트들이 한꺼번에 검사에 실패한다 | `_schemas/` |
| 초안·갱신 | 절의 경계를 잘못 잡으면 사용자가 써 둔 다른 절이 덮이거나 지워진다 | `_tools/document_edit.py` |
| 템플릿과 규칙 | 템플릿은 `demo-docs/`에, 규칙은 `demo-docs/`와 `docs/`에 바이트까지 같은 복사본이 있다. 한쪽만 고치면 테스트가 실패한다 | `_templates/`, `DEV-CONSTITUTION.md` |

## 핵심 실행 흐름
문서 검사 한 번, 곧 `python _tools/docs_lint.py {문서 폴더} --repo {저장소 루트}`를 쳤을 때의 순서다.

| 단계 | 행위자 | 행동 |
|---|---|---|
| 1 | 문서 검사 | `_schemas/`에서 유형 34종의 스키마를 읽는다 |
| 2 | 문서 검사 | 문서 폴더의 `DOC-CONFIG.md`에서 프로필을 읽어, 반드시 있어야 할 유형을 정한다 |
| 3 | 문서 검사 | 유형마다 문서 파일을 찾는다. 필수인데 없으면 `MISSING`을 실패 목록에 넣는다 |
| 4 | 문서 검사 | 찾은 문서를 절과 표로 나눠 헤더, 필수 절, 표의 열, 빈 칸을 스키마와 대조한다 |
| 5 | 문서 검사 | 값이 `미결`뿐인 필수 칸을 센다. 이것은 실패로 치지 않는다 |
| 6 | 문서 검사 | `--repo`가 있으면, 문서의 백틱 안 경로가 저장소에 없는 곳을 실패 목록에 넣는다 |
| 7 | 문서 검사 | `schema_sync_check.py`를 불러 템플릿과 스키마가 맞는지 확인한다. 어긋나면 `SCHEMA_SYNC`를 실패 목록에 넣는다 |
| 8 | 문서 검사 | `SUMMARY docs_lint status=PASS` 또는 `FAIL` 한 줄과 실패 목록을 찍고 끝난다 |

## 데이터 위치
| 데이터 | 위치 |
|---|---|
| 검사 기준 | `_schemas/`의 JSON |
| 검사 대상 문서 | 사용자 프로젝트의 문서 폴더. 이 저장소 자신의 문서는 `docs/` |
| 채운 예제 | `_examples/`는 유형별 한 장씩, `demo-docs/`는 프로젝트 폴더 모양 |
| 템플릿과 규칙의 복사본 | `demo-docs/_templates/`, `demo-docs/DEV-CONSTITUTION.md`, `docs/DEV-CONSTITUTION.md` |
| 테스트와 그 입력 | `tests/`, `_tools/_fixtures/` |
| 패키지 버전 | `VERSION` |

## 관련 문서
| 코드 | 경로 |
|---|---|
| DEV-10 | `DEV-10-개요서.md` |

## 미결
| ID | 내용 |
|---|---|
| 1 | 없는 사실: `_tools/test_fact_owner_check.py`를 `tests/` 밖에 둔 이유. 회귀는 `tests/`만 돌려서 이 파일은 실행되지 않는다. 다음 행동: 저장소 소유자에게 묻고, 이유가 없으면 `tests/`로 옮긴다. |
