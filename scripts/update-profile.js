const fs = require("node:fs");
const username = "deepesh1singh";
const token = process.env.GITHUB_TOKEN;
if (!token) throw new Error("GITHUB_TOKEN is required");
const headers = {
  Authorization: `Bearer ${token}`,
  Accept: "application/vnd.github+json",
  "X-GitHub-Api-Version": "2022-11-28"
};
async function api(url) {
  const response = await fetch(url, { headers });
  if (!response.ok) throw new Error(`GitHub API ${response.status}: ${url}`);
  return response.json();
}
async function main() {
  const repos = await api(`https://api.github.com/users/${username}/repos?per_page=100&type=owner&sort=updated`);
  const owned = repos.filter(r => !r.fork && !r.archived && !/portfolio/i.test(r.name));
  const all = [];
  let cursor = 0;
  async function worker() {
    while (cursor < owned.length) {
      const repo = owned[cursor++];
      try {
        const commits = await api(`https://api.github.com/repos/${username}/${repo.name}/commits?author=${username}&per_page=3`);
        for (const c of commits) {
          const date = c.commit.author?.date || c.commit.committer?.date;
          if (!date) continue;
          all.push({
            repo: repo.name,
            sha: c.sha.slice(0, 7),
            message: (c.commit.message || "").split("\n")[0].replace(/\|/g, "\\|"),
            date,
            url: c.html_url
          });
        }
      } catch (error) {
        console.warn(`Skipping ${repo.name}: ${error.message}`);
      }
    }
  }
  await Promise.all(Array.from({ length: 8 }, worker));
  all.sort((a, b) => new Date(b.date) - new Date(a.date));
  const rows = all.slice(0, 12).map(c =>
    `| ${c.date.slice(0,10)} | [${c.repo}](https://github.com/${username}/${c.repo}) | [${c.sha}](${c.url}) | ${c.message} |`
  );
  const section = rows.length
    ? `| Date | Repository | Commit | Message |\n|---|---|---|---|\n${rows.join("\n")}`
    : "_No authored commits were returned by the GitHub API for the public repositories._";
  const path = "README.md";
  let readme = fs.readFileSync(path, "utf8");
  const start = "<!-- RECENT_ACTIVITY_START -->";
  const end = "<!-- RECENT_ACTIVITY_END -->";
  const i = readme.indexOf(start), j = readme.indexOf(end);
  if (i < 0 || j < 0 || j <= i) throw new Error("Activity markers are missing from README.md");
  readme = readme.slice(0, i + start.length) + "\n" + section + "\n" + readme.slice(j);
  fs.writeFileSync(path, readme);
  console.log(`Updated recent activity with ${Math.min(all.length,12)} commits from ${owned.length} repositories.`);
}
main().catch(error => { console.error(error); process.exit(1); });
