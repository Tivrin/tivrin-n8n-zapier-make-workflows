# Tivrin Automation Workflows (n8n, Make.com, Activepieces, Pipedream & Zapier)

[![Validate Workflow Templates](https://github.com/Tivrin/tivrin-n8n-zapier-make-workflows/actions/workflows/validate.yml/badge.svg)](https://github.com/Tivrin/tivrin-n8n-zapier-make-workflows/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Production-ready, importable JSON workflow templates for **n8n**, **Make.com**, **Activepieces**, **Pipedream**, and **Zapier** consuming [Tivrin](https://tivrin.com)'s zero-auth public endpoints (`500,000+` open roles across `34,000+` employers in `21+` global markets):

- **Zero-Auth Public Streamable HTTP MCP Server:** [`https://tivrin.com/mcp/public`](https://tivrin.com/mcp/public) (Official MCP Registry: `io.github.Tivrin/tivrin-mcp-server`)
- **Zero-Auth Public OpenAPI 3.1 Spec:** `https://tivrin.com/openapi.json`
- **8 Public Topic RSS Feeds:** `https://tivrin.com/feeds/rss/{remote,tech,ai-ml,finance,freshers,internships,gulf,global}`
- **Live SVG Hiring Badge API:** `https://tivrin.com/api/badge/hiring/<slug>`

No Tivrin API key or OAuth setup is required for any read-only workflow in this repository.

---

## Included Templates

| Platform | Template File | Trigger | Data Source | Destination |
|---|---|---|---|---|
| **n8n** | [`n8n/daily-remote-jobs-slack.json`](n8n/daily-remote-jobs-slack.json) | Weekday 09:00 UTC | `/feeds/rss/remote` | Slack Channel Digest |
| **n8n** | [`n8n/mcp-job-digest-discord.json`](n8n/mcp-job-digest-discord.json) | Weekday 08:30 UTC | `/mcp/public` (`search_jobs`) + `/api/public/salary-benchmarks` | Discord Webhook Embed |
| **n8n** | [`n8n/rss-to-notion-job-tracker.json`](n8n/rss-to-notion-job-tracker.json) | Every 6 hours | `/feeds/rss/tech` + Dedupe | Notion Job Tracker DB |
| **n8n** | [`n8n/salary-benchmark-sheets-sync.json`](n8n/salary-benchmark-sheets-sync.json) | Weekly Monday | `/api/public/salary-benchmarks` | Google Sheets Log |
| **Make.com** | [`make/daily-gulf-jobs-telegram.blueprint.json`](make/daily-gulf-jobs-telegram.blueprint.json) | Scheduled RSS poll | `/feeds/rss/gulf` | Telegram Bot Channel |
| **Make.com** | [`make/openapi-salary-monitor-slack.blueprint.json`](make/openapi-salary-monitor-slack.blueprint.json) | Weekly HTTP GET | `/api/public/salary-benchmarks` | Slack Channel |
| **Activepieces** | [`activepieces/rss-ai-ml-jobs-discord.json`](activepieces/rss-ai-ml-jobs-discord.json) | New RSS Item | `/feeds/rss/ai-ml` | Discord Webhook |
| **Pipedream** | [`pipedream/tivrin-mcp-job-alerts.mjs`](pipedream/tivrin-mcp-job-alerts.mjs) + [`workflow.json`](pipedream/workflow.json) | Cron Schedule | `/mcp/public` + `/api/widget/jobs` | Slack / Discord Webhook |
| **Zapier** | [`zapier/rss-to-slack-and-sheets.template.json`](zapier/rss-to-slack-and-sheets.template.json) + [`zapier/README.md`](zapier/README.md) | RSS by Zapier | All 8 `/feeds/rss/*` feeds | Slack + Google Sheets |

---

## How to Import

### n8n
1. Open your n8n workspace -> **Workflows** -> **Add Workflow**.
2. Click the top-right `...` menu -> **Import from File...** and pick any JSON file from [`n8n/`](n8n/).
3. Attach your Slack, Discord, Notion, or Google Sheets credential (zero Tivrin credential required) and activate.

### Make.com
1. Create a new Scenario -> click `...` in the bottom toolbar -> **Import Blueprint**.
2. Upload [`make/daily-gulf-jobs-telegram.blueprint.json`](make/daily-gulf-jobs-telegram.blueprint.json) or [`make/openapi-salary-monitor-slack.blueprint.json`](make/openapi-salary-monitor-slack.blueprint.json).

### Activepieces
1. In Activepieces, open **Flows** -> **Import Flow** -> upload [`activepieces/rss-ai-ml-jobs-discord.json`](activepieces/rss-ai-ml-jobs-discord.json).

### Pipedream
1. Create a Scheduled workflow -> add a **Node.js** step -> paste [`pipedream/tivrin-mcp-job-alerts.mjs`](pipedream/tivrin-mcp-job-alerts.mjs).

### Zapier
1. Follow [`zapier/README.md`](zapier/README.md) or load [`zapier/rss-to-slack-and-sheets.template.json`](zapier/rss-to-slack-and-sheets.template.json) for step mappings.

---

## All 8 Zero-Auth Public RSS Feeds

```text
https://tivrin.com/feeds/rss/remote
https://tivrin.com/feeds/rss/tech
https://tivrin.com/feeds/rss/ai-ml
https://tivrin.com/feeds/rss/finance
https://tivrin.com/feeds/rss/freshers
https://tivrin.com/feeds/rss/internships
https://tivrin.com/feeds/rss/gulf
https://tivrin.com/feeds/rss/global
```

## Related Tivrin Open-Source Repositories

- [Tivrin/tivrin-mcp-server](https://github.com/Tivrin/tivrin-mcp-server) — Official MCP Server & 8-client IDE configurator
- [Tivrin/tivrin-job-alerts-bot](https://github.com/Tivrin/tivrin-job-alerts-bot) — Self-hostable Docker Discord/Slack/Telegram job alerts bot
- [Tivrin/tivrin-embed-widgets](https://github.com/Tivrin/tivrin-embed-widgets) — Drop-in React, Next.js, Vue, Svelte, Webflow & Notion live job boards
- [Tivrin/global-cost-of-living-and-tech-pay-2026](https://github.com/Tivrin/global-cost-of-living-and-tech-pay-2026) — 16-hub open compensation & savings dataset
- [1-Click Autofill Extension](https://tivrin.com/extension) · [Download Desktop & Mobile Apps](https://tivrin.com/download) · [2026 Hiring Pulse Report](https://tivrin.com/reports/hiring-pulse-2026)


## Tivrin Live Tools & Feeds (`500,000+` Verified Roles · `28` Markets)

- **100%-Remote Global Jobs XML Feed (`10,700+` roles):** [`https://tivrin.com/feeds/generic-remote.xml`](https://tivrin.com/feeds/generic-remote.xml)
- **Global Visa Sponsor & Eligibility Checker:** [tivrin.com/tools/visa-checker](https://tivrin.com/tools/visa-checker)
- **ATS Resume vs JD Match:** [tivrin.com/tools/jd-match](https://tivrin.com/tools/jd-match)
- **Global Offer Compare:** [tivrin.com/tools/offer-compare](https://tivrin.com/tools/offer-compare)
- **ATS Resume Score:** [tivrin.com/tools/resume-score](https://tivrin.com/tools/resume-score)
- **MCP Server (`tivrin-mcp-server 1.3.1`, 9 Tools):** [Connector Docs](https://tivrin.com/connector) (`npx -y github:Tivrin/tivrin-mcp-server` or `https://tivrin.com/mcp/public`)

## License

MIT License — see [LICENSE](LICENSE).
