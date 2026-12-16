# docs-lint

지정한 docs_root를 읽고, 고치지 않고 결과를 보고한다.

```bash
python _tools/docs_lint.py "{docs_root}" --package . --summary-only
python _tools/docs_lint.py "{docs_root}" --package . --repo "{저장소 루트}" --json
```

`--json`과 `--summary-only`는 함께 쓰지 않는다. Python 버전과 명령 이름은 [README](../README.md)에 있다.

| 검사 | 범위 |
|---|---|
| 필수 파일 | DOC-CONFIG의 light/full. `--profile`로 그 한 번만 바꾼다 |
| 파일 위치 | 34종 카탈로그의 코드와 단건/다건 경로 |
| 본문 | 필수 절, 중복 절, 자리표시, 필수 표의 열, 최소 행, 키 |
| 헤더 | 상태, 코드, 날짜, 범위, 비범위 |
| 구조도 | DEV-30에 비어 있지 않은 Mermaid 블록. 문법과 노드 수는 사람이 본다 |
| 경로 | `--repo`를 줄 때, 백틱 안의 경로가 저장소에 있는지 |
| 예시 문구 | 예시 생성기가 넣은 문구가 남았는지 |
| 비밀 값 | 흔한 비밀 패턴. 값은 출력하지 않는다 |
| 패키지 | 템플릿과 스키마가 서로 맞는지. `--skip-schema-sync`로 뺀다 |

요약 줄 끝의 `open_required=N`은 값이 `미결`뿐인 필수 칸과 절의 수다. 실패는 아니고, 사용자에게 물어볼 것이 얼마나 남았는지 알려 준다.

`--summary-only`를 빼면 실패마다 한 줄이 더 나온다. 예를 들어 `META_DATE {파일명}`은 `마지막 갱신`이 `YYYY-MM-DD`가 아니라는 뜻이고, `EMPTY_SECTION {파일명}: {절 이름}`은 그 필수 절이 비었다는 뜻이다. 이름 전체는 [_schemas/README.md](../_schemas/README.md)에 있다.

`--only DEV-XX`는 한 유형만 검사한다. 그 결과를 전체 프로필 통과로 보고하지 않는다.

종료 코드는 [_tools/README.md](../_tools/README.md)에 있다.
