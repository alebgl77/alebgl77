import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from urllib.error import HTTPError

import profile_freshness as p


class FreshnessTests(unittest.TestCase):
    def test_study_link_in_each_language(self):
        for name, lang in p.LOCALES.items():
            source = f"[Study]({p.USER}VerifyLoop/tree/main/study)"
            valid = list(p.check_document(name, source, lang))
            self.assertFalse(any("VerifyLoop/tree/main/study" in e for e in valid))
            broken = source.replace("VerifyLoop/tree/main/study", "wrong")
            self.assertTrue(any("study" in problem for problem in p.check_document(name, broken, lang)))

    def test_profile_and_website_use_localized_case_links(self):
        for name, lang in p.LOCALES.items():
            case = "case-studies/" + p.CASES[lang]
            for label, src in ((name, f"[Case]({case})"),
                               (p.SITE + lang, f'<a href="{p.PROFILE}{case}">Case</a>')):
                with self.subTest(page=label):
                    good = list(p.check_document(label, src, lang))
                    self.assertFalse(any(case in msg for msg in good))
                    bad = src.replace(case, "case-studies/wrong.md")
                    self.assertTrue(any(case in msg for msg in p.check_document(label, bad, lang)))

    def test_missing_case_files_are_reported_by_language(self):
        with TemporaryDirectory() as tmp:
            for name, lang in p.LOCALES.items():
                issues = list(p.check_case(name, lang, Path(tmp)))
                self.assertIn("case-studies/" + p.CASES[lang], issues[0])

    def test_translations_and_return_links(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp) / "case-studies"
            folder.mkdir()
            path = folder / p.CASES["fr/"]
            good = ("# Title\n[English](document-assistant.md) "
                    "[Español](asistente-documental.es.md) "
                    "[Profile](../README.fr.md) [Site](https://alebgl77.github.io/fr/)")
            path.write_text(good, encoding="utf-8")
            self.assertEqual(list(p.check_case("README.fr.md", "fr/", Path(tmp))), [])
            bad = good.replace("English", "Español").replace(".fr.md", ".es.md").replace("/fr/", "/")
            path.write_text(bad, encoding="utf-8")
            errors = list(p.check_case("README.fr.md", "fr/", Path(tmp)))
            self.assertEqual(len(errors), 3)
            self.assertIn("English", errors[0])
            self.assertIn("../README.fr.md", errors[1])
            self.assertIn(p.SITE + "fr/", errors[2])

    def test_wrong_version_and_status_section(self):
        tag = p.RELEASES["grafana-llmops-forge"][0]
        bad = f"[Forge]({p.USER}grafana-llmops-forge) [v99.99.99]({p.USER}grafana-llmops-forge/releases/tag/{tag})"
        errors = list(p.check_document("README.md", bad, ""))
        self.assertTrue(any("grafana-llmops-forge" in e for e in errors))
        self.assertTrue(any("heading" in e for e in errors))

    def test_portfolio_version_is_scoped_to_its_card(self):
        html = f'<h4><a href="{p.USER}open-shadow-ai">Shadow</a></h4><p>Text.</p><p>0.3.0</p>'
        def wrong(s):
            return any("displayed version for open-shadow-ai" in err
                       for err in p.check_document(p.SITE, s, ""))
        self.assertFalse(wrong(html))
        self.assertTrue(wrong(html.replace("0.3.0", "0.3.1") + "<h4>Other</h4>0.3.0"))

    @patch.dict(p.PULLS, {"a/b/pull/42": "open"}, clear=True)
    @patch.dict(p.RELEASES, {"test": ("v1", True)}, clear=True)
    def test_merged_and_promoted_prerelease(self):
        def fake(url):
            if "/pulls/" in url:
                return {"merged_at": "today", "state": "closed"}
            return [{"draft": True}, {"draft": False, "tag_name": "v1", "prerelease": False}]
        errors = list(p.remote_checks(fake))
        self.assertEqual(len(errors), 2)
        self.assertIn("merged", errors[0])
        self.assertIn("prerelease", errors[1])

    @patch.dict(p.PULLS, {}, clear=True)
    @patch.dict(p.RELEASES, {"open-shadow-ai": ("kit", True)}, clear=True)
    def test_linux_kit_and_displayed_application_are_checked_separately(self):
        kit = {"draft": False, "tag_name": "kit", "prerelease": True}
        app = {"draft": False, "tag_name": "v0.3.0", "prerelease": True}
        self.assertEqual(list(p.remote_checks(lambda _: [kit, app])), [])
        self.assertIn("application", next(p.remote_checks(lambda _: [kit])))
        self.assertIn("application", next(p.remote_checks(lambda _: [kit, dict(app, prerelease=False)])))
        self.assertIn("kit", next(p.remote_checks(lambda _: [app])))

    @patch("profile_freshness.time.sleep")
    @patch("profile_freshness.urlopen")
    def test_rate_limit_has_a_bounded_retry(self, get, sleep):
        get.side_effect = HTTPError(p.API, 429, "retry", {"Retry-After": "3"}, None)
        with self.assertRaisesRegex(p.Unavailable, "429"):
            p.fetch(p.API)
        self.assertEqual(get.call_count, 3)
        self.assertEqual(sleep.call_count, 2)

    @patch.dict("os.environ", {"GH_TOKEN": "fixture"})
    @patch("profile_freshness.urlopen")
    def test_forbidden_is_inconclusive_and_pages_never_get_the_token(self, get):
        get.side_effect = HTTPError(p.SITE, 403, "quota", {"X-RateLimit-Remaining": "0"}, None)
        with self.assertRaisesRegex(p.Unavailable, "403"):
            p.fetch(p.SITE)
        self.assertEqual(get.call_count, 1)
        self.assertNotIn("Authorization", get.call_args.args[0].headers)

    def test_selected_work_must_link_to_evidence_in_each_language(self):
        for name, locale in p.LOCALES.items():
            source = Path(name).read_text(encoding="utf-8")
            self.assertEqual(list(p.check_document(name, source, locale)), [])
            for url in p.ENGINEERING_LINKS | p.demo_links(locale) | {p.USER + "AnswerLineage"}:
                with self.subTest(page=name, url=url):
                    errors = list(p.check_document(name, source.replace(url, "missing"), locale))
                    self.assertTrue(any(url in e for e in errors))

    def test_fork_and_upstream_are_separate(self):
        fork = "https://github.com/luk3skyw4lker/mcp-toolbox/pull/1"
        upstream = "https://github.com/googleapis/mcp-toolbox/pull/4851"
        for name, locale in p.LOCALES.items():
            text = Path(name).read_text(encoding="utf-8")
            swapped = text.replace(fork, "TEMP").replace(upstream, fork).replace("TEMP", upstream)
            errors = list(p.check_document(name, swapped, locale))
            for url in (upstream, fork):
                self.assertTrue(any("move " + url in msg for msg in errors))

    def test_portfolio_fragment_on_both_sides(self):
        for name, lang in p.LOCALES.items():
            base = p.SITE + lang
            target = base + "#portfolio"
            self.assertTrue(any(target in e for e in p.check_document(name, "", lang)))
            md = f"[All]({target})"
            self.assertFalse(any(target in e for e in p.check_document(name, md, lang)))
            self.assertTrue(any("anchor" in e for e in p.check_document(base, "", lang)))
            page = '<section id="portfolio"></section>'
            self.assertFalse(any("anchor" in e for e in p.check_document(base, page, lang)))
