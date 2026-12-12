# CreatorHub Studio — Free creator utilities

CreatorHub Studio is a small static web app with three browser-only tools:
- format a short social post into a printable/copyable card;
- create a hashtag list from user-supplied keywords;
- check whether an idea description mentions a target customer, problem, solution, and expected result.

## Reality check

The app is **not an AI SaaS** and does not use live trend data. The idea checker is a keyword heuristic, and hashtag suggestions are based only on the entered text. It cannot predict virality, sales, or business success. No login, database, analytics, or checkout is currently configured.

## Run

Open `public/index.html` in a modern browser. The tools run client-side and do not require an API key.

## Factory script

`agent_orchestrator.py` currently logs the fixed project focus. It preserves the reviewed `public/index.html` by default. Set `FORCE_REGENERATE=1` only if you intentionally want to replace the app with the older generated template; review the output before publishing.

The GitHub Actions workflow is manual-only and commits the execution log. It does not deploy a website.

## Zero-cost monetization path

The realistic first offer is a creator content starter pack (hooks, captions, posting checklist, and reusable planning templates), sold as a digital download or used as a sample to sell a custom content package. A real payment provider URL and a complete downloadable product must be configured before claiming checkout is live.

Do not use generic homepage links as affiliate links. Add only tracked affiliate URLs for programs you have actually joined and been approved for.

## Repository

https://github.com/haidakhalid78-glitch/autonomous-saas-factory
