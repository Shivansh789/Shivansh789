<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
    <img alt="Shivansh Shrish Tripathi, AI Engineer" src="assets/hero-dark.svg" width="100%">
  </picture>

  <p>
    <a href="#how-my-agents-work"><b>How they work</b></a> &nbsp;·&nbsp;
    <a href="#see-it-work"><b>See it work</b></a> &nbsp;·&nbsp;
    <a href="#what-i-build"><b>What I build</b></a> &nbsp;·&nbsp;
    <a href="#toolbox"><b>Toolbox</b></a> &nbsp;·&nbsp;
    <a href="#recognition"><b>Recognition</b></a> &nbsp;·&nbsp;
    <a href="#lets-talk"><b>Let's talk</b></a>
  </p>

  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/terminal-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/terminal-light.svg">
    <img alt="Terminal: whoami, focus, and an example agent run" src="assets/terminal-dark.svg" width="760">
  </picture>
</div>

## How my agents work

Most of my work is **AI agents that do real work on real data**: finding the root cause of a failed build,
answering questions over Elasticsearch, calling tools through the Model Context Protocol.

The rule I design around is simple. **The model decides what to do and explains the result. Code does the
counting.** Every number comes from deterministic Python, so answers are reproducible and the model cannot
miscount.

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/flow-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/flow-light.svg">
    <img alt="Question, router, LLM agent, tools, Elasticsearch, Python metrics, answer" src="assets/flow-dark.svg" width="100%">
  </picture>
</div>

## See it work

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/chat-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/chat-light.svg">
    <img alt="A chat asking for a pipeline's failure rate, and the computed answer" src="assets/chat-dark.svg" width="760">
  </picture>
</div>

## What I build

<sub>Click a project to expand it.</sub>

<details open>
<summary><b>🔎 Log analyzer</b> · root cause from a log too big for any context window</summary>
<br>

- **Problem:** CI logs run to millions of tokens, far beyond what one model call can read.
- **Approach:** counts the log's tokens, reads the model's context window, and splits the log into the fewest even
  chunks that fit. A small model analyses the chunks in parallel, then a stronger model reduces them to one
  failure report with evidence and a likely fix.
- **Detail that matters:** chunk size is dynamic. The same tool handles a 128k model and a 1M model without
  configuration, and reports its plan so you can see why it chose it.
- **Stack:** Python, OpenAI-compatible APIs, tiktoken, pytest.

</details>

<details>
<summary><b>💬 Elasticsearch chatbot</b> · ask CI/CD questions in plain language</summary>
<br>

- **Problem:** engineers wait on dashboards or ad-hoc requests to learn which stages fail and why.
- **Approach:** a tool-calling agent routes each question to pipeline, stage or group metrics. Python computes the
  numbers: failure rates, bottlenecks, recovery time, linked tickets. The model only routes and formats.
- **Detail that matters:** the data model lives in a YAML file, so it adapts to Spinnaker, Jenkins, GitLab or Argo
  without code changes.
- **Stack:** Python, Elasticsearch, OpenAI tool calling, httpx, Docker Compose, pytest.

</details>

<details>
<summary><b>🧩 MCP servers</b> · structured access to data for any agent</summary>
<br>

- **Problem:** agents need safe, structured ways to search failures, find owners and read tickets.
- **Approach:** FastMCP servers that expose search and lookup tools over Elasticsearch, with session context so
  follow-up questions work.
- **Stack:** Python, FastMCP, Elasticsearch.

</details>

<details>
<summary><b>📚 Failure intelligence with RAG</b> · find the last time this broke</summary>
<br>

- **Problem:** the fix for today's failure is usually in an old bug report nobody finds.
- **Approach:** ingests bugs and trouble reports, turns them into structured records, embeds them into ChromaDB,
  and retrieves similar failures with their owning teams and past resolutions.
- **Stack:** Python, ChromaDB, text-embedding-3, LiteLLM.

</details>

<details>
<summary><b>📏 Agent quality framework</b> · measure agents instead of trusting them</summary>
<br>

- **Problem:** an agent that sounds right can still pick the wrong tool or invent facts.
- **Approach:** traces agent runs with Langfuse and scores them with DeepEval on retrieval relevance, grounding
  and hallucination control. Compares RAG against MCP retrieval on a held-out set.
- **Stack:** Python, Langfuse, DeepEval.

</details>

<!--
Link each project when its repository is public:
  https://github.com/Shivansh789/log-analyzer
  https://github.com/Shivansh789/elasticsearch-agent
-->

## Toolbox

<details open>
<summary><b>Agents and LLM tooling</b></summary>
<br>

<img src="https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white" alt="OpenAI">
<img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangChain">
<img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square" alt="LangGraph">
<img src="https://img.shields.io/badge/Langflow-F24E1E?style=flat-square" alt="Langflow">
<img src="https://img.shields.io/badge/LiteLLM-0A66C2?style=flat-square" alt="LiteLLM">
<img src="https://img.shields.io/badge/FastMCP-1F883D?style=flat-square" alt="FastMCP">

</details>

<details>
<summary><b>Retrieval and data</b></summary>
<br>

<img src="https://img.shields.io/badge/Elasticsearch-005571?style=flat-square&logo=elasticsearch&logoColor=white" alt="Elasticsearch">
<img src="https://img.shields.io/badge/OpenSearch-005EB8?style=flat-square&logo=opensearch&logoColor=white" alt="OpenSearch">
<img src="https://img.shields.io/badge/ChromaDB-FF6446?style=flat-square" alt="ChromaDB">
<img src="https://img.shields.io/badge/Embeddings-6E40C9?style=flat-square" alt="Embeddings">

</details>

<details>
<summary><b>Evaluation and quality</b></summary>
<br>

<img src="https://img.shields.io/badge/Langfuse-000000?style=flat-square" alt="Langfuse">
<img src="https://img.shields.io/badge/DeepEval-6E40C9?style=flat-square" alt="DeepEval">
<img src="https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest">

</details>

<details>
<summary><b>Languages and engineering</b></summary>
<br>

<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI">
<img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker">
<img src="https://img.shields.io/badge/Jenkins-D24939?style=flat-square&logo=jenkins&logoColor=white" alt="Jenkins">
<img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" alt="Git">

</details>

## Recognition

<details>
<summary><b>🏆 Patents and publications</b></summary>
<br>

- **Patent 381098:** Selfie Mask Smart ATM Vending Machine
- **Patent 396732:** Smart Nutrient Tracking Casserole
- **IEMIS 2022 (Springer):** *AI-Based Real-Time Surveillance*
- **AECE 2022 (Springer):** *Selfie Mask Smart ATM Vending Machine*

</details>

<details>
<summary><b>🎓 Education</b></summary>
<br>

B.Tech, Electronics and Communication Engineering. Raj Kumar Goel Institute of Technology (AKTU), 2019 to 2022.

</details>

## Let's talk

I like talking about **AI agents**, **context engineering**, **agent evaluation** and **MCP**.

<a href="https://www.linkedin.com/in/shivansh-shrish-tripathi"><img src="https://img.shields.io/badge/Connect%20on%20LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="Connect on LinkedIn"></a>

<sub>The animated graphics above are plain SVG, generated by
<a href="scripts/build_assets.py"><code>scripts/build_assets.py</code></a>. They have no scripts and no
third-party services.</sub>
