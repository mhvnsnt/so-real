#!/usr/bin/env python3
"""Land AGENT-PING.md in mhvnsnt/so-real: branch -> PR -> merge -> verify main size+SHA. Additions only."""
import base64, hashlib, json, sys, time, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

REPO = "/repos/mhvnsnt/so-real"
BRANCH = "agent-ping-20261220"
LOCAL = "/home/hatch/workspace/so-real-ping-20261220/AGENT-PING.md"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        raise RuntimeError("redirect refused")

def call(method, path, data=None):
    for attempt in range(4):
        req = urllib.request.Request("https://api.github.com" + path, method=method,
            data=json.dumps(data).encode() if data is not None else None)
        req.add_header("Accept", "application/vnd.github+json")
        req.add_header("X-GitHub-Api-Version", "2022-11-28")
        req.add_header("User-Agent", "Muse-GitHub-Api")
        if data is not None:
            req.add_header("Content-Type", "application/json")
        add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
        try:
            with urllib.request.build_opener(NoRedirect()).open(req, timeout=120) as resp:
                body = resp.read().decode()
                return resp.status, (json.loads(body) if body else {})
        except urllib.error.HTTPError as e:
            body = e.read().decode(errors="replace")
            if e.code in (502, 503, 504) and attempt < 3:
                time.sleep(15 * (attempt + 1)); continue
            return e.code, {"error": body[:2000]}

data = open(LOCAL, "rb").read()
blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
print("local size", len(data), "blob sha", blob)

s, cur = call("GET", REPO + "/contents/AGENT-PING.md?ref=main")
if s == 200:
    print("AGENT-PING.md already on main", cur.get("sha"), cur.get("size"))
    sys.exit(0)
assert s == 404, (s, cur)

s, main = call("GET", REPO + "/commits/main")
assert s == 200, (s, main)
print("main head", main["sha"])

s, ref = call("POST", REPO + "/git/refs", {"ref": "refs/heads/" + BRANCH, "sha": main["sha"]})
if s not in (200, 201):
    s2, r2 = call("GET", REPO + "/git/ref/heads/" + BRANCH)
    assert s2 == 200, (s, ref, s2, r2)
    print("branch already exists", r2["object"]["sha"])
else:
    print("branch created", BRANCH)

s, cur = call("GET", REPO + "/contents/AGENT-PING.md?ref=" + BRANCH)
body = {"message": "Agent ping 2026-12-20: AGENT-PING.md (message Mars, check storage, push verified, clean duplicates only)",
        "content": base64.b64encode(data).decode(), "branch": BRANCH}
if s == 200 and cur.get("sha"):
    if cur["sha"] == blob:
        print("already identical on branch, skip put")
    else:
        body["sha"] = cur["sha"]
        s, res = call("PUT", REPO + "/contents/AGENT-PING.md", body)
        assert s in (200, 201), (s, res)
        print("put", res["content"]["sha"])
else:
    s, res = call("PUT", REPO + "/contents/AGENT-PING.md", body)
    assert s in (200, 201), (s, res)
    print("put", res["content"]["sha"], "size", len(data))

s, prs = call("GET", REPO + "/pulls?head=mhvnsnt:" + BRANCH + "&state=open")
assert s == 200, (s, prs)
if prs:
    pr = prs[0]; print("existing PR", pr["number"])
else:
    s, pr = call("POST", REPO + "/pulls", {
        "title": "Agent ping 2026-12-20: AGENT-PING.md",
        "head": BRANCH, "base": "main",
        "body": "Mars 2026-12-20 ping through the repos: any agent on another account opening this repo messages Mars/owner in its own chat first (storage status, local unpushed work, blocker), checks storage, pushes all local work PR-only verified on main (size+SHA), then cleans only verified duplicates/rebuildables, never sole copies/checkpoints, and reports in-repo/needs-Mars-input/still-owed counts with percentages. Additions only, 0 deletions. Approval 0/1."})
    assert s in (200, 201), (s, pr)
    print("PR", pr["number"], pr["html_url"])

for _ in range(12):
    s, pr = call("GET", REPO + "/pulls/" + str(pr["number"]))
    print("PR state", pr["state"], "mergeable", pr.get("mergeable"), pr.get("mergeable_state"))
    if pr.get("mergeable") is not None:
        break
    time.sleep(5)
assert pr.get("mergeable"), "PR not mergeable"

# wait for checks, fail on bad
for _ in range(30):
    s, checks = call("GET", REPO + "/commits/" + pr["head"]["sha"] + "/check-runs?per_page=100")
    runs = checks.get("check_runs", []) if s == 200 else []
    print("checks", [(r["name"], r["status"], r["conclusion"]) for r in runs])
    if all(r["status"] == "completed" for r in runs):
        break
    time.sleep(10)
bad = [r["name"] for r in runs if r["conclusion"] in ("failure", "cancelled", "timed_out")]
pending = [r["name"] for r in runs if r["status"] != "completed"]
assert not bad, ("failing checks", bad)
assert not pending, ("pending checks", pending)

s, files = call("GET", REPO + "/pulls/" + str(pr["number"]) + "/files?per_page=100")
print("PR files", [(f["filename"], f["status"], f["deletions"]) for f in files])
assert all(f["status"] != "removed" and f["deletions"] == 0 for f in files), "deletions in PR"

s, merged = call("PUT", REPO + "/pulls/" + str(pr["number"]) + "/merge", {"merge_method": "squash"})
assert s == 200 and merged.get("merged"), (s, merged)
print("merged", merged["sha"])

s, cur = call("GET", REPO + "/contents/AGENT-PING.md?ref=main")
assert s == 200, (s, cur)
ok = cur["sha"] == blob and cur["size"] == len(data)
print("verify main AGENT-PING.md", cur["sha"], cur["size"], "OK" if ok else "MISMATCH")
assert ok
s, main2 = call("GET", REPO + "/commits/main")
print(json.dumps({"pr": pr["number"], "pr_url": pr["html_url"], "merge_sha": merged["sha"],
                  "main_head": main2["sha"], "file_sha": cur["sha"], "file_size": cur["size"]}, indent=1))
