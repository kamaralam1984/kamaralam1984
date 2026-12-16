<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header.svg"/>
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg"/>
  <img src="./assets/header.svg" alt="Kamar Alam — AI Engineer at CoachEasily · Founder, KVL Business Solutions" width="100%"/>
</picture>

<a href="https://www.kvlbusinesssolutions.com"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/brand.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/brand-light.svg"/><img src="./assets/brand.svg" alt="KVL Business Solutions — ERP, CRM, AI automation and SaaS" width="100%"/></picture></a>

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/typing.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/typing-light.svg"/><img src="./assets/typing.svg" alt="Building LLM apps · Shipping voice AI · Running AI agents · Self-hosting 25+ apps" width="620"/></picture>

<br/>
<a href="https://kamaralam1984.github.io/kamaralam1984/"><img src="https://img.shields.io/badge/%F0%9F%9A%80_VIEW_LIVE_PROJECTS_SHOWCASE-18_live_AI_%26_SaaS_sites_%C2%B7_5_themes-D4A853?style=for-the-badge&labelColor=0B0F1A" alt="View live projects showcase: 18 live AI and SaaS sites, 5 themes" height="36"/></a>

</div>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/divider.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg"/><img src="./assets/divider.svg" alt="" width="100%"/></picture></p>

### 👋 About me

<img src="./assets/ai-engineer.jpg" alt="Kamar Alam — AI Engineer. Proud to build what's next." width="300" align="right"/>

I'm an **AI Engineer at CoachEasily** and the founder of **KVL Business Solutions**.
I build software that businesses run on: AI automation, ERP and CRM systems, multi-tenant SaaS and mobile apps.
I don't stop at the code. I also run the production myself, on infrastructure I set up and operate.

```yaml
role:       AI Engineer @ CoachEasily
founder:    KVL Business Solutions
focus:      LLM apps · AI agents · voice AI · AI automation · SaaS
languages:  TypeScript · Python · Dart
ships_with: Next.js · NestJS · FastAPI · Flutter · Electron
runs_on:    self-hosted · Cloudflare · PM2 · Docker
```

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/divider.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg"/><img src="./assets/divider.svg" alt="" width="100%"/></picture></p>

### ✨ AI engineering

| Area | What I've built and run |
|---|---|
| 🤖 **LLM apps & agents** | A multi-provider LLM layer with automatic failover (Groq → Mistral → DeepSeek → Together → OpenRouter) and per-IP cost guards. A website-auditing agent that proposes fixes on isolated branches (KMR AI). An AI-workforce SaaS (GrowthOS). |
| 🎙️ **Voice AI** | AI calling with an auto-dialing engine (KVL AI Call). Real-time English → Hindi/Hinglish meeting translation with drafted replies (Live Translator). A personal voice assistant with neural TTS (Piyu). |
| 💬 **Chatbots & assistants** | An installable AI chatbot for any website (Super AI), plus in-app AI assistants and moderation for family and education products. |
| 📈 **Prediction & analytics** | Viral-potential scoring for social media videos with a Python AI service (Vid YT), and AI briefs from meetings (Zoom AI). |
| 🛡️ **AI in production** | Fallbacks across providers, rate limits, prompt guardrails, honest "AI unavailable" states, monitoring and alerts. |

<p align="center">
  <img src="https://img.shields.io/badge/Google_Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white" alt="Gemini"/>
  <img src="https://img.shields.io/badge/Claude-D97757?style=flat-square&logo=anthropic&logoColor=white" alt="Claude"/>
  <img src="https://img.shields.io/badge/Groq-F55036?style=flat-square" alt="Groq"/>
  <img src="https://img.shields.io/badge/Mistral_AI-FA520F?style=flat-square" alt="Mistral AI"/>
  <img src="https://img.shields.io/badge/DeepSeek-4D6BFE?style=flat-square" alt="DeepSeek"/>
  <img src="https://img.shields.io/badge/OpenRouter-6566F1?style=flat-square" alt="OpenRouter"/>
  <img src="https://img.shields.io/badge/Deepgram-13EF93?style=flat-square&logoColor=black" alt="Deepgram"/>
  <img src="https://img.shields.io/badge/AssemblyAI-2545D3?style=flat-square" alt="AssemblyAI"/>
  <img src="https://img.shields.io/badge/Piper_TTS-0F172A?style=flat-square" alt="Piper TTS"/>
  <img src="https://img.shields.io/badge/Web_Speech_API-4285F4?style=flat-square&logo=googlechrome&logoColor=white" alt="Web Speech API"/>
</p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/divider.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg"/><img src="./assets/divider.svg" alt="" width="100%"/></picture></p>

### 🛰️ What I run in production

A self-hosted platform that serves **25+ live web apps** from my own hardware, at almost zero cloud cost:

```mermaid
flowchart LR
    U([Users]) --> CF[Cloudflare edge<br/>tunnels · TLS]
    CF --> P[Reverse proxies<br/>per-app routing]
    P --> A1[Next.js apps]
    P --> A2[FastAPI / NestJS APIs]
    P --> A3[Docker services]
    A1 & A2 & A3 --> D[(Postgres · MongoDB<br/>SQLite · Redis)]
    G[GitHub main] -- auto-deploy · health check · rollback --> P
    M[Uptime monitor] -. alerts .-> PH([Phone])
```

- **Zero-downtime style deploys:** a push to `main` is built, health-checked and swapped in, with automatic rollback.
- **Monitoring and alerts:** every app is checked each minute, with push notifications on failure and on recovery.
- **Backups and failover:** scheduled, integrity-checked database backups on a separate disk; hot-standby apps take over when a server goes down.

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/divider.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg"/><img src="./assets/divider.svg" alt="" width="100%"/></picture></p>

### 🌍 Live in production

Every link below is running right now on the self-hosted platform described above. **[Open the visual showcase →](https://kamaralam1984.github.io/kamaralam1984/)**

<p align="center"><a href="https://kamaralam1984.github.io/kamaralam1984/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/ticker.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/ticker-light.svg"/><img src="./assets/ticker.svg" alt="Live sites ticker" width="100%"/></picture></a></p>

| | Website | What it is |
|---|---|---|
| 🏢 | [kvlbusinesssolutions.com](https://kvlbusinesssolutions.com) | KVL Business Solutions: custom ERP, CRM and AI software company |
| 👤 | [kamaralam.kvlbusinesssolutions.com](https://kamaralam.kvlbusinesssolutions.com) | Personal portfolio |
| 🛡️ | [kvltrack.kvlbusinesssolutions.com](https://kvltrack.kvlbusinesssolutions.com) | KVL Track: family safety app with live location, SOS and geofences |
| 🗺️ | [gravitypro.kvlbusinesssolutions.com](https://gravitypro.kvlbusinesssolutions.com) | Gravity: family safety and live map with road-snapped routes |
| 🎬 | [vidyt.com](https://vidyt.com) | VidYT: AI-powered video SEO and growth platform |
| 🏠 | [aapkaplot.com](https://aapkaplot.com) | AapKaPlot: AI-powered real estate for nearby plots, flats and houses |
| 🤖 | [growthos.kvlbusinesssolutions.com](https://growthos.kvlbusinesssolutions.com) | KVL GrowthOS: an AI workforce that grows a business 24/7 |
| 💬 | [superai.kvlbusinesssolutions.com](https://superai.kvlbusinesssolutions.com) | KVL Super AI: installable AI chatbot for any website |
| 📊 | [crm.kvlbusinesssolutions.com](https://crm.kvlbusinesssolutions.com) | Maxness: enterprise CRM platform |
| 🍽️ | [restro.kvlbusinesssolutions.com](https://restro.kvlbusinesssolutions.com) | Restro OS: restaurant ordering, reservations and management |
| 🏫 | [school.kvlbusinesssolutions.com](https://school.kvlbusinesssolutions.com) | School ERP: web, admin, student, parent and teacher portals |
| 💍 | [demo.kvlbusinesssolutions.com](https://demo.kvlbusinesssolutions.com) | Jewellery ERP: live demo store (Shree Lakshmi Jewellers) |
| 🛍️ | [naazcreation.kvlbusinesssolutions.com](https://naazcreation.kvlbusinesssolutions.com) | Nazi Creation: handcrafted-goods e-commerce store |
| 🗣️ | [ai.kvlbusinesssolutions.com](https://ai.kvlbusinesssolutions.com) | Piyu: personal voice assistant |
| 💪 | [bodytracker.kvlbusinesssolutions.com](https://bodytracker.kvlbusinesssolutions.com) | Body Tracker: fitness and body-metrics tracker |
| 🚀 | [launcher-demo.kvlbusinesssolutions.com](https://launcher-demo.kvlbusinesssolutions.com) | Website Launcher demo: no-code sites from the KVL hosting panel |
| 🏗️ | [builder-demo.kvlbusinesssolutions.com](https://builder-demo.kvlbusinesssolutions.com) | Site Builder demo |
| 📝 | [wp-demo.kvlbusinesssolutions.com](https://wp-demo.kvlbusinesssolutions.com) | One-click WordPress hosting demo |

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/divider.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg"/><img src="./assets/divider.svg" alt="" width="100%"/></picture></p>

### 🚀 Featured AI & SaaS projects

<table>
<tr>
<td width="50%" valign="top">

#### 🎥 [KVL Zoom AI](https://github.com/kamaralam1984/Zoom-Ai)
Multi-tenant Zoom meeting and webinar automation: verified attendance, rewards wallet, CRM hub, AI briefs and a visual workflow studio.
<br/><sub>TypeScript · SaaS · Workflow automation</sub>

</td>
<td width="50%" valign="top">

#### 📞 [KVL AI Call](https://github.com/kamaralam1984/KVL-Ai-Advance)
AI calling, CRM, telephony and automation platform. Telecom-style control center with isolated tenant workspaces and an auto-dialing engine.
<br/><sub>Python · AI · Telephony · Multi-tenant CRM</sub>

</td>
</tr>
<tr>
<td valign="top">

#### 🌐 [KVL Live Translator](https://github.com/kamaralam1984/KVL-Live-Translator)
Real-time meeting assistant. It transcribes English speech, translates it into Hindi or Hinglish, and drafts English replies.
<br/><sub>Electron · React · TypeScript · Tailwind</sub>

</td>
<td valign="top">

#### 🎬 [Vid YT](https://github.com/kamaralam1984/Vidyt-Final)
AI-powered video analysis that scores and predicts the viral potential of social media videos.
<br/><sub>Next.js · Python AI services · MongoDB · Redis</sub>

</td>
</tr>
<tr>
<td valign="top">

#### 🔍 [KMR AI](https://github.com/kamaralam1984/KMR-AI-tech)
Scans websites, explains real issues with evidence and proposes fixes on isolated branches. Changes are verified only after they are explicitly approved.
<br/><sub>Python · AI agents · Safe-by-design workflow</sub>

</td>
<td valign="top">

#### 🍽️ [Restro OS](https://github.com/kamaralam1984/Restro)
Multi-tenant restaurant management SaaS covering orders, tables, billing and staff, with each restaurant isolated in its own tenant.
<br/><sub>Next.js 14 · Node.js / Express · MongoDB</sub>

</td>
</tr>
<tr>
<td valign="top">

#### 🛡️ [KVL Track](https://github.com/kamaralam1984/GRAVITY)
Family-safety platform: live location on a map, SOS with GPS, geofences, family chat, plus parent, child and admin dashboards.
<br/><sub>Next.js 14 · FastAPI · Flutter · WebSockets · Leaflet</sub>

</td>
<td valign="top">

#### 🖥️ [KVL Hosting Panel](https://github.com/kamaralam1984/KVL-C-Penal)
Hosting control panel used to launch websites, Docker apps and databases, monitor servers and manage customers.
<br/><sub>FastAPI · Next.js · Docker · Agents</sub>

</td>
</tr>
</table>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/divider.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg"/><img src="./assets/divider.svg" alt="" width="100%"/></picture></p>

### 🧰 Tech stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=ts,js,python,dart,nextjs,react,nodejs,nestjs,fastapi,flutter,electron,tailwind&perline=12" alt="Languages and frameworks"/>
  <br/>
  <img src="https://skillicons.dev/icons?i=postgres,mongodb,redis,sqlite,prisma,docker,nginx,cloudflare,linux,apple,git,github&perline=12" alt="Data and infrastructure"/>
</p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/divider.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/divider-light.svg"/><img src="./assets/divider.svg" alt="" width="100%"/></picture></p>

### 🐍 Contributions

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kamaralam1984/kamaralam1984/output/github-snake-dark.svg"/>
    <img alt="Contribution snake animation" src="https://raw.githubusercontent.com/kamaralam1984/kamaralam1984/output/github-snake.svg"/>
  </picture>
</p>

<div align="center">

**Have a business problem that software should solve?** → [kvlbusinesssolutions.com](https://www.kvlbusinesssolutions.com)

</div>
