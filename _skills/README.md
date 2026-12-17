# 문서 스킬

AI 에이전트가 이 패키지로 문서를 쓰고 검사하는 순서와 명령이다.

| 하려는 일 | 파일 | 부르는 CLI |
|---|---|---|
| 어떤 문서를 어떤 순서로 쓸지 정하기 | [docs-author.md](docs-author.md) | 없음 |
| DEV-10·30 새 초안 만들기 | [docs-draft.md](docs-draft.md) | `docs_draft_cli.py` |
| DEV-10·30의 일부 절 고치기 | [docs-refresh.md](docs-refresh.md) | `docs_refresh_cli.py` |
| 문서 형식 검사 | [docs-lint.md](docs-lint.md) | `docs_lint.py` |
| DEV-10·30 보강 힌트 보기 | [docs-ideal-min.md](docs-ideal-min.md) | `ideal_check_min.py` |
| 패키지 자체 검사 | [docs-quality-regress.md](docs-quality-regress.md) | `quality_regress_check.py` |

Python 버전과 명령 이름은 [README](../README.md)에, 종료 코드는 [_tools/README.md](../_tools/README.md)에 있다. 에이전트 앱에 연결하는 방법은 [STUDIO-WIRING.md](STUDIO-WIRING.md)다.
