# Automated Link & HTTP-200 Truth Audit

Last run: **2026-12-23** across all **50** URLs using [`real200`](https://github.com/grantleyzyf-spec/real200) `v0.5.4`.

| Bucket | Count | Meaning |
|---|--:|---|
| `ok` | 38 | Returns HTTP 200 with readable server-rendered HTML |
| `spa-200` | 10 | Returns HTTP 200 client-side JS app shell (<30 raw HTML words; works in browsers) |
| `bot-wall` | 1 | Behind Cloudflare/WAF anti-bot challenge (403/429/202 or 200 challenge interstitial) |
| `check` | 1 | Timeout, TLS quirk, or non-200 status needing manual spot-check |

## Full Results

| # | Tool | HTTP | Bucket | Notes |
|--:|---|--:|---|---|
| 1 | [Google AI Studio](https://aistudio.google.com/) | 200 | `spa-200` | Google AI Studio / Build with the Gemini API |
| 2 | [OpenRouter Free Models](https://openrouter.ai/models?q=:free) | 200 | `ok` | Compare AI Models: Pricing, Context & Benchmarks / OpenRouterFree vari |
| 3 | [Groq Cloud](https://console.groq.com/) | 200 | `ok` | GroqCloud |
| 4 | [Cerebras Inference](https://cloud.cerebras.ai/) | 200 | `spa-200` | Cerebras Cloud |
| 5 | [Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/) | 200 | `ok` | Overview · Cloudflare Workers AI docs |
| 6 | [Hugging Face Inference](https://huggingface.co/docs/inference-providers/index) | 200 | `ok` | Inference Providers · Hugging Face |
| 7 | [GitHub Models](https://github.com/marketplace?type=models) | 200 | `ok` | GitHub Models |
| 8 | [Mistral La Plateforme](https://console.mistral.ai/) | 200 | `spa-200` | Login - Mistral AI |
| 9 | [Cohere Trial API](https://dashboard.cohere.com/) | 200 | `ok` | Login / Cohere |
| 10 | [NVIDIA NIM Build](https://build.nvidia.com/) | 0 | `check` | NON_200_STATUS, MISSING_ROBOTS |
| 11 | [GitHub Copilot Free](https://github.com/features/copilot) | 200 | `ok` | GitHub Copilot · Your AI coding agent · GitHub · GitHub |
| 12 | [Google Gemini CLI](https://github.com/google-gemini/gemini-cli) | 200 | `ok` | GitHub - google-gemini/gemini-cli: An open-source AI agent that brings |
| 13 | [Claude.ai Free](https://claude.ai/) | 403 | `bot-wall` | Just a moment... |
| 14 | [ChatGPT Free](https://chatgpt.com/) | 200 | `spa-200` | ChatGPT |
| 15 | [Cursor Hobby](https://www.cursor.com/) | 200 | `ok` | AI Coding Agent for Building Ambitious Software / Cursor |
| 16 | [Continue](https://continue.dev/) | 200 | `ok` | Continue (acquired by Cursor) |
| 17 | [Zed Editor](https://zed.dev/) | 200 | `ok` | Zed — Your last next editor |
| 18 | [Aider](https://aider.chat/) | 200 | `ok` | Aider - AI Pair Programming in Your Terminal |
| 19 | [Cloudflare Pages](https://www.cloudflare.com/products/pages/) | 200 | `ok` | Cloudflare Pages - Serverless Full-Stack Platform |
| 20 | [Cloudflare Workers](https://workers.cloudflare.com/) | 200 | `ok` | Cloudflare Workers - Global Serverless Functions Platform |
| 21 | [Vercel Hobby](https://vercel.com/) | 200 | `ok` | Agentic Infrastructure - Vercel |
| 22 | [Netlify Free](https://www.netlify.com/) | 200 | `ok` | Where apps come to life / Netlify |
| 23 | [GitHub Pages](https://pages.github.com/) | 200 | `ok` | GitHub Pages / Websites for you and your projects, hosted directly fro |
| 24 | [Supabase Free](https://supabase.com/) | 200 | `ok` | Supabase / The Postgres Development PlatformOpenAI logoHugging Face lo |
| 25 | [Neon Postgres Free](https://neon.tech/) | 200 | `ok` | Neon — Postgres backends for apps and agents |
| 26 | [Turso Free](https://turso.tech/) | 200 | `ok` | Turso - Millions of Databases. One Architecture. |
| 27 | [Upstash Redis Free](https://upstash.com/) | 200 | `ok` | Upstash: Serverless Data Platform - Redis, Vector, SearchUpstashUpstas |
| 28 | [Render Free](https://render.com/) | 200 | `ok` | Render / The cloud for builders |
| 29 | [real200](https://makeplum.com/real200/) | 200 | `ok` | real200 — Free HTTP 200 Checker & AI Crawler Audit |
| 30 | [Google Search Console](https://search.google.com/search-console/about) | 200 | `ok` | Google Search Console |
| 31 | [Bing Webmaster Tools](https://www.bing.com/webmasters/about) | 200 | `spa-200` | Bing Webmaster Tools |
| 32 | [PageSpeed Insights](https://pagespeed.web.dev/) | 200 | `ok` | PageSpeed Insights |
| 33 | [Qualys SSL Labs](https://www.ssllabs.com/ssltest/) | 200 | `ok` | SSL Server Test (Powered by Qualys SSL Labs) |
| 34 | [UptimeRobot Free](https://uptimerobot.com/) | 200 | `ok` | UptimeRobot: Free Website Monitoring Service |
| 35 | [DNSChecker](https://dnschecker.org/) | 200 | `ok` | DNS Checker - DNS Check Propagation Tool |
| 36 | [Schema Markup Validator](https://validator.schema.org/) | 200 | `ok` | Schema Markup Validator |
| 37 | [Excalidraw](https://excalidraw.com/) | 200 | `spa-200` | Excalidraw Whiteboard |
| 38 | [Mermaid Live Editor](https://mermaid.live/) | 200 | `spa-200` | Online FlowChart & Diagrams Editor - Mermaid Live Editor |
| 39 | [tldraw](https://www.tldraw.com/) | 200 | `spa-200` | tldraw • very good free whiteboard |
| 40 | [Photopea](https://www.photopea.com/) | 200 | `ok` | Photopea / Online Photo Editor |
| 41 | [Ray.so](https://www.ray.so/) | 200 | `spa-200` | Create beautiful images of your code |
| 42 | [MakePlum Shots](https://makeplum.com/shots/) | 200 | `ok` | Free Screenshot Mockup Generator — Browser Shots Studio |
| 43 | [MakePlum Decks](https://makeplum.com/decks/) | 200 | `ok` | Interactive HTML Pitch Decks & Web PPT Kit / MakePlum |
| 44 | [Hoppscotch](https://hoppscotch.io/) | 200 | `spa-200` | Hoppscotch • Open source API development ecosystem |
| 45 | [MakePlum Free AI Radar](https://makeplum.com/free-ai/) | 200 | `ok` | Free AI API Credits & Quota Reset Radar / MakePlum |
| 46 | [GitHub Student Developer Pack](https://education.github.com/pack) | 200 | `ok` | GitHub Student Developer Pack - GitHub Education |
| 47 | [Google Cloud Free Trial](https://cloud.google.com/free) | 200 | `ok` | Free Trial and Free Tier Services and Products / Google Cloud |
| 48 | [Microsoft for Startups](https://www.microsoft.com/en-us/startups) | 200 | `ok` | Microsoft for Startups / MicrosoftYour Privacy Choices Opt-Out IconYou |
| 49 | [AWS Activate Founders](https://aws.amazon.com/activate/) | 200 | `ok` | AWS for Startups - Amazon Web Services (AWS) x facebook linkedin insta |
| 50 | [Oracle Cloud Always Free](https://www.oracle.com/cloud/free/) | 200 | `ok` | Oracle Cloud Free Tier / Oracle |
