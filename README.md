# AgentDesk-AI 🤖

### An AI-Powered Customer Support Automation System

AgentDesk-AI is an intelligent customer support automation system built using Python, LangChain, LangGraph, and Google Gemini.

It uses a multi-agent architecture to classify customer queries, retrieve relevant company policies, generate resolutions, execute support actions, and deliver contextual responses.

The system combines **Agentic AI, Retrieval-Augmented Generation (RAG), and workflow orchestration** to automate customer support operations.

---

## 🚀 Key Features

- **Intelligent Query Classification:** Automatically identifies the category of incoming customer queries.
- **Context-Aware Retrieval:** Retrieves relevant company policy information using ChromaDB.
- **AI-Powered Resolution:** Generates solutions based on retrieved knowledge and customer queries.
- **Automated Support Actions:** Executes support-related actions through custom tools.
- **Dynamic Response Generation:** Generates contextual and customer-friendly responses.
- **Multi-Agent Workflow:** Coordinates specialized agents using LangGraph.
- **Performance Monitoring:** Measures execution time across different workflow stages.

---

## 🧠 System Architecture

AgentDesk-AI follows a sequential multi-agent workflow orchestrated using LangGraph.

### Workflow

Customer Query  
↓  
Classifier Agent  
↓  
Retrieval Agent  
↓  
Resolution Agent  
↓  
Action Agent  
↓  
Response Agent  
↓  
Final Customer Response

### Agent Responsibilities

| Agent | Responsibility |
|---|---|
| Classifier Agent | Identifies the category of the customer query. |
| Retrieval Agent | Retrieves relevant information from the knowledge base. |
| Resolution Agent | Generates an appropriate resolution. |
| Action Agent | Executes support actions using available tools. |
| Response Agent | Generates the final customer-facing response. |

---

## 🛠️ Tech Stack

- **Programming Language:** Python
- **LLM:** Google Gemini
- **LLM Framework:** LangChain
- **Agent Orchestration:** LangGraph
- **Vector Database:** ChromaDB
- **Application Interface:** Streamlit
- **Database:** SQLite
- **Environment Management:** Python dotenv

---

## 📂 Project Structure

```text
AgentDesk-AI/
│
├── agents/
│   ├── action.py
│   ├── classifier.py
│   ├── resolution.py
│   ├── response.py
│   └── retrieval.py
│
├── graph/
│   ├── nodes.py
│   ├── state.py
│   └── workflow.py
│
├── knowledge_base/
│   ├── company_policies.txt
│   ├── loader.py
│   └── vector_store.py
│
├── tools/
│   └── ticket_tool.py
│
├── database/
│   └── support.db
│
├── .streamlit/
│   └── config.toml
│
├── app.py
├── llm.py
├── api_test.py
├── timing.py
├── requirements.txt
├── .env.example
└── .gitignore
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd AgentDesk-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

**Windows:**

```powershell
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

You can refer to `.env.example` for the required environment variable.

### 6. Run the application

```bash
streamlit run app.py
```

---

## 📊 Performance Monitoring

The project includes performance measurement functionality to monitor the execution time of individual workflow stages.

This helps identify bottlenecks and optimize the overall response latency.

---

## 🔐 Security

- API credentials are stored in environment variables.
- The `.env` file is excluded from version control.
- Local database and generated vector database files are excluded from version control.

---

## 🔮 Future Improvements

- Expand the range of automated customer support actions.
- Improve retrieval accuracy and contextual understanding.
- Introduce human-in-the-loop escalation.
- Enhance workflow performance and scalability.
- Add conversation history and persistent customer context.

---

## 👩‍💻 Author

Developed as an Agentic AI project exploring multi-agent collaboration, RAG pipelines, and intelligent workflow automation.