# 기여 절차

규칙을 바꿀 때는 헌법을 먼저 고치고 [헌법 개정 절차](DEV-CONSTITUTION.md#0-지위와-개정)를 따른다. Python 버전과 명령 이름은 [README](README.md)와 같다.

## 같이 고치는 파일

| 고친 파일 | 같이 볼 파일 |
|---|---|
| `_templates/DEV-*.md`의 절 제목·필수 표 열 | 같은 코드의 `_schemas/DEV-*.schema.json`, `_examples/DEV-*-*.HabitCheck.md` |
| `_templates/*.md` | `demo-docs/_templates/`의 같은 이름. 테스트가 바이트 일치를 본다 |
| 루트 `DEV-CONSTITUTION.md` | `demo-docs/DEV-CONSTITUTION.md`, `docs/DEV-CONSTITUTION.md`. 테스트가 바이트 일치를 본다 |
| CLI 옵션·종료 코드·검사 범위 | [_tools/README.md](_tools/README.md), 해당 [_skills](_skills/README.md) |
| `_tools/`의 파일 추가·삭제·역할 변경 | [docs/DEV-30-구조명세서.md](docs/DEV-30-구조명세서.md) |
| 새 DEV 코드 | 헌법 §3 표가 먼저. 그 다음에 스키마·템플릿 |

## 커밋 전에 돌리는 것

```bash
python _tools/regress_docs_pipeline.py --summary-only
git diff --check
```

첫 줄이 패키지 회귀이고, CI(`.github/workflows/quality.yml`)도 같은 스크립트를 실행한다. `git diff --check`는 줄 끝 공백과 충돌 표시를 찾는다.

테스트를 통과시키려고 확인하지 않은 사실을 채우지 않는다.

## 회귀가 실행하는 검사

회귀는 아래 검사를 위에서 아래로 한 번씩 실행한다. 저장소 파일은 고치지 않는다. 실패하면 요약 줄의 `fails=`에 아래 이름이 나온다.

| 이름 | 스크립트 | 보는 것 |
|---|---|---|
| `schema_sync` | `schema_sync_check.py` | 헌법 §3의 유형 표, `_templates`, `_schemas`가 서로 맞는지 |
| `sample_schema` | `sample_schema_check.py` | `_examples`의 예제 34종이 명세를 통과하는지 |
| `demo_full` | `docs_lint.py` | `demo-docs`가 full 프로필 검사를 통과하는지 |
| `self_docs` | `docs_lint.py` | `docs/`의 DEV-10·30이 light 프로필 검사를 통과하고, 거기 적은 경로가 저장소에 있는지 |
| `links` | `check_links.py` | 상대 링크의 대상 파일이 있는지. 앵커와 외부 주소는 보지 않는다 |
| `fact_owners` | `fact_owner_check.py` | 예제 문서들이 같은 사실을 다르게 적지 않았는지 |
| `template_unknown` | `template_unknown_check.py` | 템플릿이 모르는 값 때문에 절을 지우라고 시키는지 |
| `template_shape` | `template_shape_check.py` | 템플릿의 절 순서, 설명 길이, 남은 표식 |
| `tests` | `unittest discover -s tests -v` | `tests/`의 테스트 |

## 예제 문서의 사실 주인

`_examples`와 `demo-docs`는 가상 앱 하나를 여러 문서로 적은 것이라, 한 문서만 고치면 같은 사실이 문서마다 달라진다. 이를 막으려고 [`_schemas/fact-owners.json`](_schemas/fact-owners.json)에 streak 계산 규칙이나 최소 실행 환경 같은 사실마다 전체 문장을 적는 문서(주인)를 등록한다. `fact_owner_check.py`는 주인 문서에서 그 문장이 사라졌거나 다른 문서가 문장을 베꼈으면 실패하고, 저장소 주소처럼 가상 앱에 없는 값을 누가 채워 넣어도 실패한다. 다른 문서는 그 사실을 한 줄로 요약해 적을 수 있다. 이 장치는 이 저장소의 예제를 관리하는 데 쓰며, 패키지를 쓰는 프로젝트의 문서에는 필요 없다.
