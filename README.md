<p align="center">
  <strong style="font-size: 2rem; letter-spacing: -0.02em;">Zacoon</strong><br/>
  <sub>ZorakCorp · hardened fork of <a href="https://github.com/browser-use/browser-use">Browser-Use</a></sub>
</p>

<p align="center">
  <a href="https://github.com/ZorakCorp/zia-project-Zacoon-"><img src="https://img.shields.io/badge/python-3.11%2B-7C3AED?logo=python&logoColor=white" alt="Python 3.11+"></a>
  &nbsp;
  <a href="/LICENSE"><img src="https://img.shields.io/badge/license-MIT-6366F1" alt="License MIT"></a>
  &nbsp;
  <a href="https://docs.browser-use.com"><img src="https://img.shields.io/badge/docs-browser--use-8B5CF6" alt="Docs"></a>
  &nbsp;
  <a href="https://cloud.browser-use.com/new-api-key"><img src="https://img.shields.io/badge/Browser%20Use%20Cloud-api%20key-A855F7" alt="Browser Use Cloud"></a>
</p>

---

**Zacoon** ships the same agent-driven browser automation stack as upstream (CDP, tools, cloud browsers), with extra focus on **safe defaults** and **maintainability** in this ZorakCorp mirror. New work here is tracked on [`ZorakCorp/zia-project-Zacoon-`](https://github.com/ZorakCorp/zia-project-Zacoon-); upstream innovation still lives at [`browser-use/browser-use`](https://github.com/browser-use/browser-use).

### Highlights

| Area | Notes |
|------|--------|
| Automation | LLM-planned actions over real Chromium via CDP—navigate, click, type, extract, tabs, downloads. |
| Cloud-ready | Optional hosted browsers (`use_cloud=True`) with stealth-oriented setups—same API as upstream. |
| Safety | Extension unpacking uses path-aware ZIP extraction (Zip Slip mitigation); CLI Python REPL documents execution risk. |
| Files | External `read_file` paths are matched against `available_file_paths` using resolved paths to reduce confusing bypasses. |

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="https://github.com/user-attachments/assets/9955dda9-ede3-4971-8ee0-91cbc3850125">
    <source media="(prefers-color-scheme: dark)" srcset="https://github.com/user-attachments/assets/6797d09b-8ac3-4cb9-ba07-b289e080765a">
    <img alt="Browser Use — the AI browser agent" src="https://github.com/user-attachments/assets/9955dda9-ede3-4971-8ee0-91cbc3850125" width="360">
  </picture>
</p>

---

## Quickstart

**1.** Install with [uv](https://docs.astral.sh/uv/) (recommended) or your toolchain of choice (`Python >= 3.11`).

```bash
uv init && uv add browser-use && uv sync
# uvx browser-use install   # Chromium helper when needed
```

**2.** Keys (pick one provider—or use hosted `ChatBrowserUse`):

```bash
# .env
BROWSER_USE_API_KEY=your-key
# GOOGLE_API_KEY=...
# ANTHROPIC_API_KEY=...
```

**3.** Run an agent:

```python
from browser_use import Agent, Browser, ChatBrowserUse
import asyncio

async def main():
	browser = Browser()
	agent = Agent(
		task="Find the star count of the browser-use GitHub repo",
		browser=browser,
		llm=ChatBrowserUse(),
	)
	await agent.run()

asyncio.run(main())
```

Full references: [library docs](https://docs.browser-use.com/open-source/introduction) · [cloud docs](https://docs.cloud.browser-use.com)

---

## CLI

```bash
browser-use open https://example.com
browser-use state
browser-use click 5
browser-use type "Hello"
browser-use screenshot page.png
browser-use close
```

See [`browser_use/skill_cli/README.md`](browser_use/skill_cli/README.md) for all commands.

---

## Templates

```bash
uvx browser-use init --template default
uvx browser-use init --template advanced --output my_agent.py
```

---

## Benchmarks & demos

Upstream publishes benchmark plots and walkthroughs—see [browser-use/benchmark](https://github.com/browser-use/benchmark) and [examples](https://docs.browser-use.com/examples).

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="static/accuracy_by_model_light.png">
    <source media="(prefers-color-scheme: dark)" srcset="static/accuracy_by_model_dark.png">
    <img alt="BU Bench — model success rates" src="static/accuracy_by_model_light.png" width="100%">
  </picture>
</p>

---

## FAQ (short)

<details>
<summary><strong>Best default model?</strong></summary>

<code>ChatBrowserUse()</code> is tuned for browser tasks (latency + accuracy). Other providers stay supported—see upstream <a href="https://docs.browser-use.com/supported-models">supported models</a>.
</details>

<details>
<summary><strong>Custom tools?</strong></summary>

Use <code>Tools()</code> and <code>@tools.action</code>; inject <code>browser_session: BrowserSession</code> by exact parameter name.
</details>

<details>
<summary><strong>Production?</strong></summary>

Use <a href="https://cloud.browser-use.com">Browser Use Cloud</a> or your own scaling layer; Chromium is heavy when parallelized.
</details>

<details>
<summary><strong>License & terms</strong></summary>

Open source under the MIT License (see <code>LICENSE</code>). Hosted services remain governed by Browser Use <a href="https://browser-use.com/legal/terms-of-service">Terms</a> / <a href="https://browser-use.com/privacy/">Privacy</a>.
</details>

---

<p align="center">
  <sub>Fork curated by <a href="https://github.com/ZorakCorp">ZorakCorp</a> · Built on <a href="https://github.com/browser-use/browser-use">browser-use/browser-use</a></sub>
</p>
