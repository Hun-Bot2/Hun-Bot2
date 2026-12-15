<div align="center">
  <img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&size=26&duration=3000&pause=1000&color=4A9BC8&center=true&vCenter=true&width=760&lines=Hi,+I'm+Hun-Bot!;AI+Product+Engineer;Desktop+Apps+%7C+LLM+Fine-tuning+%7C+MCP;Turning+%22I+wish+this+existed%22+into+software" alt="Typing SVG" />
</div>

<p align="center">
  <samp>
    <a href="https://hun-bot.dev/ko/">blog</a> ·
    <a href="https://hun-bot.dev/ko/research/">papers</a> ·
    <a href="https://github.com/Hun-Bot2/ALDY/releases">ALDY download</a> ·
    <a href="https://marketplace.visualstudio.com/items?itemName=Hun-Bot.bareun-korean-grammar-assistant">VS Code extension</a> ·
    <a href="https://www.linkedin.com/in/hunbot-dev/">linkedin</a>
  </samp>
</p>

<p align="center">
  Currently shipping <a href="https://github.com/Hun-Bot2/ALDY"><b>ALDY</b></a>, fine-tuning small LLMs for Korean (<a href="https://github.com/Hun-Bot2/K-TIDE"><b>K-TIDE</b></a>),
  and connecting AI chats to local workspaces with MCP (<a href="https://github.com/Hun-Bot2/Orven"><b>Orven</b></a>).
</p>

<br/>

<table>
  <tr>
    <td width="58%" valign="top">
      <h3>👋 About Me</h3>
      <p><b>“My best ideas come from my daily walks.”</b></p>
      <p>
        I build practical AI products from problems I run into myself:
        algorithm practice, Korean technical writing, translation, and learning.
      </p>
      <p>
        I like taking an idea all the way to something people can install:
        backend, data pipeline, model work, UI, evaluation, release, and docs.
      </p>
    </td>
    <td width="42%" valign="top">
      <h3>🔭 Now (Dec 2026)</h3>
      <ul>
        <li>Shipping <b>ALDY</b> desktop releases for macOS &amp; Windows</li>
        <li>Fine-tuning small LLMs for Korean domain QA (<b>K-TIDE</b>)</li>
        <li>Connecting AI chats to local workspaces via <b>MCP</b> (<b>Orven</b>)</li>
        <li>Building a personal learning orchestrator &amp; study engine</li>
        <li>Local LLM serving with vLLM on my own workstation</li>
      </ul>
    </td>
  </tr>
</table>

## 🚀 Featured Projects

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Hun-Bot2/ALDY">ALDY</a> · Algorithm Daily</h3>
      <p>Desktop coding-test trainer. Log each solve in Markdown, commit it to your own Git repo, and ALDY recommends the next Codeforces, AtCoder and Baekjoon problems. It favors problems you have about a 70% chance of solving.</p>
      <p>When you save a solve, it suggests 5 concept tags. The right concept is among them <b>87.6%</b> of the time.</p>
      <p>
        <a href="https://github.com/Hun-Bot2/ALDY/releases"><img src="https://img.shields.io/github/v/release/Hun-Bot2/ALDY?style=flat-square&label=release&color=1f2328" alt="release" /></a>
        <img src="https://img.shields.io/badge/macOS%20%7C%20Windows-555?style=flat-square" alt="platforms" />
      </p>
      <code>Tauri</code> <code>Rust</code> <code>JavaScript</code> <code>Python</code> <code>SQLite</code>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Hun-Bot2/smart-korean-grammar-assistant">BKGA</a> · Korean Grammar for VS Code</h3>
      <p>VS Code extension that checks Korean spelling, spacing and word choice in Markdown, using the Bareun AI API. Hover over a fix to see why it was made. Code, math and links are skipped.</p>
      <p>Paragraphs are cached by SHA-256, so only new text is sent to the API. Your API key stays in the OS keychain.</p>
      <p>
        <a href="https://marketplace.visualstudio.com/items?itemName=Hun-Bot.bareun-korean-grammar-assistant"><img src="https://vsmarketplacebadges.dev/version-short/Hun-Bot.bareun-korean-grammar-assistant.svg" alt="version" /></a>
        <a href="https://marketplace.visualstudio.com/items?itemName=Hun-Bot.bareun-korean-grammar-assistant"><img src="https://vsmarketplacebadges.dev/installs-short/Hun-Bot.bareun-korean-grammar-assistant.svg" alt="installs" /></a>
      </p>
      <code>TypeScript</code> <code>VS Code API</code> <code>Bareun API</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Hun-Bot2/K-TIDE">K-TIDE</a> · Korean Instruction Tuning</h3>
      <p>Full fine-tuning of <code>Qwen2.5-1.5B-Instruct</code> on 9,153 Korean QA rows, so it answers NLP/ML questions in 40 words or fewer.</p>
      <ul>
        <li>Correct answers on unseen questions: <b>4% → 56%</b></li>
        <li>Answers within the 40-word limit: <b>88% → 100%</b></li>
      </ul>
      <p>Scored with an LLM judge and paired bootstrap 95% CIs.</p>
      <code>Python</code> <code>Hugging Face</code> <code>RunPod</code> <code>LLM-as-judge</code>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Hun-Bot2/Orven">Orven</a> · MCP Workspace Hub</h3>
      <p>Local-first desktop hub that connects AI chats to registered repositories through MCP. It exposes 14 tools for snapshot reports, shared work context, file reading and Blender scene edits.</p>
      <p>Every permission starts denied, and every edit needs local approval.</p>
      <code>Rust</code> <code>Tauri 2</code> <code>React</code> <code>TypeScript</code> <code>MCP</code>
    </td>
  </tr>
  <tr>
    <td colspan="2" valign="top">
      <h3><a href="https://hun-bot.dev/ko/">hun-bot.dev</a> · Personal Research Notebook</h3>
      <p>My blog, with sections for writing, papers, reading notes, a tool library and an explore map that links them together. Posts are written in Korean first and translated to Japanese and English by a local LLM pipeline, with every translation checked before it's published.</p>
      <code>Astro 5</code> <code>MDX</code> <code>Vercel</code> <code>Pagefind</code> <code>Upstash Redis</code> · <a href="https://github.com/Hun-Bot2/hunbot.dev">Source ↗</a>
    </td>
  </tr>
</table>

<sub>Also in progress (private for now): a personal learning orchestrator, a local LLM translation pipeline with observability, and ALDY's research backend.</sub>

## 🆕 Latest

<table><tr><td valign="top" width="50%">

### Recent releases
<!-- releases starts -->
[ALDY v0.1.3](https://github.com/Hun-Bot2/ALDY/releases/tag/v0.1.3) - 2026-12-14

[smart-korean-grammar-assistant v1.1.2](https://github.com/Hun-Bot2/smart-korean-grammar-assistant/releases/tag/v1.1.2) - 2026-12-12
<!-- releases ends -->

More on [GitHub](https://github.com/Hun-Bot2?tab=repositories)
</td><td valign="top" width="50%">

### On my blog
<!-- blog starts -->
[Rethinking skills and prompts for GPT-6 Astra — 1편](https://hun-bot.dev/ko/blog/study/astra/) - 2026-11-17

[Autocage Workstation 구축기 01](https://hun-bot.dev/ko/blog/devlog/local_llm/snl_llm_01/) - 2026-10-08

[Secure Boot와 NVIDIA 드라이버](https://hun-bot.dev/ko/blog/study/linux/secure-boot/) - 2026-10-08

[HRD, HRM 01](https://hun-bot.dev/ko/blog/personal_log/hrd01/) - 2026-10-02

[HRD, HRM 02](https://hun-bot.dev/ko/blog/personal_log/hrd02/) - 2026-10-02
<!-- blog ends -->

More on [hun-bot.dev](https://hun-bot.dev/ko/)
</td></tr></table>

<sub>These two lists are updated daily by a GitHub Action.</sub>


## 🧰 Toolbox

**Languages**<br/>
<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white"/> <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white"/> <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black"/> <img src="https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white"/> <img src="https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white"/> <img src="https://img.shields.io/badge/Dart-0175C2?style=flat-square&logo=dart&logoColor=white"/>

**Product & Apps**<br/>
<img src="https://img.shields.io/badge/Tauri-24C8D8?style=flat-square&logo=tauri&logoColor=white"/> <img src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB"/> <img src="https://img.shields.io/badge/Astro-BC52EE?style=flat-square&logo=astro&logoColor=white"/> <img src="https://img.shields.io/badge/SvelteKit-FF3E00?style=flat-square&logo=svelte&logoColor=white"/> <img src="https://img.shields.io/badge/Flutter-02569B?style=flat-square&logo=flutter&logoColor=white"/> <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white"/> <img src="https://img.shields.io/badge/VS%20Code%20API-007ACC?style=flat-square&logo=visualstudiocode&logoColor=white"/>

**AI & Data**<br/>
<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white"/> <img src="https://img.shields.io/badge/Hugging%20Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black"/> <img src="https://img.shields.io/badge/vLLM-30A2FF?style=flat-square"/> <img src="https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white"/> <img src="https://img.shields.io/badge/MCP-191919?style=flat-square&logo=anthropic&logoColor=white"/> <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white"/> <img src="https://img.shields.io/badge/Qdrant-DC244C?style=flat-square&logo=qdrant&logoColor=white"/> <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white"/> <img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white"/>

**Infra & Ops**<br/>
<img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white"/> <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white"/> <img src="https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white"/> <img src="https://img.shields.io/badge/Vercel-000000?style=flat-square&logo=vercel&logoColor=white"/> <img src="https://img.shields.io/badge/Grafana-F46800?style=flat-square&logo=grafana&logoColor=white"/> <img src="https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black"/>

## 📈 Contributions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./profile-3d-contrib/profile-night-rainbow.svg" />
  <img src="./profile-3d-contrib/profile-gitblock.svg" alt="3D contribution graph" width="100%" />
</picture>
