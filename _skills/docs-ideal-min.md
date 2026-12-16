# docs-ideal-min

DEV-10과 DEV-30에서 더 손볼 곳의 힌트를 낸다. 읽기 전용이고, FAIL이 나와도 draft 탈락이 아니다.

```bash
python _tools/ideal_check_min.py "{docs_root}" --summary-only
python _tools/ideal_check_min.py "{docs_root}" --json
python _tools/ideal_check_min.py --print-boundary
```

| 결과 | 뜻 |
|---|---|
| PASS | 실행 명령, 성공 절, 경로 표기, 그림 라벨 같은 신호가 보인다 |
| FAIL | 그 신호가 없다. 사람이 읽고 더할지 정한다 |
| SKIP | 내용이 맞는지처럼 기계가 판단할 수 없다 |
| missing | DEV-10 또는 DEV-30 파일이 없다 |

`--print-boundary`는 docs_root 없이, 기계가 보는 항목과 SKIP인 항목의 목록을 출력한다. `--json`과 `--summary-only`는 함께 쓰지 않는다. DOC-CONFIG의 언어가 `ko`가 아니면 한국어 라벨 검사는 SKIP이다.

먼저 [docs-lint](docs-lint.md)를 실행한다. Python 버전과 명령 이름은 [README](../README.md)에, 종료 코드와 `--strict`는 [_tools/README.md](../_tools/README.md)에 있다.
