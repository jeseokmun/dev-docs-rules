"""docs_lint checks added in 1.5: stale paths, leftover sample text, open cell count."""
from __future__ import annotations
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

PKG = Path(__file__).resolve().parents[1]
TOOLS = PKG / "_tools"
sys.path.insert(0, str(TOOLS))
from docs_common import load_object
from docs_lint import check_file
from ideal_check_min import check_dev10, check_dev30
from render_doc import render_dev10, render_dev30


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="린트 테스트 ")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.docs = self.root / "docs"
        self.docs.mkdir()
        self.v10 = load_object(TOOLS / "_fixtures/habitcheck-dev10.values.json")
        self.v30 = load_object(TOOLS / "_fixtures/habitcheck-dev30.values.json")
        self.s10 = load_object(PKG / "_schemas/DEV-10.schema.json")
        self.s30 = load_object(PKG / "_schemas/DEV-30.schema.json")
        self.p10 = self.docs / "DEV-10-개요서.md"
        self.p30 = self.docs / "DEV-30-구조명세서.md"
        self.write10()
        self.write30()

    def write10(self, **changes):
        self.p10.write_text(render_dev10(self.s10, dict(self.v10, **changes)), encoding="utf-8")

    def write30(self, **changes):
        self.p30.write_text(render_dev30(self.s30, dict(self.v30, **changes)), encoding="utf-8")

    def lint(self, *args):
        return subprocess.run(
            [sys.executable, str(TOOLS / "docs_lint.py"), str(self.docs), "--skip-schema-sync", *map(str, args)],
            capture_output=True, text=True, encoding="utf-8",
            env=dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1"), timeout=60)


class PathNotFound(Base):
    def setUp(self):
        super().setUp()
        self.repo = self.root / "repo"
        (self.repo / "src" / "core").mkdir(parents=True)
        (self.repo / "src" / "core" / "app.py").write_text("", encoding="utf-8")
        self.clean = self.p10.read_text(encoding="utf-8")

    def fails_for(self, extra, *args):
        self.p10.write_text(self.clean + "\n" + extra + "\n", encoding="utf-8")
        r = self.lint("--json", *args)
        payload = json.loads(r.stdout)
        self.assertEqual(r.returncode, 0 if payload["ok"] else 1)
        return [f for f in payload["fails"] if f.startswith("PATH_NOT_FOUND")]

    def test_missing_file_under_an_existing_folder_fails(self):
        self.assertEqual(self.fails_for("진입점은 `src/core/main.py`다.", "--repo", self.repo),
                         ["PATH_NOT_FOUND DEV-10-개요서.md: src/core/main.py"])

    def test_line_number_is_removed_before_the_check(self):
        self.assertEqual(self.fails_for("`src/core/app.py:12`를 본다.", "--repo", self.repo), [])
        self.assertEqual(self.fails_for("`src/core/gone.py:12`를 본다.", "--repo", self.repo),
                         ["PATH_NOT_FOUND DEV-10-개요서.md: src/core/gone.py"])

    def test_existing_file_and_folder_pass(self):
        self.assertEqual(self.fails_for("`src/core/app.py`와 `src/core/`.", "--repo", self.repo), [])

    def test_a_path_outside_the_repository_folders_is_not_checked(self):
        self.assertEqual(self.fails_for("`lib/domain/streak.dart`, `feat/next`, `../src/gone.py`.", "--repo", self.repo), [])

    def test_patterns_commands_and_urls_are_not_paths(self):
        text = "`src/*.py`, `src/<이름>.py`, `src/{이름}.py`, `python src/gone.py`, `/src/gone.py`, `https://x/src`, `src/…`."
        self.assertEqual(self.fails_for(text, "--repo", self.repo), [])

    def test_code_blocks_are_not_checked(self):
        self.assertEqual(self.fails_for("```text\n`src/gone.py`\n```", "--repo", self.repo), [])

    def test_a_file_that_git_ignores_is_not_checked(self):
        # A document can name a file the program creates, relative to a project folder.
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True, capture_output=True)
        (self.repo / "Data").mkdir()
        (self.repo / "web").mkdir()
        (self.repo / ".gitignore").write_text("web/Data/Feedback/*.jsonl\n", encoding="utf-8")
        self.assertEqual(self.fails_for("`Data/Feedback/feedback.jsonl`에 쌓인다.", "--repo", self.repo), [])
        self.assertEqual(self.fails_for("`Data/Feedback/notes.md`를 본다.", "--repo", self.repo),
                         ["PATH_NOT_FOUND DEV-10-개요서.md: Data/Feedback/notes.md"])

    def test_a_folder_whose_content_git_ignores_does_not_hide_missing_paths(self):
        # Under `artifacts/*` every path is ignored, so reading the document's path from there proves nothing.
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True, capture_output=True)
        (self.repo / "artifacts").mkdir()
        (self.repo / ".gitignore").write_text("artifacts/*\n", encoding="utf-8")
        self.assertEqual(self.fails_for("`src/없는파일.cs`를 본다.", "--repo", self.repo),
                         ["PATH_NOT_FOUND DEV-10-개요서.md: src/없는파일.cs"])
        self.assertEqual(self.fails_for("`artifacts/생성물.json`에 쓴다.", "--repo", self.repo), [])

    def test_an_ignored_folder_that_repeats_a_source_folder_does_not_hide_missing_paths(self):
        # Build output often repeats the source tree, as in artifacts/src/.
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True, capture_output=True)
        (self.repo / "artifacts" / "src").mkdir(parents=True)
        (self.repo / ".gitignore").write_text("artifacts/\n", encoding="utf-8")
        self.assertEqual(self.fails_for("`src/없는파일.cs`를 본다.", "--repo", self.repo),
                         ["PATH_NOT_FOUND DEV-10-개요서.md: src/없는파일.cs"])

    def test_without_repo_nothing_is_checked(self):
        self.assertEqual(self.fails_for("진입점은 `src/core/main.py`다."), [])

    def test_repo_must_be_a_directory(self):
        self.assertEqual(self.lint("--repo", self.root / "없음").returncode, 2)


class SampleLeft(Base):
    def test_each_sample_text_fails(self):
        clean = self.p10.read_text(encoding="utf-8")
        for sample in ("가칭가", "확인할 대상이 없다. 다음 행동: 그 대상을 적는다"):
            with self.subTest(sample=sample):
                self.p10.write_text(clean + "\n" + sample + "\n", encoding="utf-8")
                self.assertEqual(check_file(self.p10, self.s10), ["SAMPLE_LEFT DEV-10-개요서.md"])

    def test_filled_document_passes(self):
        clean = self.p10.read_text(encoding="utf-8")
        self.p10.write_text(clean + "\n확인할 대상이 없다. 첫 배포라 비교할 빌드가 없다.\n", encoding="utf-8")
        self.assertEqual(check_file(self.p10, self.s10), [])


class OpenRequired(Base):
    def count(self):
        r = self.lint("--json")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        payload = json.loads(r.stdout)
        self.assertTrue(payload["summary"].endswith(f"fail_n=0 open_required={payload['open_required']}"))
        return payload["open_required"]

    def test_filled_documents_have_none(self):
        self.assertEqual(self.count(), 0)

    def test_cells_that_only_say_open_are_counted(self):
        self.write10(run=dict(self.v10["run"], 개발="미결", 환경="`미결`"))
        self.assertEqual(self.count(), 2)

    def test_a_section_that_only_says_open_is_counted(self):
        self.write30(summary="미결")
        self.assertEqual(self.count(), 1)

    def test_a_sentence_that_mentions_open_is_not_counted(self):
        self.write10(run=dict(self.v10["run"], 개발="주소는 미결 1이다"))
        self.assertEqual(self.count(), 0)

    def test_optional_sections_are_not_counted(self):
        self.write10(success=[{"성공 모습": "미결", "검증 방법": "미결"}])
        self.assertEqual(self.count(), 0)

    def test_summary_line_ends_with_the_count(self):
        self.write10(run=dict(self.v10["run"], 개발="미결"))
        r = self.lint("--summary-only")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertTrue(r.stdout.strip().endswith("fail_n=0 open_required=1"), r.stdout)


class MinimumRows(Base):
    def test_required_tables_ask_for_one_row(self):
        for path in (PKG / "_schemas").glob("DEV-*.schema.json"):
            for field in load_object(path).get("required", []):
                if field["type"] in ("table", "numbered_rows"):
                    with self.subTest(schema=path.name, section=field["label"]):
                        self.assertEqual(field.get("min_rows", 1), 1)

    def test_key_value_sections_keep_their_minimum(self):
        self.write10(audience={"사용자": "개인"})
        text = self.p10.read_text(encoding="utf-8")
        self.assertTrue(any(f.startswith("MIN_ROWS") for f in check_file(self.p10, self.s10)), text)

    def test_renderer_writes_a_section_with_one_row(self):
        self.write10(features=self.v10["features"][:1], boundary=self.v10["boundary"][:1])
        self.write30(modules=self.v30["modules"][:1], deps=self.v30["deps"][:1])
        self.assertEqual(check_file(self.p10, self.s10), [])
        self.assertEqual(check_file(self.p30, self.s30), [])

    def test_renderer_leaves_a_section_without_rows_open(self):
        self.write10(features=[])
        self.assertIn("핵심 기능 미기입", self.p10.read_text(encoding="utf-8"))
        self.assertIn("MISSING_SECTION DEV-10-개요서.md: 핵심 기능", check_file(self.p10, self.s10))

    def test_renderer_reads_the_minimum_from_the_schema(self):
        strict = load_object(PKG / "_schemas/DEV-10.schema.json")
        next(f for f in strict["required"] if f["id"] == "features")["min_rows"] = 99
        self.assertIn("핵심 기능 미기입", render_dev10(strict, self.v10))


class IdealHints(Base):
    def test_no_hint_asks_for_a_reference_to_another_document(self):
        self.p10.write_text("# DEV-10\n\n## 성공·검증\n`npm test`\n", encoding="utf-8")
        rows = check_dev10(self.p10)
        self.assertFalse(any("관련" in r["item"] for r in rows))
        self.assertFalse(any(r["status"] == "FAIL" for r in rows))

    def test_no_hint_asks_dev30_for_other_types_or_the_word_test(self):
        self.p30.write_text("# DEV-30\n\n`app/src/main.py`\n\n```mermaid\nflowchart TD\n  A[화면] --> B[저장]\n```\n", encoding="utf-8")
        rows = check_dev30(self.p30)
        self.assertFalse(any("DEV-35" in r["item"] or "테스트" in r["item"] for r in rows))
        self.assertFalse(any(r["status"] == "FAIL" for r in rows))

    def test_remaining_hints_still_fail(self):
        self.p10.write_text("# DEV-10\n", encoding="utf-8")
        self.p30.write_text("# DEV-30\n", encoding="utf-8")
        self.assertEqual([r["item"] for r in check_dev10(self.p10) if r["status"] == "FAIL"],
                         ["1 실행·URL 복붙 힌트", "3 성공·검증 섹션"])
        self.assertEqual([r["item"] for r in check_dev30(self.p30) if r["status"] == "FAIL"],
                         ["1 경로 표기", "3 Mermaid 존재"])


if __name__ == "__main__":
    unittest.main()
