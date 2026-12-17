// Draws the GitHub dashboard cards in assets/ from the GitHub GraphQL API.
const fs = require("node:fs");
const path = require("node:path");

const LOGIN = "deepesh1singh";
const OUT = path.join(__dirname, "..", "assets");
const FONT = "Georgia, 'Times New Roman', serif";
const [BLUE, PURPLE, CYAN, SILVER, WHITE, MUTED] =
  ["#60a5fa", "#a78bfa", "#22d3ee", "#cbd5e1", "#f8fafc", "#aab6ca"];
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const num = n => n.toLocaleString("en-US");

async function query(q, variables) {
  const res = await fetch("https://api.github.com/graphql", {
    method: "POST",
    headers: { Authorization: `Bearer ${process.env.GITHUB_TOKEN}`, "Content-Type": "application/json" },
    body: JSON.stringify({ query: q, variables })
  });
  const json = await res.json();
  if (!res.ok || json.errors) throw new Error(`GraphQL ${res.status}: ${JSON.stringify(json.errors || json)}`);
  return json.data;
}

async function collect() {
  const { user } = await query(`query($login:String!){ user(login:$login){
    createdAt followers{totalCount} pullRequests{totalCount} issues{totalCount}
    repositories(first:100, ownerAffiliations:OWNER, isFork:false, privacy:PUBLIC){
      totalCount nodes{ name description isArchived primaryLanguage{name} stargazerCount languages(first:10, orderBy:{field:SIZE,direction:DESC}){ edges{ size node{name} } } } } } }`,
    { login: LOGIN });
  const days = new Map();
  const now = new Date();
  for (let y = new Date(user.createdAt).getUTCFullYear(); y <= now.getUTCFullYear(); y++) {
    const from = `${y}-01-01T00:00:00Z`;
    const to = y === now.getUTCFullYear() ? now.toISOString() : `${y}-12-31T23:59:59Z`;
    const d = await query(`query($login:String!,$from:DateTime!,$to:DateTime!){ user(login:$login){
      contributionsCollection(from:$from,to:$to){ contributionCalendar{ weeks{ contributionDays{ date contributionCount } } } } } }`,
      { login: LOGIN, from, to });
    for (const w of d.user.contributionsCollection.contributionCalendar.weeks)
      for (const c of w.contributionDays) days.set(c.date, c.contributionCount);
  }
  fs.writeFileSync(path.join(OUT, "repos.json"), JSON.stringify(user.repositories.nodes.map(r =>
    ({ name: r.name, description: r.description, language: r.primaryLanguage?.name, archived: r.isArchived })), null, 1));
  return { user, days: [...days].sort(([a], [b]) => a.localeCompare(b)) };
}

function streaks(days) {
  let longest = 0, run = 0;
  for (const [, n] of days) { run = n ? run + 1 : 0; longest = Math.max(longest, run); }
  // A day with no commits yet must not break the current streak.
  let i = days.length - 1, current = 0;
  if (i >= 0 && !days[i][1]) i--;
  while (i >= 0 && days[i][1]) { current++; i--; }
  return { current, longest };
}

const text = (x, y, s, size, fill, bold, anchor = "start") =>
  `<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" text-anchor="${anchor}"${bold ? ' font-weight="bold"' : ""}>${esc(s)}</text>`;

const panel = (x, y, w, h, c) =>
  `<rect x="${x + 7}" y="${y + 9}" width="${w}" height="${h}" rx="14" fill="#020617" opacity=".55"/>` +
  `<rect x="${x + 3}" y="${y + 4}" width="${w}" height="${h}" rx="14" fill="${c}" opacity=".28"/>` +
  `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="14" fill="#111a2e" stroke="${c}" stroke-opacity=".5"/>`;

function save(name, w, h, body, label) {
  fs.writeFileSync(path.join(OUT, name),
    `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" role="img" aria-label="${esc(label)}" font-family="${FONT}">${body}</svg>\n`);
}

function render({ user, days }) {
  const repos = user.repositories.nodes;
  const total = days.reduce((a, [, n]) => a + n, 0);
  const lastYear = days.slice(-365).reduce((a, [, n]) => a + n, 0);
  const { current, longest } = streaks(days);
  const stats = [
    ["Total contributions", total, CYAN], ["Last 365 days", lastYear, BLUE],
    ["Current streak (days)", current, PURPLE], ["Longest streak (days)", longest, CYAN],
    ["Public repositories", user.repositories.totalCount, BLUE], ["Stars earned", repos.reduce((a, r) => a + r.stargazerCount, 0), PURPLE],
    ["Pull requests", user.pullRequests.totalCount, CYAN], ["Followers", user.followers.totalCount, BLUE]
  ];
  const sizes = {};
  for (const r of repos) for (const e of r.languages.edges)
    if (e.node.name !== "Jupyter Notebook") sizes[e.node.name] = (sizes[e.node.name] || 0) + e.size;
  const sum = Object.values(sizes).reduce((a, b) => a + b, 0) || 1;
  const langs = Object.entries(sizes).sort((a, b) => b[1] - a[1]).slice(0, 6);

  for (const mobile of [false, true]) {
    const W = mobile ? 420 : 880, suffix = mobile ? "-m" : "";
    const per = mobile ? 2 : 4, gap = 14, cw = (W - 14 - gap * (per - 1)) / per;
    let b = "";
    stats.forEach(([label, value, c], i) => {
      const x = 4 + (i % per) * (cw + gap), y = 4 + Math.floor(i / per) * 108;
      b += panel(x, y, cw, 90, c) + text(x + cw / 2, y + 45, num(value), 30, WHITE, true, "middle") +
        text(x + cw / 2, y + 70, label, 13, MUTED, false, "middle");
    });
    save(`stats${suffix}.svg`, W, Math.ceil(stats.length / per) * 108 + 4, b,
      stats.map(([l, v]) => `${l}: ${num(v)}`).join(", "));

    const rowH = 36, h = 66 + Math.max(langs.length, 1) * rowH;
    b = panel(4, 4, W - 14, h - 16, PURPLE) + text(24, 38, "Most Used Languages", 18, WHITE, true);
    const barX = mobile ? 130 : 190, barW = W - barX - 90;
    langs.forEach(([name, size], i) => {
      const y = 70 + i * rowH, pct = (100 * size) / sum, c = [CYAN, BLUE, PURPLE, SILVER][i % 4];
      b += text(24, y, name, 14, SILVER, false) +
        `<rect x="${barX}" y="${y - 10}" width="${barW}" height="10" rx="5" fill="#1e293b"/>` +
        `<rect x="${barX}" y="${y - 10}" width="${Math.max(6, (barW * pct) / 100)}" height="10" rx="5" fill="${c}"/>` +
        text(W - 30, y, `${pct.toFixed(1)}%`, 13, WHITE, true, "end");
    });
    save(`languages${suffix}.svg`, W, h, b, "Most used languages: " + langs.map(([n, s]) => `${n} ${((100 * s) / sum).toFixed(1)}%`).join(", "));

    // Contribution graph: one raised square per day.
    const weeks = mobile ? 24 : 52, step = (W - 58) / weeks, side = step - 3;
    const end = new Date(days[days.length - 1][0] + "T00:00:00Z").getUTCDay();
    const recent = days.slice(-((weeks - 1) * 7 + end + 1));
    const max = Math.max(1, ...recent.map(([, n]) => n));
    const gh = Math.round(64 + 7 * step + 26);
    b = panel(4, 4, W - 14, gh - 16, BLUE) + text(24, 38, `Contribution Activity, last ${weeks} weeks`, mobile ? 16 : 18, WHITE, true);
    recent.forEach(([date, n], i) => {
      const x = 24 + Math.floor(i / 7) * step, y = 56 + (i % 7) * step;
      const level = n ? Math.ceil((4 * n) / max) : 0;
      const fill = ["#1e293b", "#1d4ed8", "#3b82f6", "#22d3ee", "#a5f3fc"][level];
      b += `<rect x="${(x + 1).toFixed(1)}" y="${(y + 2).toFixed(1)}" width="${side.toFixed(1)}" height="${side.toFixed(1)}" rx="2" fill="#020617"/>` +
        `<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${side.toFixed(1)}" height="${side.toFixed(1)}" rx="2" fill="${fill}"><title>${date}: ${n}</title></rect>`;
    });
    save(`contributions${suffix}.svg`, W, gh, b, `Contribution graph for the last ${weeks} weeks`);
  }
}

function placeholder() {
  for (const [name, title] of [["stats", "Profile summary"], ["languages", "Most used languages"], ["contributions", "Contribution activity"]])
    for (const [suffix, W] of [["", 880], ["-m", 420]])
      save(`${name}${suffix}.svg`, W, 100, panel(4, 4, W - 14, 80, BLUE) +
        text(W / 2, 40, title, 18, WHITE, true, "middle") +
        text(W / 2, 66, "Appears after the first workflow run", 13, MUTED, false, "middle"),
        `${title}: appears after the first workflow run`);
}

module.exports = { render };
if (require.main === module) {
  fs.mkdirSync(OUT, { recursive: true });
  if (process.argv.includes("--placeholder")) placeholder();
  else if (!process.env.GITHUB_TOKEN) throw new Error("GITHUB_TOKEN is required");
  else collect().then(render).catch(e => { console.error(e); process.exit(1); });
}
