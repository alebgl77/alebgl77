"""Read-only weekly check. Run from repository root with Python 3.10+.

When this fails, inspect the linked source, edit the affected translations
and update the reviewed baseline here only after verifying the change.
No date, profile content or pull request is ever edited by this script.
"""
import json
import os
import re
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API = "https://api.github.com/repos/"
USER = "https://github.com/alebgl77/"
SITE = "https://alebgl77.github.io/"
LOCALES = {"README.md": "", "README.fr.md": "fr/", "README.es.md": "es/"}
CASES = {"": "document-assistant.md", "fr/": "assistant-documentaire.fr.md",
         "es/": "asistente-documental.es.md"}
PROFILE = USER + "alebgl77/blob/main/"
# Include closed-but-cherry-picked Claude SEO separately from merged work.
OTEL = "open-telemetry/semantic-conventions-genai/pull/"
PULLS = {
    OTEL + "516": "merged",
    OTEL + "900": "merged",
    "google/agentmesh/pull/1123": "merged",
    "grafana/plugin-tools/pull/2830": "merged",
    "grafana/plugin-tools/pull/2841": "merged",
    "langchain-ai/openwiki/pull/818": "merged",
    "LibreChat-AI/LibreChat/pull/15046": "merged",
    "open-telemetry/semantic-conventions-conformance/pull/504": "merged",
    "affaan-m/agentshield/pull/123": "merged",
    "open-telemetry/semantic-conventions-genai/pull/864": "merged",
    "open-telemetry/semantic-conventions-conformance/pull/696": "merged",
    "luk3skyw4lker/mcp-toolbox/pull/1": "merged",
    "google/elephant-goldfish-model/pull/681": "merged",
    "hashgraph-online/awesome-ai-plugins/pull/1814": "merged",
    "adriannovegil/awesome-observability/pull/114": "merged",
    "punkpeye/awesome-mcp-servers/pull/10642": "merged",
    "googleapis/mcp-toolbox/pull/4851": "open",
    "googleapis/mcp-toolbox/pull/4855": "open",
    "AgriciDaniel/claude-seo/pull/285": "closed",
    "open-telemetry/opentelemetry-python-genai/pull/1298": "merged",
    "vllm-project/vllm/pull/69268": "open",
}
# GitHub release list order, including previews. A new release triggers
# review even when the site only describes a pilot or study, not its tag.
RELEASES = {
    "VerifyLoop": ("study-01", False),
    "ai-factory": ("v1.3.0", False),
    "grafana-llmops-forge": ("v2.0.5", False),
    "open-shadow-ai": ("community-linux-bc8103a934ad-preview.1", True),
    "ftp-deploy-mcp": ("v0.4.0", False),
    "openspanguard": ("v0.1.0", True),
    "tierdecay": ("v0.5.1", False),
    "claude-inc": ("v1.5.1", False),
    "harnessmeter": ("v0.4.0", False),
}
# The Linux kit has its own tag. The profile links to the application it ships.
DISPLAYED_RELEASES = {"open-shadow-ai": ("v0.3.0", True)}
OTHER_PROJECTS = {
    "AnswerLineage",
    "dsh-plugin-otel-genai",
    "generative-engine-monitor",
    "awesome-ai-architect",
    "pilovo",
    "promptor",
    "design-md-viewer",
    "open-fullscreenshot",
}
ENGINEERING_LINKS = {
    "https://github.com/google/agentmesh/issues/1081#issuecomment-7692827236",
    "https://github.com/anthropics/skills/discussions/2376",
    "https://github.com/microsoft/agent-governance-toolkit/issues/4363#issuecomment-7749200663",
    "https://github.com/huggingface/transformers/pull/49043#discussion_r4660684384",
    "https://github.com/TencentCloud/TencentDB-Agent-Memory/issues/2085#issuecomment-7677733989",
}


def demo_links(locale):
    french = locale == "fr/"
    return {
        SITE + "VerifyLoop/challenge.html#" + ("fr/eval" if french else "eval"),
        SITE + "ai-factory/docs/" + ("validation-agent.html" if french else "agent-approval.html"),
        SITE + "claude-inc/missions.html#mission=release",
    }


OPEN = re.compile(r"(?:^### |<h3>)(?:Open pull requests|Pull requests ouvertes|"
                  r"Pull requests abiertas|Propositions en cours de revue|Propuestas en revisión)", re.M)


class Unavailable(Exception):
    """Network failure, not a confirmed change to the profile."""


def fetch(url):
    headers = {"User-Agent": "alebgl77-profile-freshness"}
    if url.startswith(API) and os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    for attempt in range(3):
        wait = 2 ** attempt
        try:
            with urlopen(Request(url, headers=headers), timeout=12) as result:
                data = result.read()
            return json.loads(data) if url.startswith(API) else data.decode()
        except HTTPError as exc:
            reason = f"HTTP {exc.code}"
            if exc.code not in (403, 429, 500, 502, 503, 504):
                break
            retry = exc.headers.get("Retry-After")
            if retry:
                if not retry.isdigit() or int(retry) > 20:
                    break
                wait = max(wait, int(retry))
            elif exc.code == 403 and exc.headers.get("X-RateLimit-Remaining") == "0":
                break
        except (URLError, TimeoutError, OSError, ValueError) as exc:
            reason = type(exc).__name__
        if attempt < 2:
            time.sleep(wait)
    raise Unavailable(f"{url} ({reason}). Check access or rate limits and rerun manually.")


def check_case(name, locale, root=Path(".")):
    path = Path("case-studies") / CASES[locale]
    label = path.as_posix()
    try:
        source = (root / path).read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        yield f"{label} — restore readable UTF-8 case study ({type(exc).__name__})"
        return
    if not re.search(r"^#\s+\S", source, re.M):
        yield f"{label} — restore the case study title"
    links = set(re.findall(r"\[([^]]+)\]\(([^)]+)\)", source))
    languages = {"": "English", "fr/": "Français", "es/": "Español"}
    for other, file in CASES.items():
        if other != locale and (languages[other], file) not in links:
            yield f"{label} — link {languages[other]} to {file}"
    for target in ("../" + name, SITE + locale):
        if not any(url == target for _, url in links):
            yield f"{label} — restore return link to {target}"


def check_document(name, source, locale):
    is_site = name.startswith(SITE)
    if is_site:
        source = re.sub(r"<(?:script|style)\b.*?</(?:script|style)>", "", source, flags=re.S | re.I)
        links = set(re.findall(r'<a\b[^>]*\bhref="([^"]+)"', source))
        required = {"/" + code for code in LOCALES.values()}
    else:
        links = set(re.findall(r"\]\(([^)]+)\)", source))
        required = (set(LOCALES) - {name}) | {SITE + locale}
    case_link = (PROFILE if is_site else "") + "case-studies/" + CASES[locale]
    if case_link not in links:
        yield f"{name} — link the case study for {locale.strip('/') or 'en'} to {case_link}"
    required |= {USER + repo for repo in set(RELEASES) | OTHER_PROJECTS}
    required |= ENGINEERING_LINKS | demo_links(locale)
    if is_site:
        if 'id="portfolio"' not in source:
            yield f"{name} — restore the portfolio anchor"
    else:
        required.add(SITE + locale + "#portfolio")
    required |= {USER + "VerifyLoop/tree/main/study", SITE + "VerifyLoop/",
                 SITE + "ai-factory/?lang=" + ("fr" if locale == "fr/" else "en")}
    for link in sorted(required - links):
        yield f"{name} — restore or review link {link}"

    heading = OPEN.search(source)
    if not heading:
        yield f"{name} — check the open pull requests heading"
    for path, state in PULLS.items():
        url = "https://github.com/" + path
        if url not in links:
            yield f"{name} — missing {url}"
        elif heading and (source.index(url) > heading.start()) != (state == "open"):
            yield f"{name} — move {url} to the correct section ({state})"

    # Validate only versions explicitly displayed in each format.
    skip = {"VerifyLoop", "ai-factory", "openspanguard"}
    for repo, release in RELEASES.items():
        if repo in skip or USER + repo not in links:
            continue
        tag, _ = DISPLAYED_RELEASES.get(repo, release)
        block = next((line for line in source.splitlines() if USER + repo in line), "")
        if is_site:
            block = source.split('href="' + USER + repo + '"', 1)[-1]
            block = re.split(r"</article>|<h4\b|</section>", block, maxsplit=1)[0]
            block = re.sub(r"<[^>]*>", " ", block)
        else:
            block = re.sub(r"\]\([^)]+\)", "]", block)
            if USER + repo + "/releases/tag/" + tag not in links:
                yield f"{name} — check {repo} release link for {tag}"
        if not re.search(r"(?<![\d.])" + re.escape(tag.removeprefix("v")) + r"(?![\d.])", block):
            yield f"{name} — verify displayed version for {repo} against {tag}"


def remote_checks(get):
    for path, expected in PULLS.items():
        item = get(API + path.replace("/pull/", "/pulls/"))
        actual = "merged" if item["merged_at"] else item["state"]
        if actual != expected:
            yield f"https://github.com/{path} changed from {expected} to {actual}. Update contribution sections in all six documents."
    for repo, expected in RELEASES.items():
        items = get(API + "alebgl77/" + repo + "/releases?per_page=30")
        release = next((r for r in items if not r["draft"]), None)
        actual = (release["tag_name"], release["prerelease"]) if release else None
        if actual != expected:
            yield f"{USER}{repo}/releases — reviewed vs live (tag, prerelease) {expected} → {actual}. Review all six documents and the baseline."
        if repo in DISPLAYED_RELEASES:
            displayed = DISPLAYED_RELEASES[repo]
            if not any((r["tag_name"], r["prerelease"]) == displayed for r in items if not r["draft"]):
                yield f"{USER}{repo}/releases — check the displayed application release {displayed}."


def audit(get=fetch):
    for name, locale in LOCALES.items():
        yield from check_case(name, locale)
        try:
            source = Path(name).read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            yield f"{name} — restore readable UTF-8 profile ({type(exc).__name__})"
        else:
            yield from check_document(name, source, locale)
    for locale in LOCALES.values():
        yield from check_document(SITE + locale, get(SITE + locale), locale)
    demos = {SITE + path for path in ("VerifyLoop/", "ai-factory/?lang=en", "ai-factory/?lang=fr")}
    demos.update(url.split("#")[0] for locale in LOCALES.values() for url in demo_links(locale))
    for url in sorted(demos):
        if "<html" not in get(url).lower():
            yield f"{url} — expected an HTML demo"
    get(API + "alebgl77/VerifyLoop/contents/study/README.md")
    yield from remote_checks(get)


def main():
    issues = []
    try:
        issues.extend(audit())
    except Unavailable as exc:
        issues.append(f"Incomplete check — {exc}")
    report = ["## Profile and portfolio freshness", "",
              "Scope — three profile READMEs, three case studies, three published pages, linked PRs, "
              "published releases, language navigation, study and demo links.", ""]
    if issues:
        report += [f"### {len(issues)} checks need attention", ""]
        for item in issues:
            target = item.split(" — ", 1)[0]
            if target in LOCALES or target in {"case-studies/" + f for f in CASES.values()}:
                item = item.replace(target, f"[{target}]({PROFILE}{target})", 1)
            report.append("- " + item)
        report += ["", "Use the linked file or page to correct the affected language. "
                   "For a status or release change, review all three profile READMEs and "
                   "[portfolio pages](https://github.com/alebgl77/alebgl77.github.io) "
                   "before editing PULLS or RELEASES in scripts/profile_freshness.py."]
    else:
        report.append(f"Passed for nine documents, {len(PULLS)} PRs and {len(RELEASES)} release feeds.")
    report += ["", "Read-only check. No edits or review date changes were made."]
    print("\n".join(report))
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as out:
            out.write("\n".join(report) + "\n")
    return int(bool(issues))


if __name__ == "__main__":
    sys.exit(main())
