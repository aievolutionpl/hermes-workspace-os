"""Check that pinned GitHub file links in a Markdown catalog still resolve."""
import re
import sys
import time
import urllib.error
import urllib.request

BLOB = re.compile(r"https://github\.com/([^/\s)]+)/([^/\s)]+)/blob/([0-9a-f]{40})/([^\s)#]+)")


def status(url):
    request = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "agent-workspace-link-check"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                return response.status
        except urllib.error.HTTPError as exc:
            if exc.code not in (429, 500, 502, 503, 504):
                return exc.code
        except (urllib.error.URLError, TimeoutError):
            pass
        time.sleep(2 * (attempt + 1))
    return "unreachable"


def main(path):
    text = open(path, encoding="utf-8").read()
    links = sorted(set(BLOB.findall(text)))
    broken = []
    for owner, repo, commit, file in links:
        raw = f"https://raw.githubusercontent.com/{owner}/{repo}/{commit}/{file}"
        code = status(raw)
        if code != 200:
            broken.append(f"{code} https://github.com/{owner}/{repo}/blob/{commit}/{file}")
    print(f"checked {len(links)} pinned links, {len(broken)} broken")
    for line in broken:
        print(line)
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
