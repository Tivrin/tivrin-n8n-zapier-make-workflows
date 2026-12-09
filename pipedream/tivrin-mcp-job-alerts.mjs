// Pipedream Node.js ESM Action: Query Tivrin Zero-Auth Public MCP + Widget JSON API
// Paste into a Pipedream Node.js step after a Cron Schedule trigger.
// Docs: https://tivrin.com/connector | OpenAPI: https://tivrin.com/openapi.json

export default defineComponent({
  name: "Tivrin Live Job & Stated-Salary Digest",
  description: "Queries Tivrin's zero-auth Streamable HTTP MCP server and public jobs API, then posts a formatted digest to Slack or Discord.",
  version: "1.0.0",
  props: {
    query: {
      type: "string",
      label: "Role or Skill Query",
      default: "backend engineer",
    },
    country: {
      type: "string",
      label: "Country Code (IN, AE, SA, GB, US, SG, REMOTE)",
      default: "REMOTE",
    },
    limit: {
      type: "integer",
      label: "Max Jobs to Include",
      default: 8,
    },
    webhookUrl: {
      type: "string",
      label: "Slack or Discord Incoming Webhook URL",
      secret: true,
    },
  },
  async run({ $ }) {
    const mcpEndpoint = "https://tivrin.com/mcp/public";

    const mcpResponse = await fetch(mcpEndpoint, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Accept: "application/json, text/event-stream",
      },
      body: JSON.stringify({
        jsonrpc: "2.0",
        id: 1,
        method: "tools/call",
        params: {
          name: "search_jobs",
          arguments: {
            query: this.query,
            country: this.country,
            remote: this.country === "REMOTE",
            posted_within_days: 3,
          },
        },
      }),
    });

    const rawText = await mcpResponse.text();
    const widgetRes = await fetch(
      `https://tivrin.com/api/widget/jobs?topic=remote&role=${encodeURIComponent(this.query)}&limit=${this.limit}`
    );
    const widgetData = await widgetRes.json();
    const jobs = Array.isArray(widgetData.jobs) ? widgetData.jobs : [];

    const lines = jobs.map(
      (j, idx) =>
        `${idx + 1}. **${j.title}** — ${j.company} (${j.location}${j.pay ? ` · ${j.pay}` : ""})\n   ${j.url}`
    );

    const content = [
      `Tivrin Live Digest — ${this.query} (${this.country})`,
      ...lines,
      "Explore all 500,000+ verified direct-employer roles across 34,000+ employers: https://tivrin.com/jobs",
    ].join("\n");

    if (this.webhookUrl) {
      await fetch(this.webhookUrl, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: content, content }),
      });
    }

    $.export("$summary", `Fetched ${jobs.length} live jobs from Tivrin (${rawText.length} bytes MCP payload).`);
    return { count: jobs.length, jobs };
  },
});
