# LLM 组件练习集

> 2026.08 — 2026.12 · 个人练习

LangChain / LangGraph / LangFlow / MCP / Qdrant / CrewAI 的**单点组件练习**。按主题分目录，每个脚本对应一个知识点。

**说明：这是练习，不是完整项目。** 用于验证"每个技能我都写过代码"，不用于展示系统设计能力。三个完整项目见本账号的 `hr-rag-qa` / `medical-rag-eval` / `dify-it-ticket`。

## 目录

| 目录 | 内容 |
|---|---|
| `langchain/` | LCEL 管道、Prompt 模板、输出解析、FewShot、Memory、Retriever、Tool Calling |
| `langgraph/` | StateGraph、Reducer、Checkpointer、thread_id 断点续跑、interrupt、Command、Send、子图、Supervisor、Flow 编排、持久化恢复 |
| `langflow-mcp/` | LangFlow REST / SSE 调用、FastMCP 服务端（stdio / SSE / Streamable HTTP）、MultiServerMCPClient |
| `qdrant/` | 向量化入库、检索、自建 `BaseCheckpointSaver`（PostgreSQL + msgpack / JSONB） |

## 运行

```bash
pip install -r requirements.txt
cp .env.example .env     # 填入自己的 API Key
python langgraph/某个脚本.py
```

部分脚本需要本地服务：Ollama（bge-m3）、Qdrant、PostgreSQL。README 不含密钥，全部通过环境变量读取。

## 已知问题

部分练习脚本是学习过程中的中间版本，存在未修正的小 bug（如变量名不一致、文件路径笔误）。**不建议直接拿来演示**，以理解知识点为主。
