<h1 align="center">Hi, I'm Shivansh 👋</h1>

<p align="center">
  <b>AI Engineer</b> · Bengaluru, India<br/>
  <i>Turning noisy CI/CD logs and raw data into answers.</i>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/AI%20Agents-6E40C9?style=for-the-badge" alt="AI Agents"/>
  <img src="https://img.shields.io/badge/RAG-0A66C2?style=for-the-badge" alt="RAG"/>
  <img src="https://img.shields.io/badge/MCP-1F883D?style=for-the-badge" alt="MCP"/>
  <img src="https://img.shields.io/badge/Context%20Engineering-D29922?style=for-the-badge" alt="Context Engineering"/>
  <img src="https://img.shields.io/badge/Agent%20Evaluation-CF222E?style=for-the-badge" alt="Agent Evaluation"/>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/shivansh-shrish-tripathi"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <img src="https://img.shields.io/github/followers/Shivansh789?style=flat-square&logo=github&label=Followers" alt="GitHub followers"/>
</p>

---

## 🧭 What I do

I build **AI agents that do real work**: they read a failed build's logs and name the root cause, answer questions
over live Elasticsearch data, and call tools through the Model Context Protocol. Most of my work is Python on CI/CD
and observability problems.

**The principle I follow:** the model decides *what to do* and explains the result. Code does the counting.
Numbers come from deterministic Python, so they are reproducible and the model cannot miscount.

## 🛠️ What I've built

| | Project | How it works |
|---|---|---|
| 🔎 | **Log analyzer** | Sizes chunks to the model's context window, analyses each chunk in parallel with a small model, then a larger model reduces them to one root-cause report. |
| 💬 | **Elasticsearch chatbot** | A tool-calling agent that routes a question to pipeline, stage or group metrics and formats the result. Works on any CI/CD schema through a YAML config. |
| 🧩 | **MCP servers** | FastMCP tools over Elasticsearch for failure discovery, ownership tracking and ticket lookup, so agents get structured access to data. |
| 📚 | **RAG for failure intelligence** | Ingests bugs and trouble reports, stores embeddings in ChromaDB, and retrieves similar past failures with their owners and fixes. |
| 📏 | **Agent quality framework** | Traces agents with Langfuse and scores them with DeepEval for relevance, grounding and hallucination control. |

<!-- Link each project here once its repository is public:
- https://github.com/Shivansh789/log-analyzer
- https://github.com/Shivansh789/elasticsearch-agent
-->

## ⚙️ How my agents work

```mermaid
flowchart LR
    Q([Question]) --> R{Router}
    R -- greeting --> M[Menu]
    R -- question --> A[LLM agent]
    A -- picks tool + time window --> T[Tools]
    T --> D[(Elasticsearch)]
    D --> P[Python computes metrics]
    P --> A
    A --> O([Answer as tables])
```

## 🧰 Tech

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white" alt="OpenAI"/>
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangChain"/>
  <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square" alt="LangGraph"/>
  <img src="https://img.shields.io/badge/Langflow-F24E1E?style=flat-square" alt="Langflow"/>
  <img src="https://img.shields.io/badge/LiteLLM-0A66C2?style=flat-square" alt="LiteLLM"/>
  <img src="https://img.shields.io/badge/FastMCP-1F883D?style=flat-square" alt="FastMCP"/>
  <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/Elasticsearch-005571?style=flat-square&logo=elasticsearch&logoColor=white" alt="Elasticsearch"/>
  <img src="https://img.shields.io/badge/OpenSearch-005EB8?style=flat-square&logo=opensearch&logoColor=white" alt="OpenSearch"/>
  <img src="https://img.shields.io/badge/ChromaDB-FF6446?style=flat-square" alt="ChromaDB"/>
  <img src="https://img.shields.io/badge/Langfuse-000000?style=flat-square" alt="Langfuse"/>
  <img src="https://img.shields.io/badge/DeepEval-6E40C9?style=flat-square" alt="DeepEval"/>
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker"/>
  <img src="https://img.shields.io/badge/Jenkins-D24939?style=flat-square&logo=jenkins&logoColor=white" alt="Jenkins"/>
  <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" alt="Git"/>
  <img src="https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest"/>
</p>

## 🏆 Patents and publications

- **Patent 381098:** Selfie Mask Smart ATM Vending Machine
- **Patent 396732:** Smart Nutrient Tracking Casserole
- **IEMIS 2022 (Springer):** *AI-Based Real-Time Surveillance*
- **AECE 2022 (Springer):** *Selfie Mask Smart ATM Vending Machine*

## 🎓 Education

B.Tech, Electronics and Communication Engineering. Raj Kumar Goel Institute of Technology (AKTU), 2019 to 2022.

---

<p align="center"><i>Open to conversations about AI agents, RAG and MCP. Find me on
<a href="https://www.linkedin.com/in/shivansh-shrish-tripathi">LinkedIn</a>.</i></p>
