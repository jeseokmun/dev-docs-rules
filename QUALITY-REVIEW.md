# 검증 범위

1.5.0을 만들면서 확인한 것과 확인하지 않은 것이다.

## 확인한 것

| 항목 | 방법 |
|---|---|
| 헌법의 유형 표, 템플릿, 스키마가 서로 맞는지 | `schema_sync_check.py` |
| 예제 34종과 `demo-docs`가 형식 검사를 통과하는지 | `sample_schema_check.py`, `docs_lint.py` |
| 1.4로 쓴 문서가 고치지 않고 통과하는지 | `tests/fixtures/v1_4_docs/`를 full 프로필로 검사하는 테스트 |
| 템플릿의 절 순서, 설명 길이, 남은 표식 | `template_shape_check.py` |
| 경로 검사, 예시 문구 검사, 미결 수, 최소 행 | `tests/test_lint_reader_checks.py` |
| 이 패키지 자신의 DEV-10·30이 검사를 통과하는지 | `docs/`를 `docs_lint.py --repo .`로 검사 |
| `docs/`의 두 문서만으로 템플릿의 질문 9개에 답할 수 있는지 | 코드를 볼 수 없는 AI 에이전트에게 두 문서만 주고 두 번 물어 코드와 대조했다. 두 번째에 8개는 맞고, 「어느 파일을 고치는가」는 일부만 맞아 문서를 한 번 더 고쳤다 |

## 확인하지 않은 것

| 항목 | 이유 |
|---|---|
| 새 템플릿으로 쓴 문서를 사람이 더 쉽게 이해하는지 | 사람 독자에게 시험하지 않았다 |
| DEV-10·30 이외 템플릿으로 실제 프로젝트 문서를 썼을 때 | 예제만 고쳤고 실제 프로젝트에 써 보지 않았다 |
| macOS와 Linux에서의 실행 | Windows에서 돌렸다. 다른 환경은 CI가 푸시 뒤에 본다 |
| Mermaid 문법, 링크 앵커, 외부 URL, 개인정보 | 도구가 보지 않는 범위다 |

## 다시 돌리는 법

```bash
python3 _tools/regress_docs_pipeline.py --summary-only
```
