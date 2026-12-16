# DOC-CONFIG — 템플릿

- 경로: `{docs_root}/DOC-CONFIG.md` (프로젝트마다 한 장)
- 검사: `python _tools/docs_lint.py {docs_root} --summary-only`

## 읽는 사람과 목적

프로젝트에 이 문서 표준을 들이는 사람과, 문서 폴더를 검사하는 사람이 읽는다. 읽고 나면 아래 질문에 답할 수 있어야 한다.

1. 문서를 어느 폴더에, 어느 언어로 두는가
2. 어떤 문서가 없으면 검사가 실패하는가
3. 문서의 `상태` 칸에 쓸 수 있는 말은 무엇인가

## 키

| 키 | 뜻 | 키를 빼면 |
|---|---|---|
| language | 본문, 유형명, Mermaid 라벨의 언어. `ko` 또는 `en` | `ko` |
| docs_root | 문서 루트 폴더 이름. 권하는 이름은 `docs` | 기본값이 없다 |
| required_profile | `light`는 DEV-10, DEV-30이 필수다. `full`은 DEV-20, DEV-50, DEV-90이 더해진다. 다른 값이면 검사가 오류로 끝난다 | `light` |
| timezone | `마지막 갱신` 날짜를 적는 기준 시간대. 검사는 이 값을 읽지 않는다 | 기본값이 없다 |
| statuses | `상태` 칸에 허용할 말. 쉼표로 나눈다 | `draft, active, deprecated` |

검사 도구는 `- **키:** 값` 모양의 줄만 읽는다. 표로 옮겨 적은 키는 읽지 않는다.

## 복사용 본문

```markdown
# DOC-CONFIG

- **language:** ko
- **docs_root:** docs
- **required_profile:** light
- **timezone:** Asia/Seoul
- **statuses:** draft, active, deprecated
```
