import json
import re
import urllib.request

USER = "kale7-avjo"
API = "https://api.github.com"


def get(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                               "User-Agent": "scoreboard-bot"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    try:
        repos = get(f"{API}/users/{USER}/repos?per_page=100")
        public_repos = len(repos)
        stars = sum(r.get("stargazers_count", 0) for r in repos)

        submitted = get(f"{API}/search/issues?q=author:{USER}+type:pr")["total_count"]
        merged = get(f"{API}/search/issues?q=author:{USER}+type:pr+is:merged")["total_count"]

        block = (
            "<!-- SCOREBOARD:START -->\n"
            f"**Scoreboard** — Public repos: {public_repos} · Stars: {stars} · "
            f"PRs submitted: {submitted} · PRs merged: {merged}\n\n"
            "Updated automatically every Monday by GitHub Actions.\n"
            "<!-- SCOREBOARD:END -->"
        )

        with open("README.md", "r", encoding="utf-8") as f:
            readme = f.read()

        new_readme = re.sub(
            r"<!-- SCOREBOARD:START -->.*?<!-- SCOREBOARD:END -->",
            block,
            readme,
            flags=re.DOTALL,
        )

        if new_readme != readme:
            with open("README.md", "w", encoding="utf-8") as f:
                f.write(new_readme)
    except Exception:
        pass


if __name__ == "__main__":
    main()
