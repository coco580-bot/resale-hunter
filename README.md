# Resale Hunter (free starter)

A starter project for collecting permitted public product announcements and displaying them in a small dashboard.

## Important
- This starter is not a guaranteed-profit bot.
- It does not scrape login-only pages, bypass CAPTCHAs, or place orders.
- X API is intentionally not enabled in the free setup.
- Marketplace sold-price and shop buyback integrations are not included yet.
- Keep tokens and webhooks in GitHub Actions Secrets. Never commit them.

## Setup
1. Upload the contents of this folder to your GitHub repository (not the ZIP itself).
2. In GitHub, open Settings -> Pages and select GitHub Actions as the build/deployment source.
3. Open Actions and enable workflows if prompted.
4. Add permitted RSS/Atom feed URLs to `sources.json`.
5. Add a Discord webhook as repository secret `DISCORD_WEBHOOK_URL` if you want notifications.
6. Run the workflow manually once from Actions to test.

The scheduled workflow runs hourly at minute 17 (UTC).
GitHub-hosted Actions usage is subject to GitHub's free-plan limits and policies.
