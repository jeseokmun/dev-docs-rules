"""A DEV template must keep the four-part shape that readers rely on."""
from __future__ import annotations
import json
from pathlib import Path
import sys
import tempfile
import unittest

PKG = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PKG / "_tools"))
import template_shape_check as shape

SCHEMA = {
    "code": "DEV-99",
    "required": [{"label": "목표", "type": "string"}],
    "optional": [{"label": "관련 문서", "type": "table"}],
}

GOOD = """# DEV-99 예시 — 템플릿

- 경로: `{docs_root}/DEV-99-예시.md` (단건)

## 읽는 사람과 목적

개발자가 읽는다.

1. 목표는 무엇인가

## 잘 쓴 문서의 기준

- 목표가 한 문장이다.

## 쓰는 법

| 절 | 필수 | 쓸 내용 | 흔한 실수 |
|---|---|---|---|
| 목표 | 필수 | 목표 한 문장 | 방법을 적는다 |
| 관련 문서 | 선택 | 있는 경로 | 없는 경로를 적는다 |
| 미결 | — | 모르는 것 | 지어 적는다 |

## 복사용 본문

```markdown
# DEV-99 예시

## 목표
…

## 관련 문서
| 코드 | 경로 |
|---|---|
| … | … |

## 미결
| ID | 내용 |
|---|---|
```
"""


class TemplateShape(unittest.TestCase):
    def check(self, text):
        root = Path(tempfile.mkdtemp(prefix="양식모양 "))
        (root / "_templates").mkdir()
        (root / "_schemas").mkdir()
        (root / "_templates/DEV-99-예시.md").write_text(text, encoding="utf-8")
        (root / "_schemas/DEV-99.schema.json").write_text(json.dumps(SCHEMA, ensure_ascii=False), encoding="utf-8")
        return shape.check(root)

    def assert_fails(self, text, code, detail):
        fails = self.check(text)
        self.assertTrue(any(f.startswith(code) and detail in f for f in fails), fails)

    def test_package_templates_pass(self):
        self.assertEqual(shape.check(PKG), [])

    def test_four_part_template_passes(self):
        self.assertEqual(self.check(GOOD), [])

    def test_extra_section_outside_the_body_fails(self):
        text = GOOD.replace("## 복사용 본문", "## 기계 검사\n\n설명.\n\n## 복사용 본문")
        self.assert_fails(text, "SHAPE_STRUCTURE", "기계 검사")

    def test_sections_out_of_order_fail(self):
        text = GOOD.replace("## 읽는 사람과 목적", "## 임시").replace("## 잘 쓴 문서의 기준", "## 읽는 사람과 목적").replace("## 임시", "## 잘 쓴 문서의 기준")
        self.assert_fails(text, "SHAPE_STRUCTURE", "잘 쓴 문서의 기준")

    def test_headings_inside_the_body_are_not_counted(self):
        text = GOOD.replace("## 목표\n…", "## 목표\n…\n\n## 기계 검사\n…")
        self.assertFalse(any(f.startswith("SHAPE_STRUCTURE") for f in self.check(text)))

    def test_more_than_45_lines_outside_the_body_fails(self):
        text = GOOD.replace("- 목표가 한 문장이다.", "\n".join(["- 목표가 한 문장이다."] * 40))
        self.assert_fails(text, "SHAPE_LENGTH", "max 45")

    def test_long_copyable_body_does_not_count(self):
        text = GOOD.replace("## 목표\n…", "## 목표\n" + "\n".join(["…"] * 80))
        self.assertEqual(self.check(text), [])

    def test_missing_row_in_how_to_write_fails(self):
        text = GOOD.replace("| 관련 문서 | 선택 | 있는 경로 | 없는 경로를 적는다 |\n", "")
        self.assert_fails(text, "SHAPE_HOW", "missing row 관련 문서")

    def test_row_for_a_section_not_in_the_schema_fails(self):
        text = GOOD.replace("| 미결 | — |", "| 기타 | 선택 | 아무것 | 없음 |\n| 미결 | — |")
        self.assert_fails(text, "SHAPE_HOW", "unknown row 기타")

    def test_duplicate_row_in_how_to_write_fails(self):
        row = "| 목표 | 필수 | 목표 한 문장 | 방법을 적는다 |\n"
        self.assert_fails(GOOD.replace(row, row + row), "SHAPE_HOW", "duplicate row 목표")

    def test_required_column_must_match_the_schema(self):
        text = GOOD.replace("| 목표 | 필수 |", "| 목표 | 선택 |")
        self.assert_fails(text, "SHAPE_HOW", "목표 is marked 선택")

    def test_open_items_row_is_marked_with_a_dash(self):
        text = GOOD.replace("| 미결 | — |", "| 미결 | 필수 |")
        self.assert_fails(text, "SHAPE_HOW", "미결 is marked 필수")

    def test_internal_markers_fail(self):
        for word in ["HC-REPO", "TOOL-PY", "TOOL-EXIT", "fact-owners"]:
            with self.subTest(word=word):
                text = GOOD.replace("개발자가 읽는다.", f"개발자가 읽는다. {word}")
                self.assert_fails(text, "SHAPE_BANNED", word.replace("HC-REPO", "HC-"))

    def test_citations_fail(self):
        for word, name in [("W3C", "W3C"), ("WCAG 2.2", "WCAG"), ("RFC 9110", "RFC"), ("ECMA-404", "ECMA"),
                           ("Nielsen", "Nielsen"), ("Fowler", "Fowler"), ("Cockburn", "Cockburn"),
                           ("Krause", "Krause"), ("Nygard", "Nygard"), ("Simon Brown", "Simon Brown"),
                           ("Google developer", "Google developer"), ("Diátaxis", "Diátaxis"), ("arc42", "arc42")]:
            with self.subTest(word=word):
                text = GOOD.replace("개발자가 읽는다.", f"개발자가 읽는다. {word}")
                self.assert_fails(text, "SHAPE_BANNED", name)

    def test_terms_that_are_not_citations_pass(self):
        text = GOOD.replace("개발자가 읽는다.", "개발자가 읽는다. C4, STRIDE, ADR, SemVer, RFC 문서")
        self.assertEqual(self.check(text), [])

    def test_template_without_a_schema_fails(self):
        root = Path(tempfile.mkdtemp(prefix="양식모양 "))
        (root / "_templates").mkdir()
        (root / "_schemas").mkdir()
        (root / "_templates/DEV-98-없음.md").write_text(GOOD, encoding="utf-8")
        self.assertEqual(shape.check(root), ["SHAPE_SCHEMA_MISSING DEV-98-없음.md"])


if __name__ == "__main__":
    unittest.main()
