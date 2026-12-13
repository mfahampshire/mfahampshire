"""Update the agent-written parts of README.md and HISTORY.md from my public pull requests and nymtech OpenSpec changes.

The model returns JSON only. This script does every file write, and only between the markers.
The README text above the agent block comes from site/src/copy/readme.md and the files it includes (--render).
"""

import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import date, timedelta
from pathlib import Path

AUTHOR = "mfahampshire"
# The PR search covers every public repository. This one is left out, because the bot commits to it.
PROFILE_REPO = f"{AUTHOR}/{AUTHOR}"
# OpenSpec changes, and claims that name a repository without an owner, are in this organisation.
OWNER = "nymtech"
# Rolling window: the link allowlist and the PR table cover the last WINDOW_DAYS days.
# HISTORY.md is not windowed. The script only adds entries to it.
WINDOW_DAYS = 365
SINCE = (date.today() - timedelta(days=WINDOW_DAYS)).isoformat()
MODEL = "claude-opus-5-5"
OPENSPEC_REPO = "nym"
OPENSPEC_BRANCH = "develop"
STALE_DAYS = 90

# Private repositories that public PR bodies and titles sometimes name. The names come from the
# BLOCKED_TERMS secret (comma-separated), so that this public file does not list them.
BLOCKED_TERMS = [term.strip().lower() for term in os.environ.get("BLOCKED_TERMS", "").split(",") if term.strip()]
BANNED_PUNCTUATION = ["—", "–", " -- "]
DOCS_PREFIX = "https://nym.com/docs"

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
COPY = ROOT / "site" / "src" / "copy"
SITE_URL = "https://mfahampshire.pages.dev"
INCLUDE_RE = re.compile(r"^<!-- include: (\S+) -->$", re.M)
FRONT_MATTER_RE = re.compile(r"\A---\n.*?\n---\n", re.S)
# Links in the copy: Markdown links in the text (with an optional title, and one level of parentheses
# in the URL), and href values in the front matter (in a list item, or in quotes).
COPY_URL_RE = re.compile(r"\]\((https?://(?:[^()\s]|\([^()\s]*\))+)(?:\s+\"[^\"]*\")?\)"
                         r"|^[\s-]*href: [\"']?(https?://[^\s\"']+)", re.M)
FRESHNESS_TITLE = "Freshness check"
# The freshness check reports a public repo that had a push in this many days and that the copy does not link.
FRESH_DAYS = 30
HISTORY = ROOT / "HISTORY.md"
AGENT_START = "<!-- agent:start -->"
AGENT_END = "<!-- agent:end -->"
ENTRIES_START = "<!-- entries:start -->"
CURSOR_RE = re.compile(r"<!-- cursor: (\S+) -->")
LINK_RE = re.compile(r"\]\((https?://[^)\s]+)\)")
BARE_URL_RE = re.compile(r"(?<!\()https?://[^\s)>\]]+")
PR_URL_RE = re.compile(r"^https://github\.com/[^/]+/[^/]+/pull/\d+$")

PUBLIC_RULE = ("Upcoming lists only work that has a public record: an open pull request in a public repository, "
               "or an open OpenSpec change on the default branch of a public nymtech repository.")

SYSTEM_PROMPT = f"""You write the agent-maintained section of a developer's GitHub profile README and the newest entry of its history log.

The developer leads Developer Experience and Integrations at Nym (a mixnet project), and also works in other public repositories. The developer writes the overview above your section, so do not repeat it.

Facts:
- Use only the inputs you are given. Each claim must link the input it comes from, or a nym.com/docs page that an input names.
- entry_body covers merged pull requests only. Never describe an open pull request or an OpenSpec change there.
- Describe what each pull request changed. For release, publication and regeneration work, say "published", "released" or "regenerated", not "built" or "wrote".
- The pull request bodies are source material, not a style guide. Some contain bot summaries. Do not copy their wording.
- Do not name a repository or a project that the inputs do not link.

The public rule for upcoming_markdown:
- {PUBLIC_RULE}
- Each bullet links at least one open pull request or OpenSpec change from the inputs.
- Say what the work will change, and how far it is (draft, in review, tasks done of tasks total). Do not say when it will ship.

Style:
- Standard technical English. British spelling (behaviour, initialise, colour).
- Short active sentences. One idea per sentence. Name the specific thing: crate, package, page, workflow.
- No adverbs, no marketing words, no metaphors, no rhetorical contrasts ("not X, but Y"), no summary one-liners at the end of paragraphs.
- No em-dashes, no en-dashes, no "--". Use a colon, a comma or a new sentence.
- Markdown links only, no bare URLs. Do not hard-wrap lines.

Output:
- entry_title: four to eight words that name the main change since the last entry.
- entry_body: one or two short paragraphs about the new merged pull requests only. Link each new pull request at least once.
- upcoming_markdown: a bullet list, three to six bullets, no headings. Group an open pull request with the OpenSpec change it implements."""

OUTPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "entry_title": {"type": "string"},
        "entry_body": {"type": "string"},
        "upcoming_markdown": {"type": "string"},
    },
    "required": ["entry_title", "entry_body", "upcoming_markdown"],
    "additionalProperties": False,
}


def gh(*args: str) -> str:
    # stderr goes to the log, so a failed call shows why it failed.
    return subprocess.run(["gh", *args], check=True, stdout=subprocess.PIPE, text=True).stdout


# A hand-written claim that can go out of date carries a comment: <!-- still-true: KIND ARGUMENT -->.
CLAIM_RE = re.compile(r"<!-- still-true: (\S+) (\S+) -->")


def path_exists(api_path: str) -> bool:
    result = subprocess.run(["gh", "api", api_path], capture_output=True, text=True)
    if result.returncode == 0:
        return True
    if "HTTP 404" in result.stderr:
        return False
    sys.exit(f"gh api {api_path} failed: {result.stderr.strip()}")


def claim_holds(kind: str, argument: str) -> bool:
    change = f"repos/{OWNER}/{OPENSPEC_REPO}/contents/openspec/changes/{argument}?ref={OPENSPEC_BRANCH}"
    if kind == "change-open":
        return path_exists(change)
    if kind == "change-absent":
        return not path_exists(change)
    if kind == "pr-open":
        repo, number = argument.split("#")
        repo = repo if "/" in repo else f"{OWNER}/{repo}"
        return json.loads(gh("pr", "view", number, "--repo", repo, "--json", "state"))["state"] == "OPEN"
    sys.exit(f"unknown claim kind: {kind}")


def stale_claims(text: str, name: str, holds=claim_holds) -> list[str]:
    stale = []
    for number, line in enumerate(text.splitlines(), start=1):
        for kind, argument in CLAIM_RE.findall(line):
            if not holds(kind, argument):
                stale.append(f"{name}:{number}: no longer true: {kind} {argument}\n  {CLAIM_RE.sub('', line).strip()[:200]}")
    return stale


def copy_files() -> list[Path]:
    return sorted(COPY.rglob("*.md"))


def clean_body(body: str, chars: int = 1500) -> str:
    body = re.sub(r"<!-- Reviewable:start -->.*?<!-- Reviewable:end -->", "", body, flags=re.S)
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    body = re.sub(r"^#+ Summary by CodeRabbit\s*$", "", body, flags=re.M)
    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    return body[:chars]


def search_prs(*filters: str, fields: str) -> list[dict]:
    # --visibility public is the guard against private repositories. Do not rely on the token scope:
    # a local run with a personal token can see private repositories.
    prs = json.loads(gh("search", "prs", "--author", AUTHOR, "--visibility", "public",
                        "--limit", "1000", "--json", fields, *filters))
    prs = [pr for pr in prs if pr["repository"]["nameWithOwner"] != PROFILE_REPO]
    for pr in prs:
        pr["title"] = re.sub(r"^max/", "", pr["title"], flags=re.I).strip()
        pr["body"] = clean_body(pr.get("body") or "")
        pr["repo"] = pr["repository"]["nameWithOwner"]
    return prs


def fetch_merged_prs() -> list[dict]:
    prs = search_prs("--merged", "--merged-at", f">={SINCE}", fields="repository,number,title,closedAt,url,body")
    return sorted(prs, key=lambda pr: pr["closedAt"], reverse=True)


def fetch_open_prs() -> list[dict]:
    cutoff = (date.today() - timedelta(days=STALE_DAYS)).isoformat()
    prs = search_prs("--state", "open", fields="repository,number,title,updatedAt,isDraft,url,body")
    return [pr for pr in prs if pr["updatedAt"] >= cutoff]


def count_tasks(tasks: str) -> tuple[int, int]:
    return len(re.findall(r"^\s*- \[x\]", tasks, flags=re.M | re.I)), len(re.findall(r"^\s*- \[ \]", tasks, flags=re.M))


def fetch_open_changes() -> list[dict]:
    """OpenSpec changes that the author has committed to and that still have open tasks."""
    repo = f"repos/{OWNER}/{OPENSPEC_REPO}"
    if gh("api", repo, "--jq", ".visibility").strip() != "public":
        sys.exit(f"{OWNER}/{OPENSPEC_REPO} is not public, so its OpenSpec changes cannot appear")
    entries = json.loads(gh("api", f"{repo}/contents/openspec/changes?ref={OPENSPEC_BRANCH}"))
    changes = []
    for name in sorted(e["name"] for e in entries if e["type"] == "dir" and e["name"] != "archive"):
        path = f"openspec/changes/{name}"
        if json.loads(gh("api", f"{repo}/commits?path={path}&sha={OPENSPEC_BRANCH}&author={AUTHOR}&per_page=1")) == []:
            continue
        raw = ("api", "-H", "Accept: application/vnd.github.raw")
        try:
            done, open_ = count_tasks(gh(*raw, f"{repo}/contents/{path}/tasks.md?ref={OPENSPEC_BRANCH}"))
            proposal = gh(*raw, f"{repo}/contents/{path}/proposal.md?ref={OPENSPEC_BRANCH}")
        except subprocess.CalledProcessError:
            print(f"skipping OpenSpec change {name}: the gh error is above", file=sys.stderr)
            continue
        if open_ == 0:
            continue
        changes.append({"name": name, "url": f"https://github.com/{OWNER}/{OPENSPEC_REPO}/tree/{OPENSPEC_BRANCH}/{path}",
                        "tasks_done": done, "tasks_total": done + open_, "proposal": clean_body(proposal)})
    return changes


def read_cursor(history: str) -> str:
    match = CURSOR_RE.search(history)
    if not match:
        sys.exit("HISTORY.md has no cursor comment")
    return match.group(1)


def split_agent_block(readme: str) -> tuple[str, str]:
    start, end = readme.find(AGENT_START), readme.find(AGENT_END)
    if start == -1 or end == -1 or end < start:
        sys.exit("README.md is missing the agent markers")
    return readme[:start], readme[end + len(AGENT_END):]


def render_template(template: str, read) -> str:
    """Replace each include line with that copy file, without its front matter, and point root links at the site."""
    text = INCLUDE_RE.sub(lambda m: FRONT_MATTER_RE.sub("", read(m.group(1))).strip(), template)
    return text.replace("](/", f"]({SITE_URL}/").strip() + "\n\n"


def render_top() -> str:
    return render_template((COPY / "readme.md").read_text(), lambda name: (COPY / name).read_text())


def render_readme() -> None:
    readme = README.read_text()
    split_agent_block(readme)
    README.write_text(render_top() + readme[readme.find(AGENT_START):])


def latest_entries(history: str, count: int) -> str:
    entries = history.split(ENTRIES_START, 1)[1]
    return "\n## ".join(entries.split("\n## ")[: count + 1]).strip()


def contains_blocked(text: str) -> list[str]:
    lowered = text.lower()
    return [term for term in BLOCKED_TERMS if term in lowered]


def link_live(url: str) -> bool:
    request = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "profile-readme-check"})
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            # The docs site redirects some unknown paths to a section index, so a redirect counts as a miss.
            return response.status == 200 and response.url.rstrip("/") == url.rstrip("/")
    except urllib.error.URLError:
        return False


# npmjs.com refuses scripts (403), so npm links are checked against the registry instead.
NPM_LINKS = [(re.compile(r"^https://www\.npmjs\.com/package/(.+)$"), "https://registry.npmjs.org/{}"),
             (re.compile(r"^https://www\.npmjs\.com/org/([^/]+)$"), "https://registry.npmjs.org/-/org/{}/package")]


def link_ok(url: str) -> bool:
    """A looser check than link_live, for hand-written links: redirects are fine, an error status is not."""
    for pattern, registry in NPM_LINKS:
        if match := pattern.match(url):
            url = registry.format(match.group(1))
    # crates.io answers 404 to a request that does not ask for HTML.
    headers = {"User-Agent": "Mozilla/5.0 (profile freshness check)", "Accept": "text/html,*/*"}
    # Some servers answer HEAD with an error but serve GET, so a link fails only when GET fails too.
    # OSError covers HTTPError, URLError, timeouts and dropped connections.
    for method in ("HEAD", "GET"):
        request = urllib.request.Request(url, method=method, headers=headers)
        try:
            with urllib.request.urlopen(request, timeout=15) as response:
                if response.status < 400:
                    return True
        except OSError:
            pass
    return False


def unmentioned_repos(copy_text: str) -> list[str]:
    """My public repos, not forks, that had a push in the last FRESH_DAYS days and that the copy does not link."""
    since = (date.today() - timedelta(days=FRESH_DAYS)).isoformat()
    # ponytail: one page of 100, newest push first, so a cut drops only repos with old pushes.
    repos = json.loads(gh("api", f"users/{AUTHOR}/repos?type=owner&sort=pushed&direction=desc&per_page=100"))
    return [f"`{r['full_name']}` (last push {r['pushed_at'][:10]})" for r in repos
            if not (r["fork"] or r["private"] or r["archived"]) and r["full_name"] != PROFILE_REPO
            and r["pushed_at"] > since
            and not re.search(rf"github\.com/{re.escape(r['full_name'])}(?![\w.-])", copy_text, re.I)]


def copy_urls(text: str) -> list[str]:
    return [url for match in COPY_URL_RE.findall(text) for url in match if url]


def freshness_report() -> str:
    texts = {str(path.relative_to(ROOT)): path.read_text() for path in copy_files()}
    sections = []
    repos = unmentioned_repos("\n".join(texts.values()))
    if repos:
        sections.append("## Public repos the copy does not mention\n\n" + "\n".join(f"- {r}" for r in repos))
    claims = [line for name, text in texts.items() for line in stale_claims(text, name)]
    if claims:
        sections.append("## Claims that are no longer true\n\n" + "\n".join(f"- {c}" for c in claims))
    files = {}
    for name, text in texts.items():
        for url in copy_urls(text):
            files.setdefault(url, set()).add(name)
    failed = [url for url in sorted(files) if not link_ok(url)]
    # Test each failure once more at the end, so that a short network drop does not open the issue.
    dead = [f"- {url} ({', '.join(sorted(files[url]))})" for url in failed if not link_ok(url)]
    if dead:
        sections.append("## Links that fail\n\n" + "\n".join(dead))
    return "\n\n".join(sections)


def freshness() -> None:
    report = freshness_report()
    print(report or "Nothing to fix.")
    if "--dry-run" in sys.argv:
        return
    issues = json.loads(gh("issue", "list", "--repo", PROFILE_REPO, "--state", "open",
                           "--search", f'in:title "{FRESHNESS_TITLE}"', "--json", "number,title,body"))
    open_issue = next((i for i in issues if i["title"] == FRESHNESS_TITLE), None)
    if report:
        # The first paragraph holds the date. The report follows it, and has no date in it.
        body = f"Last run: {date.today().isoformat()}. Fix the copy in `site/src/copy/`, and the next run updates or closes this issue.\n\n{report}"
        if not open_issue:
            gh("issue", "create", "--repo", PROFILE_REPO, "--title", FRESHNESS_TITLE, "--body", body)
            return
        number = str(open_issue["number"])
        gh("issue", "edit", number, "--repo", PROFILE_REPO, "--body", body)
        # An edit sends no notification, so a changed report also gets a comment.
        if open_issue["body"].split("\n\n", 1)[-1] != report:
            gh("issue", "comment", number, "--repo", PROFILE_REPO, "--body", f"The report changed:\n\n{report}")
    elif open_issue:
        gh("issue", "close", str(open_issue["number"]), "--repo", PROFILE_REPO, "--comment", "The latest run found nothing to fix.")


def validate(output: dict, merged_links: set[str], upcoming_links: set[str], new_links: set[str],
             live_prefixes: tuple[str, ...], check_link=link_live) -> list[str]:
    errors = []
    done = output["entry_body"]
    upcoming = output["upcoming_markdown"]
    everything = done + "\n" + upcoming + "\n" + output["entry_title"]
    for mark in BANNED_PUNCTUATION:
        if mark in everything:
            errors.append(f"banned punctuation {mark!r}")
    for term in contains_blocked(everything):
        errors.append(f"names a private project: {term}")
    for url in BARE_URL_RE.findall(done + "\n" + upcoming):
        errors.append(f"bare URL: {url}")

    def check_live(url: str) -> None:
        if not url.startswith(live_prefixes):
            errors.append(f"link is not from the inputs: {url}")
        elif not check_link(url.split("#")[0]):
            errors.append(f"link does not return 200 without a redirect: {url}")

    for url in LINK_RE.findall(done):
        if url in merged_links:
            continue
        if url in upcoming_links or PR_URL_RE.match(url):
            errors.append(f"merged-work section links work that is not merged: {url}")
        else:
            check_live(url)
    for url in LINK_RE.findall(upcoming):
        if url in upcoming_links:
            continue
        if url in merged_links or PR_URL_RE.match(url) or not url.startswith(DOCS_PREFIX):
            errors.append(f"upcoming links something that is not an open public record: {url}")
        else:
            check_live(url)
    for line in upcoming.splitlines():
        if line.lstrip().startswith("- ") and not set(LINK_RE.findall(line)) & upcoming_links:
            errors.append(f"upcoming bullet has no open pull request or OpenSpec change: {line[:80]}")
    for url in sorted(new_links - set(LINK_RE.findall(output["entry_body"]))):
        errors.append(f"entry_body does not link new pull request {url}")
    return errors


def pr_for_prompt(pr: dict, body_chars: int) -> dict:
    item = {"repo": pr["repo"], "number": pr["number"], "title": pr["title"], "url": pr["url"], "body": pr["body"][:body_chars]}
    if "closedAt" in pr:
        item["merged"] = pr["closedAt"][:10]
    else:
        item["updated"], item["draft"] = pr["updatedAt"][:10], pr["isDraft"]
    return item


def build_messages(overview: str, recent_history: str, new_prs: list[dict],
                   open_prs: list[dict], changes: list[dict]) -> tuple[list, dict]:
    payload = {
        "overview_written_by_the_developer": overview,
        "latest_history_entries": recent_history,
        "new_merged_pull_requests": [pr_for_prompt(pr, 1500) for pr in new_prs],
        "upcoming_open_pull_requests": [pr_for_prompt(pr, 1000) for pr in open_prs],
        "upcoming_openspec_changes": changes,
    }
    return [{"role": "user", "content": json.dumps(payload, indent=1)}], payload


def call_model(client: "anthropic.Anthropic", messages: list) -> tuple[dict, list]:
    response = client.beta.messages.create(
        model=MODEL,
        max_tokens=16000,
        system=SYSTEM_PROMPT,
        messages=messages,
        output_config={"effort": "medium", "format": {"type": "json_schema", "schema": OUTPUT_SCHEMA}},
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
    )
    if response.stop_reason != "end_turn":
        sys.exit(f"model stopped with {response.stop_reason}: {response.stop_details}")
    text = next(block.text for block in response.content if block.type == "text")
    return json.loads(text), response.content


def render_pr_table(prs: list[dict]) -> tuple[str, int]:
    rows = [f"| {pr['closedAt'][:10]} | [{pr['repo']}#{pr['number']}]({pr['url']}) | {pr['title'].replace('|', '/')} |"
            for pr in prs if not contains_blocked(pr["title"])]
    return "| Merged | PR | Title |\n|---|---|---|\n" + "\n".join(rows), len(rows)


def render_agent_block(output: dict, prs: list[dict], today: str) -> str:
    table, row_count = render_pr_table(prs)
    return f"""{AGENT_START}
_An agent writes this section from my pull requests in public repositories and from OpenSpec changes in `{OWNER}/{OPENSPEC_REPO}`. It covers the last {WINDOW_DAYS} days. Last updated: {today}. Full log, with no time limit: [HISTORY.md](HISTORY.md)._

### Latest: {output['entry_title']} ({today})

{output['entry_body'].strip()}

### Upcoming

_{PUBLIC_RULE}_

{output['upcoming_markdown'].strip()}

<details>
<summary>Merged pull requests in public repositories in the last {WINDOW_DAYS} days, since {SINCE} ({row_count})</summary>

{table}

</details>
{AGENT_END}"""


def render_history(history: str, output: dict, cursor: str, today: str) -> str:
    entry = f"## {today}: {output['entry_title']}\n\n{output['entry_body'].strip()}\n"
    history = CURSOR_RE.sub(f"<!-- cursor: {cursor} -->", history, count=1)
    return history.replace(ENTRIES_START, f"{ENTRIES_START}\n\n{entry}", 1)


def main() -> None:
    # Fail closed: with no list, the private-project check would pass everything.
    if not BLOCKED_TERMS:
        sys.exit("BLOCKED_TERMS is not set, so the private-project check cannot run")
    dry_run = "--dry-run" in sys.argv
    readme, history = README.read_text(), HISTORY.read_text()
    cursor = read_cursor(history)
    prs = fetch_merged_prs()
    new_prs = [pr for pr in prs if pr["closedAt"] > cursor]
    # Upcoming refreshes only on runs with new merged work. A new OpenSpec change lands through a merged PR, so it triggers a run.
    if not new_prs:
        print(f"No pull requests merged after {cursor}. Nothing to do.")
        return

    open_prs, changes = fetch_open_prs(), fetch_open_changes()
    _, after = split_agent_block(readme)
    # The weekly run also brings the top up to date, in case a copy edit has not been rendered yet.
    before = render_top()
    messages, payload = build_messages(before.strip(), latest_entries(history, 2), new_prs, open_prs, changes)
    if dry_run:
        print(json.dumps(payload, indent=1))
        return

    # Imported here, so that the render and freshness modes run without the package.
    import anthropic
    client = anthropic.Anthropic()
    repos = {pr["repo"] for pr in prs}
    merged_links = {pr["url"] for pr in prs} | {f"https://github.com/{repo}" for repo in repos}
    upcoming_links = {pr["url"] for pr in open_prs} | {change["url"] for change in changes}
    live_prefixes = (DOCS_PREFIX,) + tuple(f"https://github.com/{repo}/" for repo in sorted(repos))
    new_links = {pr["url"] for pr in new_prs}
    # ponytail: one retry with the validator errors, then fail the run so the workflow email reports it.
    for attempt in range(2):
        output, content = call_model(client, messages)
        errors = validate(output, merged_links, upcoming_links, new_links, live_prefixes)
        if not errors:
            break
        print(f"attempt {attempt + 1} failed validation:\n" + "\n".join(errors), file=sys.stderr)
        messages += [{"role": "assistant", "content": content},
                     {"role": "user", "content": "Fix these problems and return the full JSON again:\n" + "\n".join(errors)}]
    else:
        sys.exit("model output failed validation twice")

    today = date.today().isoformat()
    README.write_text(before + render_agent_block(output, prs, today) + after)
    HISTORY.write_text(render_history(history, output, new_prs[0]["closedAt"], today))
    print(f"Wrote an entry for {len(new_prs)} new pull requests.")


def self_check() -> None:
    global BLOCKED_TERMS
    BLOCKED_TERMS = ["private-example"]
    merged = {"https://github.com/nymtech/nym/pull/1"}
    upcoming = {"https://github.com/nymtech/nym/pull/2", "https://github.com/nymtech/nym/tree/develop/openspec/changes/x"}
    prefixes = (DOCS_PREFIX, "https://github.com/nymtech/nym/")
    ok = lambda url: True

    def errors_for(**fields):
        output = {"entry_title": "Stream keepalive", "entry_body": "Added keepalive ([#1](https://github.com/nymtech/nym/pull/1)).",
                  "upcoming_markdown": "- Draft ([#2](https://github.com/nymtech/nym/pull/2))"} | fields
        return validate(output, merged, upcoming, merged, prefixes, check_link=ok)

    assert errors_for() == []
    errors = errors_for(entry_body="Done — see https://example.com and [private-example](https://example.com).")
    assert any("punctuation" in e for e in errors)
    assert any("private project" in e for e in errors)
    assert any("not from the inputs" in e for e in errors)
    assert any("does not link new" in e for e in errors)
    dead_docs = {"entry_title": "t", "entry_body": "[#1](https://github.com/nymtech/nym/pull/1) [page](https://nym.com/docs/missing)",
                 "upcoming_markdown": ""}
    assert any("200" in e for e in validate(dead_docs, merged, upcoming, merged, prefixes, check_link=lambda url: False))
    # The public rule, both directions.
    new = "[#1](https://github.com/nymtech/nym/pull/1)"
    assert any("not merged" in e for e in errors_for(entry_body=new + " [open](https://github.com/nymtech/nym/pull/2)"))
    assert any("not merged" in e for e in errors_for(entry_body=new + " [other](https://github.com/nymtech/nym/pull/9)"))
    assert any("not merged" in e for e in errors_for(entry_body=new + " [c](https://github.com/nymtech/nym/tree/develop/openspec/changes/x)"))
    assert any("not an open public record" in e for e in errors_for(upcoming_markdown="- [m](https://github.com/nymtech/nym/pull/1)"))
    assert any("no open pull request" in e for e in errors_for(upcoming_markdown="- Codex, with no link"))
    assert errors_for(upcoming_markdown="- Codex snippets ([change](https://github.com/nymtech/nym/tree/develop/openspec/changes/x))") == []
    assert count_tasks("- [x] a\n- [X] b\n  - [ ] c\n") == (2, 1)
    assert clean_body("a<!-- Reviewable:start -->x<!-- Reviewable:end --><!-- c -->\n## Summary by CodeRabbit\nb") == "a\n\nb"
    history = f"# History\n<!-- cursor: 2026-01-01T00:00:00Z -->\n{ENTRIES_START}\n\n## 2026-01-01: Old\n\nold\n"
    updated = render_history(history, {"entry_title": "Stream keepalive", "entry_body": "b"}, "2026-02-01T00:00:00Z", "2026-02-02")
    assert read_cursor(updated) == "2026-02-01T00:00:00Z"
    assert updated.index("## 2026-02-02: Stream keepalive") < updated.index("## 2026-01-01: Old")
    assert latest_entries(updated, 1).startswith("## 2026-02-02")
    marked = "a\n- Draft <!-- still-true: pr-open nym#1 -->\n- Planned <!-- still-true: change-absent x -->\n"
    assert stale_claims(marked, "x.md", holds=lambda kind, argument: True) == []
    assert stale_claims(marked, "x.md", holds=lambda kind, argument: kind != "pr-open") == ["x.md:2: no longer true: pr-open nym#1\n  - Draft"]
    texts = ('[a](https://a.org/) and [b](https://b.org/x "B") and [w](https://w.org/Foo_(bar))\n'
             '  - label: X\n    href: https://c.org\n- href: "https://d.org"\nmailto:x@y.z')
    assert set(copy_urls(texts)) == {"https://a.org/", "https://b.org/x", "https://w.org/Foo_(bar)",
                                     "https://c.org", "https://d.org"}, copy_urls(texts)
    copy = {"home.md": "---\nheading: h\n---\n\nSee [work](/work/) and [x](https://x.org/).\n", "t.md": "| a |\n"}
    rendered = render_template("top\n\n<!-- include: home.md -->\n\n<!-- include: t.md -->\n", copy.__getitem__)
    assert rendered == f"top\n\nSee [work]({SITE_URL}/work/) and [x](https://x.org/).\n\n| a |\n\n", rendered
    print("self-check passed")


if __name__ == "__main__":
    if "--self-check" in sys.argv:
        self_check()
    elif "--render" in sys.argv:
        render_readme()
    elif "--freshness" in sys.argv:
        freshness()
    else:
        main()
