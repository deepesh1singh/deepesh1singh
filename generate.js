import fs from "node:fs";
import path from "node:path";

const root = process.cwd();
const cfg = JSON.parse(fs.readFileSync(path.join(root, "config/profile.json"), "utf8"));
const token = process.env.GITHUB_TOKEN || process.env.GH_TOKEN;
const username = cfg.username;

const esc = (s) => String(s).replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;").replaceAll('"', "&quot;");
const palette = {
  bg: "#0b1020", panel: "#111a2e", stroke: "#263653",
  text: "#edf4ff", muted: "#91a4c3", cyan: "#54d6c8",
  blue: "#6ca8ff", green: "#8be28b", purple: "#b69cff"
};

async function getStats() {
  if (!token) return null;
  const query = `query($login:String!){user(login:$login){name login followers{totalCount} repositories(privacy:PUBLIC,ownerAffiliations:OWNER){totalCount} contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount}}}}}}`;
  const response = await fetch("https://api.github.com/graphql", {
    method: "POST",
    headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" },
    body: JSON.stringify({ query, variables: { login: username } })
  });
  if (!response.ok) throw new Error(`GitHub GraphQL returned ${response.status}`);
  const payload = await response.json();
  if (payload.errors?.length) throw new Error(payload.errors.map(e => e.message).join("; "));
  return payload.data.user;
}

function svgFrame(title, subtitle, body, height = 230) {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="${height}" viewBox="0 0 1000 ${height}" role="img">
  <defs>
    <linearGradient id="glow" x1="0" y1="0" x2="1" y2="1"><stop stop-color="${palette.cyan}" stop-opacity=".22"/><stop offset="1" stop-color="${palette.blue}" stop-opacity=".02"/></linearGradient>
    <style>
      text{font-family:ui-monospace,SFMono-Regular,Consolas,monospace}
      .title{font-size:25px;font-weight:700;fill:${palette.text}}
      .sub{font-size:13px;fill:${palette.muted}}
      .label{font-size:12px;fill:${palette.muted}}
      .value{font-size:28px;font-weight:700;fill:${palette.text}}
    </style>
  </defs>
  <rect x="1" y="1" width="998" height="${height-2}" rx="20" fill="${palette.bg}" stroke="${palette.stroke}"/>
  <rect x="1" y="1" width="998" height="${height-2}" rx="20" fill="url(#glow)"/>
  <text x="34" y="43" class="title">${esc(title)}</text>
  <text x="35" y="66" class="sub">${esc(subtitle)}</text>
  ${body}
</svg>`;
}

let stats = null;
try { stats = await getStats(); } catch (e) { console.warn(e.message); }

const repoCount = stats?.repositories?.totalCount ?? "—";
const followers = stats?.followers?.totalCount ?? "—";
const contributions = stats?.contributionsCollection?.contributionCalendar?.totalContributions ?? "—";
const days = stats?.contributionsCollection?.contributionCalendar?.weeks?.flatMap(w => w.contributionDays) ?? [];

const metrics = [
  ["PUBLIC REPOSITORIES", repoCount, palette.cyan],
  ["FOLLOWERS", followers, palette.blue],
  ["CONTRIBUTIONS THIS YEAR", contributions, palette.green],
  ["CODEFORCES RATING", cfg.codeforces.rating, palette.purple]
];
let metricSvg = metrics.map((m, i) => {
  const x = 35 + i * 238;
  return `<g><rect x="${x}" y="94" width="210" height="96" rx="13" fill="${palette.panel}" stroke="${palette.stroke}"/>
    <rect x="${x}" y="94" width="4" height="96" rx="2" fill="${m[2]}"/>
    <text x="${x+18}" y="124" class="label">${m[0]}</text>
    <text x="${x+18}" y="164" class="value">${esc(m[1])}</text></g>`;
}).join("");
fs.writeFileSync(path.join(root, "assets/profile-card.svg"),
  svgFrame(`${cfg.name} / profile`, "A compact snapshot of engineering, research and open-source activity", metricSvg, 220));

const cols = 52, rows = 7, cell = 11, gap = 5, startX = 35, startY = 100;
const max = Math.max(1, ...days.map(d => d.contributionCount));
const squares = Array.from({length: cols * rows}, (_, i) => {
  const d = days[i] || { contributionCount: 0 };
  const intensity = d.contributionCount / max;
  const fill = intensity === 0 ? "#1a2940" : intensity < .25 ? "#245c5a" : intensity < .5 ? "#278b7e" : intensity < .75 ? "#39bca5" : palette.cyan;
  const x = startX + Math.floor(i / rows) * (cell + gap);
  const y = startY + (i % rows) * (cell + gap);
  return `<rect x="${x}" y="${y}" width="${cell}" height="${cell}" rx="2" fill="${fill}"><title>${d.contributionCount} contributions</title></rect>`;
}).join("");
const activityBody = `<text x="35" y="86" class="label">52 WEEKS / 7 DAYS · CONTRIBUTION INTENSITY</text>${squares}
  <text x="35" y="213" class="sub">Codeforces Expert · ${cfg.codeforces.rating} rating</text>
  <text x="965" y="213" text-anchor="end" class="sub">@${esc(username)}</text>`;
fs.writeFileSync(path.join(root, "assets/activity-card.svg"),
  svgFrame("Contribution field", "Small commits. Measurable systems. Continuous learning.", activityBody, 235));

console.log(`Generated profile cards for ${username}`);
