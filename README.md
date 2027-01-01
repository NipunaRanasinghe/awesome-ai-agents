<div align="center">

<!-- title -->

<!--lint ignore no-dead-urls-->

# [![Awesome AI Agents](resources/images/image.jpg)](https://nipunaranasinghe.github.io/awesome-ai-agents/)

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![Projects](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2FNipunaRanasinghe%2Fawesome-ai-agents%2Fmain%2Fresources%2Fbadges%2Fprojects.json)](#contents) [![Contributors](https://img.shields.io/github/contributors/NipunaRanasinghe/awesome-ai-agents)](https://github.com/NipunaRanasinghe/awesome-ai-agents/pulls?q=is%3Apr+is%3Amerged) [![Lint](https://img.shields.io/github/actions/workflow/status/NipunaRanasinghe/awesome-ai-agents/lint.yml?branch=main&label=lint)](https://github.com/NipunaRanasinghe/awesome-ai-agents/actions/workflows/lint.yml) [![Links](https://img.shields.io/github/actions/workflow/status/NipunaRanasinghe/awesome-ai-agents/links.yml?branch=main&label=links)](https://github.com/NipunaRanasinghe/awesome-ai-agents/actions/workflows/links.yml) [![Last commit](https://img.shields.io/github/last-commit/NipunaRanasinghe/awesome-ai-agents?label=updated)](https://github.com/NipunaRanasinghe/awesome-ai-agents/commits/main) [![License: CC0-1.0](https://img.shields.io/badge/license-CC0--1.0-lightgrey)](LICENSE)

<!-- description -->

A curated list of frameworks, tools, and resources for building and deploying AI agents.

<p>
  <a href="https://nipunaranasinghe.github.io/awesome-ai-agents/"><b>🌐 Website</b></a> &nbsp;·&nbsp;
  <a href="CHANGELOG.md"><b>📜 What's new</b></a> &nbsp;·&nbsp;
  <a href="EMERGING.md"><b>🌱 Emerging</b></a> &nbsp;·&nbsp;
  <a href="CONTRIBUTING.md"><b>➕ Add your project</b></a>
</p>

</div>

---

<div align="center">

A huge thank you to all our [amazing contributors](https://github.com/NipunaRanasinghe/awesome-ai-agents/graphs/contributors)! Your contributions make this project better every day.

<a href="https://github.com/NipunaRanasinghe/awesome-ai-agents/graphs/contributors"><img src="https://contrib.rocks/image?repo=NipunaRanasinghe/awesome-ai-agents&columns=20" alt="Contributors"></a>

A special shoutout to all our [stargazers](https://github.com/NipunaRanasinghe/awesome-ai-agents/stargazers) for your support! **Star this repository** to stay updated and help grow the community of AI enthusiasts!

</div>

---

## Contents

- [🌟 Core Frameworks](#-core-frameworks)
- [🚀 Specialized Agents](#-specialized-agents)
  - [💻 Coding Agents](#-coding-agents)
  - [🔬 Research Agents](#-research-agents)
  - [🎨 Creative Agents](#-creative-agents)
  - [🌐 Web & Computer Use Agents](#-web--computer-use-agents)
  - [🗣️ Programming Language Agents](#-programming-language-agents)
  - [🎙️ Voice Agents](#-voice-agents)
- [⚙️ Agent Operations](#-agent-operations)
  - [🧠 Memory](#-memory)
  - [📊 Evaluation](#-evaluation)
  - [📈 Observability](#-observability)
  - [🚀 Deployment](#-deployment)
  - [🔒 Security & Governance](#-security--governance)
  - [🔌 Protocols](#-protocols)
- [📚 Research & Benchmarks](#-research--benchmarks)
  - [📄 Papers](#-papers)
  - [📊 Benchmarks](#-benchmarks)
- [🌐 Community Resources](#-community-resources)
  - [👥 Communities](#-communities)
  - [📰 Newsletters](#-newsletters)

---

## 🌟 Core Frameworks

Frameworks for building and managing AI agents.

| Framework                                                                  | Stars                                                                     | Description                                                                                                                                                                    |
| -------------------------------------------------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [AutoGen](https://github.com/microsoft/autogen)                            | ![](https://img.shields.io/github/stars/microsoft/autogen)                | Multi-agent conversations, GPT-4 integration, customizable workflows                                                                                                           |
| [AutoGPT](https://github.com/Significant-Gravitas/AutoGPT)                 | ![](https://img.shields.io/github/stars/Significant-Gravitas/AutoGPT)     | Autonomous AI agent for task completion, web browsing, and code execution                                                                                                      |
| [MetaGPT](https://github.com/FoundationAgents/MetaGPT)                     | ![](https://img.shields.io/github/stars/FoundationAgents/MetaGPT)         | Simulates software company workflows, role-based agents                                                                                                                        |
| [Neurolink](https://github.com/juspay/neurolink)                           | ![](https://img.shields.io/github/stars/juspay/neurolink)                 | Multi-provider AI agent framework, unifies 12+ LLM providers, workflow orchestration                                                                                           |
| [CrewAI](https://github.com/crewAIInc/crewAI)                              | ![](https://img.shields.io/github/stars/crewAIInc/crewAI)                 | Role-based agent orchestration, task delegation                                                                                                                                |
| [PraisonAI](https://github.com/MervinPraison/PraisonAI)                    | ![](https://img.shields.io/github/stars/MervinPraison/PraisonAI)          | Fastest multi-agent framework (3.77μs), 100+ LLMs, MCP, workflows, Python & JS SDKs                                                                                            |
| [LightAgent](https://github.com/wanxingai/LightAgent)                      | ![](https://img.shields.io/github/stars/wanxingai/LightAgent)             | Lightweight Python agent framework with memory, MCP/SSE, Skills, streaming, and LightSwarm multi-agent collaboration                                                           |
| [LangChain](https://github.com/langchain-ai/langchain)                     | ![](https://img.shields.io/github/stars/langchain-ai/langchain)           | Tool integration, memory management, agent chaining                                                                                                                            |
| [LangGraph](https://github.com/langchain-ai/langgraph)                     | ![](https://img.shields.io/github/stars/langchain-ai/langgraph)           | Stateful, multi-actor applications with LLMs                                                                                                                                   |
| [SuperAGI](https://github.com/TransformerOptimus/SuperAGI)                 | ![](https://img.shields.io/github/stars/TransformerOptimus/SuperAGI)      | Open-source AGI framework, multi-modal agents                                                                                                                                  |
| [Google ADK (Agent Development Kit)](https://github.com/google/adk-python) | ![](https://img.shields.io/github/stars/google/adk-python)                | Code-first Python toolkit for building, evaluating, and deploying sophisticated AI agents                                                                                      |
| [OpenAI Assistants API (SDK)](https://github.com/openai/openai-python)     | ![](https://img.shields.io/github/stars/openai/openai-python)             | Build AI assistants with tools and persistent threads via SDK                                                                                                                  |
| [AgentOps](https://github.com/AgentOps-AI/agentops)                        | ![](https://img.shields.io/github/stars/AgentOps-AI/agentops)             | Monitoring, cost tracking, and benchmarking SDK for agents                                                                                                                     |
| [AgentField](https://github.com/Agent-Field/agentfield)                    | ![](https://img.shields.io/github/stars/Agent-Field/agentfield)           | Open-source control plane for AI agents at scale, with routing, memory, observability, identity, and auth                                                                      |
| [Agentset](https://github.com/agentset-ai/agentset)                        | ![](https://img.shields.io/github/stars/agentset-ai/agentset)             | Production-ready RAG platform with agentic reasoning, hybrid search, and multimodal support                                                                                    |
| [LLMStack](https://github.com/trypromptly/LLMStack)                        | ![](https://img.shields.io/github/stars/trypromptly/LLMStack)             | No-code multi-agent framework with data workflows                                                                                                                              |
| [Agency Swarm](https://github.com/VRSEN/agency-swarm)                      | ![](https://img.shields.io/github/stars/VRSEN/agency-swarm)               | Reliable multi-agent orchestration using OpenAI Assistants API                                                                                                                 |
| [AGiXT](https://github.com/Josh-XT/AGiXT)                                  | ![](https://img.shields.io/github/stars/Josh-XT/AGiXT)                    | Adaptive automation platform with persistent memory                                                                                                                            |
| [Upsonic](https://github.com/Upsonic/Upsonic)                              | ![](https://img.shields.io/github/stars/Upsonic/Upsonic)                  | Reliability layer, model context protocol, task-oriented                                                                                                                       |
| [Taskade](https://github.com/taskade/taskade)                              | ![](https://img.shields.io/github/stars/taskade/taskade)                  | AI-native workspace for building and deploying multi-agent workflows                                                                                                           |
| [Taskade MCP](https://github.com/taskade/mcp)                              | ![](https://img.shields.io/github/stars/taskade/mcp)                      | Open-source MCP toolkit and integrations for building AI agents and automated workflows                                                                                        |
| [AgentVerse](https://github.com/OpenBMB/AgentVerse)                        | ![](https://img.shields.io/github/stars/OpenBMB/AgentVerse)               | Multi-agent simulation environments for research                                                                                                                               |
| [ChatDev](https://github.com/OpenBMB/ChatDev)                              | ![](https://img.shields.io/github/stars/OpenBMB/ChatDev)                  | Collaborative software development agents                                                                                                                                      |
| [Agno](https://github.com/agno-agi/agno)                                   | ![](https://img.shields.io/github/stars/agno-agi/agno)                    | Multi-agent framework, runtime, and control plane for AI products                                                                                                              |
| [Agentlas OS](https://github.com/agentlas-ai/Agentlas-OS)                  | ![][agentlas-stars]                                                       | Apache-2.0 local-first agent OS for portable agent and team packages, cross-host orchestration, MCP/A2A, and verification gates                                                |
| [Composio](https://github.com/ComposioHQ/composio)                         | ![](https://img.shields.io/github/stars/ComposioHQ/composio)              | 100+ integrations for AI agents via function calling, MCP compatible                                                                                                           |
| [PocketFlow](https://github.com/The-Pocket/PocketFlow)                     | ![](https://img.shields.io/github/stars/The-Pocket/PocketFlow)            | Minimalist 100-line LLM framework for agents, workflows, and RAG                                                                                                               |
| [CAMEL](https://github.com/camel-ai/camel)                                 | ![](https://img.shields.io/github/stars/camel-ai/camel)                   | Multi-agent framework for communicative agents research                                                                                                                        |
| [Strands Agents SDK](https://github.com/strands-agents/harness-sdk)        | ![](https://img.shields.io/github/stars/strands-agents/harness-sdk)       | AWS-backed model-driven agent SDK with MCP and multi-provider support                                                                                                          |
| [KodeAgent](https://github.com/barun-saha/kodeagent)                       | ![](https://img.shields.io/github/stars/barun-saha/kodeagent)             | The Minimal Agent Engine to build ReAct & CodeAct agents, with support for code sandbox and observability                                                                      |
| [smolagents](https://github.com/huggingface/smolagents)                    | ![](https://img.shields.io/github/stars/huggingface/smolagents)           | Code-first agent library by Hugging Face, model-agnostic with MCP and sandbox support                                                                                          |
| [LlamaIndex](https://github.com/run-llama/llama_index)                     | ![](https://img.shields.io/github/stars/run-llama/llama_index)            | Data framework for LLM apps with RAG, agents, and 300+ integrations                                                                                                            |
| [Mastra](https://github.com/mastra-ai/mastra)                              | ![](https://img.shields.io/github/stars/mastra-ai/mastra)                 | TypeScript AI framework for agents, workflows, MCP servers, and evals                                                                                                          |
| [Hivekeep](https://github.com/MarlBurroW/hivekeep)                         | ![](https://img.shields.io/github/stars/MarlBurroW/hivekeep)              | Self-hosted platform to run a team of specialized AI agents with persistent memory, a web UI, and Telegram/Slack/Discord/Matrix channels, in a single Bun and SQLite container |
| [Orkas](https://github.com/Orkas-AI/Orkas)                                 | ![](https://img.shields.io/github/stars/Orkas-AI/Orkas)                   | Local-first workspace coordinating specialist AI agents across projects                                                                                                        |
| [fractal](https://github.com/plasma-ai/fractal)                            | ![](https://img.shields.io/github/stars/plasma-ai/fractal)                | Hierarchical coding-agent runtime with bounded autonomous loops, recursive delegation, isolated Git worktrees, persistent SQLite state, and live operator controls             |
| [YYLO](https://github.com/yylo-dev/yylo)                                   | ![](https://img.shields.io/github/stars/yylo-dev/yylo)                    | Command-line orchestrator for coding agents with typed task, validation, merge, and release-readiness boundaries, a dedicated branch/worktree, and risk-based merge review     |
| [SandBase Harness](https://github.com/sandbaseai/sandbase-harness)         | ![](https://img.shields.io/github/stars/sandbaseai/sandbase-harness)      | Local-first, self-hosted TypeScript agent runtime and MCP bridge with sandboxed sessions and audit/replay                                                                      |
| [Tale](https://github.com/tale-project/tale)                               | ![](https://img.shields.io/github/stars/tale-project/tale)                | Self-hosted workspace for people and AI agents, with shared project tasks, manager delegation, persistent sandbox workspaces, and human review of results                      |
| [Raven](https://github.com/EverMind-AI/Raven)                              | ![](https://img.shields.io/github/stars/EverMind-AI/Raven)                | Plans a complex task as a DAG and runs it across built-in and third-party agents, with a self-evolving loop that installs only verified changes                                |
| [Markus](https://github.com/markus-global/markus)                          | ![](https://img.shields.io/github/stars/markus-global/markus)             | Platform for building and running teams of AI agents with roles, task delegation, and persistent memory                                                                        |
| [LazyMind](https://github.com/LazyAGI/LazyMind)                            | ![](https://img.shields.io/github/stars/LazyAGI/LazyMind)                 | Self-hosted AI Skill Runtime with persisted workflow state and artifacts                                                                                                       |
| [Swarms](https://github.com/kyegomez/swarms)                               | ![](https://img.shields.io/github/stars/kyegomez/swarms)                  | Multi-agent orchestration framework for building and running agent swarms                                                                                                      |
| [Ailoy](https://github.com/brekkylab/ailoy)                                | ![](https://img.shields.io/github/stars/brekkylab/ailoy)                  | Open-source agent SDK that gives every agent its own Linux microVM sandbox, with Python, Node.js and Rust APIs                                                                 |
| [kwant](https://github.com/alexsergivan/kwant)                             | ![](https://img.shields.io/github/stars/alexsergivan/kwant)               | Self-hosted team of AI bots in one Rust binary with SQLite: @mention handoffs, scheduled and webhook routines, approval before risky steps                                     |
| [RocketRide](https://github.com/rocketride-org/rocketride-server)          | ![](https://img.shields.io/github/stars/rocketride-org/rocketride-server) | Open source AI meta-harness: build, test and run AI agents in production, with any model                                                                                       |
| [Thoth](https://github.com/SeeleAI/Thoth)                                  | ![](https://img.shields.io/github/stars/SeeleAI/Thoth)                    | Coordinates research agents with persistent work queues, experiment tracking and a local dashboard                                                                             |
| [Alook](https://github.com/alookai/alook)                                  | ![](https://img.shields.io/github/stars/alookai/alook)                    | Open-source workspace where humans and local AI agents (Claude Code, Codex, Cursor, OpenCode) collaborate in shared rooms, channels, and DMs                                   |

[agentlas-stars]: https://img.shields.io/github/stars/agentlas-ai/Agentlas-OS

---

## 🚀 Specialized Agents

Agents designed for specific tasks or industries.

### 💻 Coding Agents

| Name                                                                  | Stars                                                                       | Description                                                                      |
| --------------------------------------------------------------------- | --------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| [SWE-agent](https://github.com/SWE-agent/SWE-agent)                   | ![](https://img.shields.io/github/stars/SWE-agent/SWE-agent)                | AI agent for software engineering tasks                                          |
| [ProPR](https://github.com/integry/propr)                             | ![](https://img.shields.io/github/stars/integry/propr)                      | Turns labeled GitHub issues into PRs using coding agents in parallel containers  |
| [GPT Pilot](https://github.com/Pythagora-io/gpt-pilot)                | ![](https://img.shields.io/github/stars/Pythagora-io/gpt-pilot)             | Assists in writing and debugging code                                            |
| [OpenHands](https://github.com/OpenHands/OpenHands)                   | ![](https://img.shields.io/github/stars/OpenHands/OpenHands)                | Open-source AI software development agents (formerly OpenDevin)                  |
| [Devika](https://github.com/stitionai/devika)                         | ![](https://img.shields.io/github/stars/stitionai/devika)                   | Agentic AI Software Engineer that writes code from natural instructions          |
| [Aider](https://github.com/Aider-AI/aider)                            | ![](https://img.shields.io/github/stars/Aider-AI/aider)                     | AI pair programming in terminal                                                  |
| [Plandex](https://github.com/plandex-ai/plandex)                      | ![](https://img.shields.io/github/stars/plandex-ai/plandex)                 | AI coding engine for complex projects                                            |
| [Gemini CLI](https://github.com/google-gemini/gemini-cli)             | ![](https://img.shields.io/github/stars/google-gemini/gemini-cli)           | Open-source AI agent bringing Gemini to the terminal with MCP support            |
| [AgenticSeek](https://github.com/Fosowl/agenticSeek)                  | ![](https://img.shields.io/github/stars/Fosowl/agenticSeek)                 | Fully local autonomous agent that browses web and codes without APIs             |
| [Cline](https://github.com/cline/cline)                               | ![](https://img.shields.io/github/stars/cline/cline)                        | Autonomous coding agent in VS Code with MCP, browser use, and terminal           |
| [Goose](https://github.com/aaif-goose/goose)                          | ![](https://img.shields.io/github/stars/aaif-goose/goose)                   | Open-source extensible AI agent by Block for engineering tasks                   |
| [bolt.diy](https://github.com/stackblitz-labs/bolt.diy)               | ![](https://img.shields.io/github/stars/stackblitz-labs/bolt.diy)           | AI-powered full-stack web development in the browser with 19+ LLMs               |
| [Atomic Agent](https://github.com/AtomicBot-ai/atomic-agent)          | ![](https://img.shields.io/github/stars/AtomicBot-ai/atomic-agent)          | Local-first CLI and TUI coding agent, open-weight models, 56 tools, MCP          |
| [Orbi](https://github.com/orbi-build/orbi)                            | ![](https://img.shields.io/github/stars/orbi-build/orbi)                    | Takes a labeled GitHub issue to a reviewed PR and a tagged release               |
| [Octomind](https://github.com/muvon/octomind)                         | ![](https://img.shields.io/github/stars/muvon/octomind)                     | CLI coding agent with MCP tools, multiple providers, and daemon mode             |
| [5dive](https://github.com/5dive-ai/5dive)                            | ![](https://img.shields.io/github/stars/5dive-ai/5dive)                     | Self-hosted team of coding agents with an org chart and shared backlog           |
| [Benzi](https://github.com/oooscoos/Benzi)                            | ![](https://img.shields.io/github/stars/oooscoos/Benzi)                     | Compiles a codebase into a queryable index so coding agents read less raw source |
| [3code](https://github.com/capocasa/3code)                            | ![](https://img.shields.io/github/stars/capocasa/3code)                     | Coding agent designed to keep model costs low                                    |
| [Sno Station](https://github.com/sno-ai/sno-station)                  | ![](https://img.shields.io/github/stars/sno-ai/sno-station)                 | Runs Codex, Claude Code and Cursor as one team, with handoff at usage limits     |
| [Codeman](https://github.com/Ark0N/Codeman)                           | ![](https://img.shields.io/github/stars/Ark0N/Codeman)                      | Self-hosted control panel for running Claude Code, Codex and other coding agents |
| [Albatross](https://github.com/morganlinton/Albatross)                | ![](https://img.shields.io/github/stars/morganlinton/Albatross)             | Terminal coding agent with transparent routing across local and hosted models    |
| [Operator OSS](https://github.com/iishyfishyy/operator-oss)           | ![](https://img.shields.io/github/stars/iishyfishyy/operator-oss)           | Runs parallel Claude Code or Codex sessions from one screen in Git worktrees     |
| [omk](https://github.com/dmae97/omk)                                  | ![](https://img.shields.io/github/stars/dmae97/omk)                         | Multi-agent coding CLI that switches models mid-session and gates goals on tests |
| [Aster](https://github.com/Zfinix/aster)                              | ![](https://img.shields.io/github/stars/Zfinix/aster)                       | Open-source agent harness for software engineering work                          |
| [Orchestrator](https://github.com/OrchestratorInc/agent-orchestrator) | ![](https://img.shields.io/github/stars/OrchestratorInc/agent-orchestrator) | Desktop app running 35+ coding agents in parallel, each in its own Git worktree  |
| [Omnigent](https://github.com/omnigent-ai/omnigent)                   | ![](https://img.shields.io/github/stars/omnigent-ai/omnigent)               | Runs Claude Code, Codex, Cursor and custom agents behind one interface           |
| [Frink](https://github.com/benord-labs/frink)                         | ![](https://img.shields.io/github/stars/benord-labs/frink)                  | Desktop-first app for parallel agents and custom workflows                       |
| [AgentBox](https://github.com/madarco/agentbox)                       | ![](https://img.shields.io/github/stars/madarco/agentbox)                   | Runs coding agents in parallel in isolated containers or VMs, local or cloud     |
| [A7s Builder](https://github.com/A7s-AI/a7s-builder)                  | ![](https://img.shields.io/github/stars/A7s-AI/a7s-builder)                 | Full-stack AI product builder for coding agents on Cloudflare (Workers, D1, R2)  |

### 🔬 Research Agents

| Name                                                            | Stars                                                               | Description                                                                                                                |
| --------------------------------------------------------------- | ------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| [GPT Researcher](https://github.com/assafelovic/gpt-researcher) | ![](https://img.shields.io/github/stars/assafelovic/gpt-researcher) | Autonomous agent for comprehensive research                                                                                |
| [Dr. Claw](https://github.com/OpenLAIR/dr-claw)                 | ![](https://img.shields.io/github/stars/OpenLAIR/dr-claw)           | Local research workspace with survey, ideation, experiment, publication, and promotion stages                              |
| [Storm](https://github.com/stanford-oval/storm)                 | ![](https://img.shields.io/github/stars/stanford-oval/storm)        | Multi-agent system for collaborative reasoning                                                                             |
| [DeerFlow](https://github.com/bytedance/deer-flow)              | ![](https://img.shields.io/github/stars/bytedance/deer-flow)        | Framework for deep research with web search and Python execution                                                           |
| [Agon](https://github.com/AutoResearch-Factory/Agon)            | ![](https://img.shields.io/github/stars/AutoResearch-Factory/Agon)  | Prompt Economy orchestrator: reusable scientist/coder/auditor loops instead of per-task prompts, 18 roles, 10+ disciplines |
| [Caesar](https://github.com/jasonzliang/caesar-agent)           | ![](https://img.shields.io/github/stars/jasonzliang/caesar-agent)   | Builds a knowledge graph while exploring the web, then refines drafts via adversarial synthesis                            |
| [AlphaSift](https://github.com/ZhuLinsen/alphasift)             | ![](https://img.shields.io/github/stars/ZhuLinsen/alphasift)        | Multi-market equity research agent with deterministic red-flag cap, walk-forward validation, and 14-tool STDIO MCP         |
| [QuantDinger](https://github.com/OpenByteInc/QuantDinger)       | ![](https://img.shields.io/github/stars/OpenByteInc/QuantDinger)    | Self-hosted financial research platform for agents to study market factors and test Python strategies against a baseline   |
| [HumanPen Skill](https://github.com/humanpen/humanpen-skill)    | ![](https://img.shields.io/github/stars/humanpen/humanpen-skill)    | Academic document rewriting, translation, citation formatting, and condensation via a credit-based cloud service           |

### 🎨 Creative Agents

| Name                                                                                                    | Stars                                                                                       | Description                                                                           |
| ------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| [ShortGPT](https://github.com/RayVentura/ShortGPT)                                                      | ![](https://img.shields.io/github/stars/RayVentura/ShortGPT)                                | Short-form video generation agent                                                     |
| [AI-town](https://github.com/a16z-infra/ai-town)                                                        | ![](https://img.shields.io/github/stars/a16z-infra/ai-town)                                 | Virtual world simulation with AI agents                                               |
| [NotFair](https://github.com/nowork-studio/notfair-plugin)                                              | ![](https://img.shields.io/github/stars/nowork-studio/notfair-plugin)                       | Open-source Claude Code agent skills for SEO, Google Ads, and Meta Ads management     |
| [DESIGN:OS 3D Blender](https://github.com/jangtrinh/design-os-3d-blender)                               | ![](https://img.shields.io/github/stars/jangtrinh/design-os-3d-blender)                     | MCP server and agent skill for building parametric 3D parts in headless Blender       |
| [Mint Three.js Skills](https://github.com/mintdotgg/mint-threejs-skills)                                | ![](https://img.shields.io/github/stars/mintdotgg/mint-threejs-skills)                      | Coding-agent skills and visual QA harness for Three.js and WebGL scenes               |
| [Akii SEO & AI Search Optimizer](https://github.com/akii-technologies-ltd/akii-seo-ai-search-optimizer) | ![](https://img.shields.io/github/stars/akii-technologies-ltd/akii-seo-ai-search-optimizer) | Claude Code plugin for technical SEO audits, structured data and AI-search visibility |
| [motion-skills](https://github.com/iart-ai/motion-skills)                                               | ![](https://img.shields.io/github/stars/iart-ai/motion-skills)                              | Agent skills for making motion graphics, animation and video with coding agents       |
| [ViralForge](https://github.com/fendouai/ViralForge)                                                    | ![](https://img.shields.io/github/stars/fendouai/ViralForge)                                | Video structure analysis and editable project tools for agents                        |

### 🌐 Web & Computer Use Agents

| Name                                                                      | Stars                                                                     | Description                                                                                                      |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| [Browser Use](https://github.com/browser-use/browser-use)                 | ![](https://img.shields.io/github/stars/browser-use/browser-use)          | Make websites accessible for AI agents, automate tasks with ease                                                 |
| [NanoBrowser](https://github.com/nanobrowser/nanobrowser)                 | ![](https://img.shields.io/github/stars/nanobrowser/nanobrowser)          | TypeScript-based AI browsing agent                                                                               |
| [Firecrawl](https://github.com/firecrawl/firecrawl)                       | ![](https://img.shields.io/github/stars/firecrawl/firecrawl)              | Turn websites into LLM-ready markdown or structured data                                                         |
| [Crawl4AI](https://github.com/unclecode/crawl4ai)                         | ![](https://img.shields.io/github/stars/unclecode/crawl4ai)               | Open-source LLM-friendly web crawler and scraper                                                                 |
| [Stagehand](https://github.com/browserbase/stagehand)                     | ![](https://img.shields.io/github/stars/browserbase/stagehand)            | AI browser automation framework with natural language and code                                                   |
| [Xquik](https://github.com/Xquik-dev/x-twitter-scraper)                   | ![](https://img.shields.io/github/stars/Xquik-dev/x-twitter-scraper)      | X/Twitter data and action API (REST, MCP, webhooks) that agents call for search, monitoring, and posting         |
| [Skyvern](https://github.com/Skyvern-AI/skyvern)                          | ![](https://img.shields.io/github/stars/Skyvern-AI/skyvern)               | Browser automation agent using LLMs and computer vision to complete web workflows                                |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp)             | ![](https://img.shields.io/github/stars/microsoft/playwright-mcp)         | MCP server exposing Playwright browser automation to AI agents                                                   |
| [Agent S](https://github.com/simular-ai/Agent-S)                          | ![](https://img.shields.io/github/stars/simular-ai/Agent-S)               | Open framework for computer-use agents that operate desktop GUIs like a human                                    |
| [UI-TARS Desktop](https://github.com/bytedance/UI-TARS-desktop)           | ![](https://img.shields.io/github/stars/bytedance/UI-TARS-desktop)        | GUI agent by ByteDance that controls desktop and browser via natural language, built on the UI-TARS vision model |
| [agent-qa](https://github.com/vostride/agent-qa)                          | ![](https://img.shields.io/github/stars/vostride/agent-qa)                | Self-improving QA agent for natural-language web and mobile tests                                                |
| [ESP32 iPhone Agent](https://github.com/onehumanbeing/esp32-iphone-agent) | ![](https://img.shields.io/github/stars/onehumanbeing/esp32-iphone-agent) | Lets a vision model operate a real iPhone through a $7 ESP32 using AirPlay and USB HID                           |
| [Oh My Android](https://github.com/ateymoori/oh-my-android)               | ![](https://img.shields.io/github/stars/ateymoori/oh-my-android)          | macOS app that runs the Android Emulator and exposes it to AI agents through a built-in MCP server               |
| [Firecrawl MCP Server](https://github.com/firecrawl/firecrawl-mcp-server) | ![](https://img.shields.io/github/stars/firecrawl/firecrawl-mcp-server)   | Official Firecrawl MCP server for web search, scraping and crawling                                              |
| [OpenMausBot](https://github.com/milind-soni/OpenMausBot)                 | ![](https://img.shields.io/github/stars/milind-soni/OpenMausBot)          | Self-hosted chat app of AI bots, each a local Claude Code or Codex agent with its own cloud computer             |

### 🗣️ Programming Language Agents

Agents and frameworks specialized for specific programming languages.

| Name                                                                     | Language   | Stars                                                                    | Description                                    |
| ------------------------------------------------------------------------ | ---------- | ------------------------------------------------------------------------ | ---------------------------------------------- |
| [TypeChat](https://github.com/microsoft/TypeChat)                        | TypeScript | ![](https://img.shields.io/github/stars/microsoft/TypeChat)              | Type-safe LLM outputs using TypeScript types   |
| [LangChain.js](https://github.com/langchain-ai/langchainjs)              | JavaScript | ![](https://img.shields.io/github/stars/langchain-ai/langchainjs)        | JS version of LangChain                        |
| [Semantic Kernel](https://github.com/microsoft/semantic-kernel)          | C#/.NET    | ![](https://img.shields.io/github/stars/microsoft/semantic-kernel)       | Integrate LLMs into .NET apps                  |
| [LangChain4j](https://github.com/langchain4j/langchain4j)                | Java       | ![](https://img.shields.io/github/stars/langchain4j/langchain4j)         | Java implementation of LangChain               |
| [Haystack](https://github.com/deepset-ai/haystack)                       | Python     | ![](https://img.shields.io/github/stars/deepset-ai/haystack)             | Search and question answering agents           |
| [LangChain.rb](https://github.com/patterns-ai-core/langchainrb)          | Ruby       | ![](https://img.shields.io/github/stars/patterns-ai-core/langchainrb)    | Ruby implementation of LangChain               |
| [LangChainGo](https://github.com/tmc/langchaingo)                        | Go         | ![](https://img.shields.io/github/stars/tmc/langchaingo)                 | Go implementation for LLM orchestration        |
| [OpenAI Agents (Python)](https://github.com/openai/openai-agents-python) | Python     | ![](https://img.shields.io/github/stars/openai/openai-agents-python)     | Lightweight, provider-agnostic agent framework |
| [Swarms-rs](https://github.com/The-Swarm-Corporation/swarms-rs)          | Rust       | ![](https://img.shields.io/github/stars/The-Swarm-Corporation/swarms-rs) | Swarm-based agent orchestration in Rust        |
| [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm)             | JavaScript | ![](https://img.shields.io/github/stars/Mintplex-Labs/anything-llm)      | All-in-one AI agent builder with RAG and UI    |

### 🎙️ Voice Agents

Frameworks for building real-time voice and conversational AI agents.

| Name                                                            | Stars                                                                | Description                                                                             |
| --------------------------------------------------------------- | -------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| [Pipecat](https://github.com/pipecat-ai/pipecat)                | ![](https://img.shields.io/github/stars/pipecat-ai/pipecat)          | Open-source framework for building real-time voice and multimodal conversational agents |
| [LiveKit Agents](https://github.com/livekit/agents)             | ![](https://img.shields.io/github/stars/livekit/agents)              | Framework for real-time voice AI agents with WebRTC transport, built on LiveKit         |
| [TEN Framework](https://github.com/TEN-framework/ten-framework) | ![](https://img.shields.io/github/stars/TEN-framework/ten-framework) | Open-source framework for real-time conversational voice agents with multimodal support |
| [PlaceCall](https://github.com/voygr-tech/placecall)            | ![](https://img.shields.io/github/stars/voygr-tech/placecall)        | Agent skill and remote MCP server that phone US businesses and return the call outcome  |

---

## ⚙️ Agent Operations

Tools and systems for managing AI agents.

### 🧠 Memory

| Name                                                                   | Stars                                                                    | Description                                                                             |
| ---------------------------------------------------------------------- | ------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- |
| [Letta (formerly MemGPT)](https://github.com/letta-ai/letta)           | ![](https://img.shields.io/github/stars/letta-ai/letta)                  | Dynamic, adaptive agent memory system                                                   |
| [Mem0](https://github.com/mem0ai/mem0)                                 | ![](https://img.shields.io/github/stars/mem0ai/mem0)                     | Universal memory layer for AI agents                                                    |
| [ChromaDB](https://github.com/chroma-core/chroma)                      | ![](https://img.shields.io/github/stars/chroma-core/chroma)              | Vector DB for memory/context                                                            |
| [Weaviate](https://github.com/weaviate/weaviate)                       | ![](https://img.shields.io/github/stars/weaviate/weaviate)               | Scalable vector DB for semantic memory                                                  |
| [Mnemoverse](https://github.com/mnemoverse/mcp-memory-server)          | ![](https://img.shields.io/github/stars/mnemoverse/mcp-memory-server)    | MIT MCP memory server; a hosted engine re-ranks recall from reported outcomes           |
| [Fidelis Memory](https://github.com/hermes-labs-ai/fidelis)            | ![](https://img.shields.io/github/stars/hermes-labs-ai/fidelis)          | Local-first MCP memory: local vector recall, optional keyword+vector hybrid mode        |
| [Screenpipe](https://github.com/screenpipe/screenpipe)                 | ![](https://img.shields.io/github/stars/screenpipe/screenpipe)           | Source-available screen/audio history for agents via MCP and a local API                |
| [Busabase](https://github.com/busabase/busabase)                       | ![](https://img.shields.io/github/stars/busabase/busabase)               | Open-source agent workspace with auditable, permission-aware ChangeRequests             |
| [SuperLocalMemory](https://github.com/qualixar/superlocalmemory)       | ![](https://img.shields.io/github/stars/qualixar/superlocalmemory)       | Local-first governed memory shared across Claude Code, Codex, Cursor and any MCP client |
| [deja-vu](https://github.com/vshulcz/deja-vu)                          | ![](https://img.shields.io/github/stars/vshulcz/deja-vu)                 | Local cross-session memory, search, file recovery, and MCP server for 43 coding agents  |
| [ClickHouse Loom](https://github.com/ClickHouse/loom)                  | ![](https://img.shields.io/github/stars/ClickHouse/loom)                 | Self-hosted MCP memory for coding agents that flags lessons when linked code changes    |
| [Lobu](https://github.com/lobu-ai/lobu)                                | ![](https://img.shields.io/github/stars/lobu-ai/lobu)                    | Context layer and ontology so agents share the same company entities and metrics        |
| [QuoteMem](https://github.com/QuoteMem/QuoteMem)                       | ![](https://img.shields.io/github/stars/QuoteMem/QuoteMem)               | Stores agent memories with source quotes and a history of changes                       |

### 📊 Evaluation

| Name                                                            | Stars                                                             | Description                                                                           |
| --------------------------------------------------------------- | ----------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| [AgentBench](https://github.com/THUDM/AgentBench)               | ![](https://img.shields.io/github/stars/THUDM/AgentBench)         | Multi-environment testing for agents                                                  |
| [LangTrace](https://github.com/Scale3-Labs/langtrace)           | ![](https://img.shields.io/github/stars/Scale3-Labs/langtrace)    | Monitoring and trace visualization                                                    |
| [agenttrace](https://github.com/luoyuctl/agenttrace)            | ![](https://img.shields.io/github/stars/luoyuctl/agenttrace)      | Local TUI and reports for AI coding agent session cost, latency, failures, and health |
| [ax](https://github.com/Necmttn/ax)                             | ![](https://img.shields.io/github/stars/Necmttn/ax)               | Local-first evidence graph for coding-agent sessions, tool calls, skills, and cost    |
| [Agent Evaluation](https://github.com/awslabs/agent-evaluation) | ![](https://img.shields.io/github/stars/awslabs/agent-evaluation) | Benchmarking agent capabilities                                                       |
| [Simple Evals](https://github.com/openai/simple-evals)          | ![](https://img.shields.io/github/stars/openai/simple-evals)      | OpenAI's lightweight LLM evaluation library                                           |
| [agentest](https://github.com/srpadmanabhuni/agentest)          | ![](https://img.shields.io/github/stars/srpadmanabhuni/agentest)  | Offline pytest checks of agent traces for false success claims and unauthorized tools |

### 📈 Observability

Tracing, monitoring, and debugging tools for agents in production.

| Name                                                             | Stars                                                                 | Description                                                                                           |
| ---------------------------------------------------------------- | --------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| [Langfuse](https://github.com/langfuse/langfuse)                 | ![](https://img.shields.io/github/stars/langfuse/langfuse)            | Open-source LLM engineering platform for tracing, prompt management, and evaluations                  |
| [Arize Phoenix](https://github.com/Arize-ai/phoenix)             | ![](https://img.shields.io/github/stars/Arize-ai/phoenix)             | Open-source AI observability with OpenTelemetry tracing, evals, and agent debugging                   |
| [Helicone](https://github.com/Helicone/helicone)                 | ![](https://img.shields.io/github/stars/Helicone/helicone)            | Open-source LLM observability with one-line integration for cost and usage tracking                   |
| [OpenLLMetry](https://github.com/traceloop/openllmetry)          | ![](https://img.shields.io/github/stars/traceloop/openllmetry)        | OpenTelemetry-based instrumentation for LLM and agent frameworks                                      |
| [Laminar](https://github.com/lmnr-ai/lmnr)                       | ![](https://img.shields.io/github/stars/lmnr-ai/lmnr)                 | Open-source platform for tracing and evaluating AI agents                                             |
| [Noveum Trace](https://github.com/Noveum/noveum-trace)           | ![](https://img.shields.io/github/stars/Noveum/noveum-trace)          | Python SDK for tracing LLM calls and agent workflows in the hosted Noveum platform                    |
| [OrcaReplay](https://github.com/Continuum-AI-Corp/OrcaReplay)    | ![](https://img.shields.io/github/stars/Continuum-AI-Corp/OrcaReplay) | Records a coding-agent run below the harness and replays it offline byte-for-byte                     |
| [Bifrost](https://github.com/maximhq/bifrost)                    | ![](https://img.shields.io/github/stars/maximhq/bifrost)              | OpenAI-compatible LLM gateway with multi-provider routing, failover, and tracing                      |
| [traceroot](https://github.com/traceroot-ai/traceroot)           | ![](https://img.shields.io/github/stars/traceroot-ai/traceroot)       | Open-source platform for tracing agents and flagging failing production runs with LLM-judge detectors |

### 🚀 Deployment

| Name                                                            | Stars                                                              | Description                                                                                       |
| --------------------------------------------------------------- | ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------- |
| [E2B](https://github.com/e2b-dev/E2B)                           | ![](https://img.shields.io/github/stars/e2b-dev/E2B)               | Secure sandboxed environments for agents                                                          |
| [Modal](https://github.com/modal-labs/modal-client)             | ![](https://img.shields.io/github/stars/modal-labs/modal-client)   | Serverless runtime for AI workloads                                                               |
| [Agent Barn](https://github.com/aai-labs/agent-barn)            | ![](https://img.shields.io/github/stars/aai-labs/agent-barn)       | Control plane for AI agent teams on your own Kubernetes cluster (Helm)                            |
| [Warren](https://github.com/jayminwest/warren)                  | ![](https://img.shields.io/github/stars/jayminwest/warren)         | Runs coding agents with isolation, lifecycle management, spend limits, recovery, and Git delivery |
| [Agent Substrate](https://github.com/agent-substrate/substrate) | ![](https://img.shields.io/github/stars/agent-substrate/substrate) | Kubernetes runtime that runs agents in gVisor or microVM sandboxes and suspends idle ones         |
| [Buddy Sandbox SDK](https://github.com/buddy/sandbox-sdk)       | ![](https://img.shields.io/github/stars/buddy/sandbox-sdk)         | TypeScript SDK that creates isolated Ubuntu sandboxes in the Buddy.Works cloud and runs commands  |
| [agentgateway](https://github.com/agentgateway/agentgateway)    | ![](https://img.shields.io/github/stars/agentgateway/agentgateway) | Proxy for routing, securing and observing agent traffic over MCP and A2A                          |
| [TestMu Embody](https://github.com/LambdaTest/embody)           | ![](https://img.shields.io/github/stars/LambdaTest/embody)         | Leases Macs, Linux VMs, emulators, simulators, and real phones to agents over MCP (paid service)  |

### 🔒 Security & Governance

| Name                                                                                 | Stars                                                                        | Description                                                                                |
| ------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| [Agent Governance Toolkit](https://github.com/microsoft/agent-governance-toolkit)    | ![](https://img.shields.io/github/stars/microsoft/agent-governance-toolkit)  | Policy enforcement, zero-trust identity, and execution sandboxing for autonomous AI agents |
| [Garak](https://github.com/NVIDIA/garak)                                             | ![](https://img.shields.io/github/stars/NVIDIA/garak)                        | LLM vulnerability scanner - probes for prompt injection, data leakage, and hallucination   |
| [Presidio](https://github.com/data-privacy-stack/presidio)                           | ![](https://img.shields.io/github/stars/data-privacy-stack/presidio)         | PII detection, redaction, and anonymization across text, images, and structured data       |
| [Guardrails AI](https://github.com/guardrails-ai/guardrails)                         | ![](https://img.shields.io/github/stars/guardrails-ai/guardrails)            | Output validation and guardrails for LLM responses                                         |
| [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)                         | ![](https://img.shields.io/github/stars/NVIDIA-NeMo/Guardrails)              | Programmable guardrails for LLM-based conversational systems                               |
| [sofagent](https://github.com/KongFangXun/sofagent)                                  | ![](https://img.shields.io/github/stars/KongFangXun/sofagent)                | Commit-time audit harness for coding agents - git-diff rules, HMAC audit trail, rollback   |
| [hermes-jailbench](https://github.com/hermes-labs-ai/hermes-jailbench)               | ![](https://img.shields.io/github/stars/hermes-labs-ai/hermes-jailbench)     | Deterministic jailbreak regression benchmark for known-pattern attacks                     |
| [LintLang](https://github.com/hermes-labs-ai/lintlang)                               | ![](https://img.shields.io/github/stars/hermes-labs-ai/lintlang)             | Zero-LLM static analysis for agent configs, tool descriptions, and prompts                 |
| [Little Canary](https://github.com/hermes-labs-ai/little-canary)                     | ![](https://img.shields.io/github/stars/hermes-labs-ai/little-canary)        | Sacrificial-canary prompt-injection preflight (block / flag / pass)                        |
| [AffixIO](https://github.com/AffixIO/SDK)                                            | ![](https://img.shields.io/github/stars/AffixIO/SDK)                         | Policy gate for agent tool calls with signed allow or deny decisions, verified offline     |
| [Dark-Moon](https://github.com/ASCIT31/Dark-Moon)                                    | ![](https://img.shields.io/github/stars/ASCIT31/Dark-Moon)                   | Autonomous AI pentest CLI/SDK with 50 specialist agents and an OWASP LLM Top 10 agent      |
| [Agent Payment Node](https://github.com/nuanu-ai/agent-payment-node)                 | ![](https://img.shields.io/github/stars/nuanu-ai/agent-payment-node)         | Local payment runtime for agents with owner-set spending limits and per-command approval   |
| [Agent Reliability Analyzer](https://github.com/trustabl/agent-reliability-analyzer) | ![](https://img.shields.io/github/stars/trustabl/agent-reliability-analyzer) | Offline scanner that finds and fixes reliability gaps in agent and MCP code                |
| [Rook](https://github.com/LambdaTest/rook)                                           | ![](https://img.shields.io/github/stars/LambdaTest/rook)                     | Proprietary CLI that scans agent configs and runs adversarial tests against live agents    |

### 🔌 Protocols

Open protocols and implementations for agent-to-tool and agent-to-agent interoperability.

| Name                                                                                   | Stars                                                                              | Description                                                                             |
| -------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| [Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol) | ![](https://img.shields.io/github/stars/modelcontextprotocol/modelcontextprotocol) | Anthropic's open protocol standardizing how AI agents connect to tools and data sources |
| [MCP Servers](https://github.com/modelcontextprotocol/servers)                         | ![](https://img.shields.io/github/stars/modelcontextprotocol/servers)              | Official collection of reference MCP server implementations                             |
| [A2A](https://github.com/a2aproject/A2A)                                               | ![](https://img.shields.io/github/stars/a2aproject/A2A)                            | Open protocol started by Google for agent-to-agent communication across frameworks      |
| [FastMCP](https://github.com/PrefectHQ/fastmcp)                                        | ![](https://img.shields.io/github/stars/PrefectHQ/fastmcp)                         | Pythonic framework for building MCP servers and clients                                 |
| [AGENTS.md](https://github.com/agentsmd/agents.md)                                     | ![](https://img.shields.io/github/stars/agentsmd/agents.md)                        | Open format for giving coding agents project-specific instructions                      |

---

## 📚 Research & Benchmarks

Key research papers, benchmarks, and surveys on AI agents.

### 📄 Papers

| Title                                                                                      | Link                                                    | Description                                                                                                       |
| ------------------------------------------------------------------------------------------ | ------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| The Rise of LLM-Based Agents                                                               | [arXiv](https://arxiv.org/abs/2309.07864)               | Comprehensive survey on LLM-based agents                                                                          |
| Tool Learning with Foundation Models                                                       | [arXiv](https://arxiv.org/abs/2304.08354)               | Tool usage in AI agents                                                                                           |
| Multi-Agent Collaboration                                                                  | [arXiv](https://arxiv.org/abs/2308.08262)               | Collaboration in multi-agent systems                                                                              |
| Large Language Model based Multi-Agents                                                    | [arXiv](https://arxiv.org/abs/2312.01845)               | Survey of progress and challenges                                                                                 |
| Agentic AI Systems                                                                         | [arXiv](https://arxiv.org/abs/2401.08231)               | Components and applications of agentic AI                                                                         |
| A Survey on LLM-based Autonomous Agents                                                    | [arXiv](https://arxiv.org/abs/2308.11432)               | Focus on autonomous LLM agents                                                                                    |
| OptimAI: Optimization from Natural Language Using LLM-Powered AI Agents                    | [arXiv](https://arxiv.org/abs/2504.16918)               | Four-agent pipeline with bandit scheduling turns optimization problems into solver code                           |
| Training Agents to Evolve with Their Harness (HAT)                                         | [arXiv](https://arxiv.org/abs/2608.15763)               | Harness-aware training for a live-commerce agent, with evaluation on changing skills, tools, prompts, and hooks   |
| The Agent Loop: A Survey of Control Strategies, Skills, and Harnesses                      | [SSRN](https://ssrn.com/abstract=7186738)               | Control strategies, agentic RL, termination and recovery, skills, and harnesses around the agent loop             |
| AgonAlpha: Autonomous Alpha Discovery                                                      | [arXiv](https://arxiv.org/abs/2608.11250)               | Alpha-mining agents with an adversarial reviewer that re-runs and can veto results                                |
| AutoSR: Automatic Symbolic Regression by Searching Research States                         | [arXiv](https://arxiv.org/abs/2608.16876)               | Proposer and reviewer agents that search research states for symbolic regression                                  |
| What's Missing in Autonomous Research? A Systematization                                   | [DOI](https://doi.org/10.21203/rs.3.rs-10060294/v1)     | Survey of 56 autonomous research systems on seven axes; only 4 gate paper-level claims before release             |
| Harness Engineering for Language Agents: The Harness Layer as Control, Agency, and Runtime | [DOI](https://doi.org/10.20944/preprints202603.1756.v2) | Control, agency, and runtime (CAR) view of the agent harness, with an audit of 63 works and HarnessCard reporting |
| AutoNumerics: An Autonomous, PDE-Agnostic Multi-Agent Pipeline                             | [arXiv](https://arxiv.org/abs/2602.17607)               | Agents build and verify classical PDE solvers from plain language; lowest error on all 5 CodePDE tasks            |

### 📊 Benchmarks

| Name                                                                  | Stars                                                                     | Description                                                                                            |
| --------------------------------------------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| [ToolBench](https://github.com/OpenBMB/ToolBench)                     | ![](https://img.shields.io/github/stars/OpenBMB/ToolBench)                | Benchmark for tool learning                                                                            |
| [SOTOPIA-π](https://github.com/sotopia-lab/sotopia-pi)                | ![](https://img.shields.io/github/stars/sotopia-lab/sotopia-pi)           | Social intelligence benchmark for multi-agent systems                                                  |
| [PerspectiveGap](https://github.com/WhymustIhaveaname/PerspectiveGap) | ![](https://img.shields.io/github/stars/WhymustIhaveaname/PerspectiveGap) | Benchmark for writing orchestration prompts in multi-agent systems, 110 scenarios across 10 topologies |
| [ClawBench](https://github.com/TIGER-AI-Lab/ClawBench)                | ![](https://img.shields.io/github/stars/TIGER-AI-Lab/ClawBench)           | Live-web browser-agent benchmark with 283 tasks across 163 real websites                               |
| [WebsiteBench](https://github.com/TIGER-AI-Lab/WebsiteBench)          | ![](https://img.shields.io/github/stars/TIGER-AI-Lab/WebsiteBench)        | Benchmark for rebuilding full-stack websites from browser exploration                                  |
| [SciΠvot](https://github.com/AutoResearch-Factory/SciPIvot)           | ![](https://img.shields.io/github/stars/AutoResearch-Factory/SciPIvot)    | Benchmark of 248 research-judgment calls from real research projects                                   |

---

## 🌐 Community Resources

Join the conversation and stay updated on AI agent developments.

### 👥 Communities

| Name                  | Link                                                       | Description                                            |
| --------------------- | ---------------------------------------------------------- | ------------------------------------------------------ |
| LangChain Community   | [Discord](https://discord.gg/langchain)                    | Active developer community                             |
| AutoGen Discussions   | [GitHub](https://github.com/microsoft/autogen/discussions) | Microsoft AutoGen community forum                      |
| AgentOps Discord      | [Join](https://discord.gg/agentops)                        | Developer space for observability and testing agents   |
| Letta AI Community    | [Discord](https://discord.gg/letta)                        | Discussions on adaptive memory in AI agents            |
| Agentic AI Foundation | [Website](https://aaif.io)                                 | Linux Foundation home of MCP, A2A, goose and AGENTS.md |

### 📰 Newsletters

| Name                        | Link                                                | Description                                                                                     |
| --------------------------- | --------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| The Batch (DeepLearning.AI) | [Subscribe](https://www.deeplearning.ai/the-batch/) | Weekly AI industry insights                                                                     |
| AI Tools Radar Daily Brief  | [Subscribe](https://aitoolsradar.com/en/newsletter) | Daily AI news, model releases, and tool updates with original source links and a public archive |

---

## Contributing

Your contributions are welcome! Here's how to get started:

- Fork the [repository](https://github.com/NipunaRanasinghe/awesome-ai-agents/fork) and clone it locally.
- Add your resource to the appropriate section in `README.md`.
- Ensure the resource is:
  - Relevant to AI agents.
  - Actively maintained (updated within the last 6 months).
  - Includes a brief description and link.
- Submit a pull request with a clear description of your changes.

For more details, see the [CONTRIBUTING.md](CONTRIBUTING.md) guide. Newer projects that don't yet meet the adoption bar can go in [EMERGING.md](EMERGING.md).
