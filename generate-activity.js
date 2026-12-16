const fs = require("node:fs");
const username = "deepesh1singh";
const token = process.env.GITHUB_TOKEN;
async function main() {
  const query = `query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount}}}}}}`;
  const response = await fetch("https://api.github.com/graphql", {
    method: "POST",
    headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" },
    body: JSON.stringify({ query, variables: { login: username } })
  });
  if (!response.ok) throw new Error(`GitHub GraphQL failed: ${response.status}`);
  const payload = await response.json();
  if (payload.errors?.length) throw new Error(payload.errors.map(e => e.message).join("; "));
  const calendar = payload.data.user.contributionsCollection.contributionCalendar;
  const days = calendar.weeks.flatMap(w => w.contributionDays);
  const max = Math.max(1, ...days.map(d => d.contributionCount));
  const cells = days.map((day, i) => {
    const intensity = day.contributionCount / max;
    const fill = day.contributionCount === 0 ? "#32191c" : intensity < .25 ? "#75252d" : intensity < .5 ? "#ad2733" : intensity < .75 ? "#d92d3b" : "#ff4652";
    const x = 24 + Math.floor(i / 7) * 14;
    const y = 76 + (i % 7) * 14;
    return `<rect x="${x}" y="${y}" width="10" height="10" rx="2" fill="${fill}"><title>${day.contributionCount} contributions</title></rect>`;
  }).join("");
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="210" viewBox="0 0 1100 210"><style>text{font-family:ui-monospace,Consolas,monospace}</style><rect x="1" y="1" width="1098" height="208" rx="14" fill="#160b0d" stroke="#482126"/><text x="24" y="29" font-size="16" font-weight="bold" fill="#f5e9e7"><tspan fill="#f23542">■</tspan> activity  git contributions --year</text><text x="24" y="52" font-size="11" fill="#bd9695">${calendar.totalContributions} contributions this year · @${username}</text>${cells}</svg>`;
  fs.writeFileSync("activity-card.svg", svg);
}
main().catch(e => { console.error(e); process.exit(1); });
