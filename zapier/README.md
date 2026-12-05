# Zapier Recipes for Tivrin Live Jobs & Salary Feeds

Connect any of Tivrin's **8 zero-auth public RSS feeds** or **OpenAPI 3.1 JSON endpoints** into Slack, Discord, Email, Airtable, Notion, or Google Sheets in under 3 minutes — no Tivrin API key required.

## 8 Public RSS 2.0 Feed URLs

| Topic | RSS 2.0 Feed URL |
|---|---|
| Remote Worldwide | `https://tivrin.com/feeds/rss/remote` |
| Software & Tech | `https://tivrin.com/feeds/rss/tech` |
| AI / ML & Data | `https://tivrin.com/feeds/rss/ai-ml` |
| Finance, CA & Consulting | `https://tivrin.com/feeds/rss/finance` |
| Freshers & Campus | `https://tivrin.com/feeds/rss/freshers` |
| Internships | `https://tivrin.com/feeds/rss/internships` |
| UAE & GCC (Dubai, Abu Dhabi, Riyadh) | `https://tivrin.com/feeds/rss/gulf` |
| Global All-Fields | `https://tivrin.com/feeds/rss/global` |

## 3-Step Zapier Setup (RSS -> Filter -> Slack & Google Sheets)

1. **Trigger — RSS by Zapier -> New Item in Feed**
   - Feed URL: `https://tivrin.com/feeds/rss/remote` (or any feed above)
   - Trigger on: `Different Guid/URL`
2. **Filter — Filter by Zapier** *(optional)*
   - Only continue if `Title` contains keywords such as `Staff`, `Backend`, `ML`, `Product`, or `Finance`.
3. **Action 1 — Slack -> Send Channel Message**
   - Message Text: `{{Title}} — {{Link}}`
4. **Action 2 — Google Sheets -> Create Spreadsheet Row**
   - Columns: `Posted Date` (`{{Pub Date}}`), `Role` (`{{Title}}`), `Apply URL` (`{{Link}}`), `Status` (`New`).

See [`rss-to-slack-and-sheets.template.json`](rss-to-slack-and-sheets.template.json) for the full declarative recipe schema and Webhooks-by-Zapier JSON API variant (`https://tivrin.com/api/widget/jobs` and `https://tivrin.com/api/public/salary-benchmarks`).
