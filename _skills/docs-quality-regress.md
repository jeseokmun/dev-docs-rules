# docs-quality-regress

패키지 자체를 검사한다. `regress_docs_pipeline.py`와 같은 검사를 한 번 실행하는 호환 진입점이다.

```bash
python _tools/quality_regress_check.py --summary-only
python _tools/quality_regress_check.py --json
```

`--json`과 `--summary-only`는 함께 쓰지 않는다. 기본은 읽기 전용이고, `--write`를 주면 `_check/QUALITY-REGRESS-LAST.md`에 결과를 저장한다.

요약 줄은 `SUMMARY quality_regress`로 시작한다. 그 뒤에 `PASS` 또는 `FAIL`, 검사 수 `checks=`, 실패 수 `fail=`, 실패한 검사 이름 `fails=`가 온다. 검사 이름의 뜻은 [CONTRIBUTING.md](../CONTRIBUTING.md)의 표에 있다.

Python 버전과 명령 이름은 [README](../README.md)에, 종료 코드는 [_tools/README.md](../_tools/README.md)에 있다.
