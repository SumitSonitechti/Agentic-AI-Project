
# ✨ AgentX – Gemini Autonomous AI Assistant

An intelligent **Agentic AI Assistant** powered by Google's Gemini API and Python. AgentX can understand user instructions, decide which tools to use, execute tasks, observe results, and generate meaningful responses.

Built to demonstrate the core concepts of Agentic AI, LLM Function Calling, Tool Integration, and Autonomous Task Execution.

---

## 🚀 Features

- 🧠 **Gemini AI Intelligence:** Uses Google's Gemini API to understand and process user requests.
- 🤖 **Agentic Workflow:** Analyzes tasks and decides which tools to execute.
- 🔧 **Function Calling:** Dynamically selects and calls Python functions.
- 🧮 **Smart Calculator:** Performs mathematical calculations.
- 📚 **Knowledge Retrieval:** Searches predefined educational notes.
- 📅 **Date Assistant:** Retrieves the current date.
- 🔄 **Multi-Step Execution:** Executes a bounded tool-calling loop.
- 💬 **Interactive UI:** Provides a chatbot interface using Streamlit.
- 🆓 **Free-Tier Friendly:** Designed to work within available Gemini API free-tier quotas.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini API | AI reasoning and function calling |
| Gemini 2.5 Flash | Language model |
| Streamlit | Interactive web interface |
| Google Gen AI SDK | Gemini API integration |
| python-dotenv | Secure API key management |

---

## 📁 Project Structure

```text
AgentX-Gemini/
│
├── app.py              # Streamlit user interface
├── agent.py            # Agent logic and Gemini integration
├── tools.py            # Python tools and functions
├── requirements.txt    # Project dependencies
├── .env                # Gemini API key
├── .gitignore          # Files excluded from Git
└── README.md           # Project documentation
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AgentX-Gemini-Autonomous-AI-Agent.git
```

### 2. Navigate to the Project Directory

```bash
cd AgentX-Gemini-Autonomous-AI-Agent
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Get Your Gemini API Key

Generate your API key through Google AI Studio:

🔗 https://aistudio.google.com/apikey

### 6. Configure Environment Variables

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_actual_gemini_api_key
```

**Important:** Never share your API key publicly or upload your `.env` file to GitHub.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 💡 Available AI Agent Tools

| Tool | Description |
|---|---|
| `get_date()` | Retrieves today's date |
| `calculator()` | Performs mathematical calculations |
| `search_notes()` | Searches educational notes |
| `execute_tool()` | Executes the selected Python tool |

---

## 🧪 Example Prompts

Try these prompts after launching AgentX:

**Date Assistant**
```text
What is today's date?
```

**Calculator**
```text
Calculate 500 multiplied by 25.
```

**Mathematics**
```text
Calculate the square root of 625.
```

**Educational Assistant**
```text
Explain Agentic AI.
```

**Knowledge Retrieval**
```text
Explain Machine Learning using my notes.
```

---

## 🧠 How AgentX Works

1. **User Input:** The user provides a task.
2. **Task Understanding:** Gemini analyzes the request.
3. **Tool Selection:** Gemini decides whether a Python tool is required.
4. **Tool Execution:** The selected function executes.
5. **Observation:** Gemini receives the tool output.
6. **Final Response:** Gemini generates the final answer.

```text
          User Input
               |
               v
        Gemini AI Model
               |
               v
       Task Understanding
               |
               v
         Tool Selection
               |
               v
        Python Tool Execution
               |
               v
        Observe Tool Output
               |
               v
        Gemini Final Response
```

---

## 🔐 API & Free Tier Information

AgentX uses the Google Gemini Developer API.

- A Gemini API key is required.
- The project is designed for free-tier development and testing.
- Actual usage is subject to Google's current model availability, quotas, and rate limits.
- Add appropriate error handling when API limits are reached.

Check the latest information:

- [Google AI Studio](https://aistudio.google.com/)
- [Gemini API Pricing](https://ai.google.dev/gemini-api/docs/pricing)
- [Gemini API Rate Limits](https://ai.google.dev/gemini-api/docs/rate-limits)

---

## 🔮 Future Enhancements

- [ ] Web Search Agent
- [ ] PDF Reading and Summarization Agent
- [ ] Multi-Agent Architecture
- [ ] Long-Term Conversational Memory
- [ ] Voice-Based AI Assistant
- [ ] Research and Planning Agent
- [ ] Code Generation Agent
- [ ] Improved Agent Execution Logs

---

## 🎯 Learning Objectives

This project demonstrates practical implementation of:

- Agentic AI Fundamentals
- Large Language Models (LLMs)
- Gemini API Integration
- Function Calling
- Tool-Based AI Systems
- Autonomous Task Execution
- Python Application Development
- Streamlit UI Development

---

## 👨‍💻 Author

**Sumit Soni**

B.Tech CSE (AI & ML) Student

Interested in:
- Artificial Intelligence & Machine Learning
- Generative AI
- Agentic AI
- Cloud Computing
- Software Development

---

## ⭐ Support

If you find this project useful, consider giving it a ⭐ on GitHub!

**Think. Plan. Execute. Powered by Gemini.** ✨

---

*Disclaimer: AgentX is an educational demonstration of a tool-using AI agent. Its tools are predefined Python functions, and its execution loop is limited to five iterations.*
