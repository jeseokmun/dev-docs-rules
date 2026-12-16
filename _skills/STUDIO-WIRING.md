# 에이전트 연동

이 저장소가 에이전트에 제공하는 것은 문서 CLI와 호출 레시피다. 사용하는 앱의 설정에 아래 레시피 파일의 경로를 등록한다.

| 단계 | 레시피 | 역할 |
|---|---|---|
| 생성 | [docs-draft](docs-draft.md) | DEV-10·30 새 문서 |
| 갱신 | [docs-refresh](docs-refresh.md) | 기존 문서의 지정한 절 |
| 검사 | [docs-lint](docs-lint.md) | 형식 검사 |
| 보강 | [docs-ideal-min](docs-ideal-min.md) | 힌트. 통과 조건이 아님 |
| 회귀 | [docs-quality-regress](docs-quality-regress.md) | 패키지 자체 검사 |

에이전트에 넘기는 값은 패키지 경로와 사용자가 지정한 docs_root다. Python 버전과 명령 이름은 [README](../README.md)에, 종료 코드는 [_tools/README.md](../_tools/README.md)에 있다. JSON 출력과 종료 코드에 없는 수정은 하지 않는다.
