# 🧮 Structured Calculator Tool Agent (Groq Powered)

A professional-grade demonstration of **JSON schema enforcement**, **tool decision logic**, and **manual function routing** in an agentic AI system.

This project showcases how to build a deterministic, tool-augmented LLM agent using:

- ✅ Groq LLM
- ✅ Structured JSON outputs
- ✅ Pydantic schema validation
- ✅ Controlled tool execution
- ✅ Streamlit deployment

---

## 🚀 Live Demo

👉 https://your-app-name.streamlit.app  
*(Replace with your deployed link if available)*

---

## 🎯 Project Objective

Build a structured AI agent that:

1. Accepts a user goal
2. Decides whether a tool is required
3. Returns structured JSON output
4. Executes the calculator tool if needed
5. Produces a final validated response

This project demonstrates how real AI agents enforce structure instead of relying on fragile prompt formatting.

---

## 🧠 Core Concepts Covered

### 1️⃣ JSON Schema Enforcement
Instead of parsing text responses, the agent forces the LLM to return:

```json
{
  "thought": "reasoning",
  "tool": "calculator or null",
  "input": "expression or null",
  "final_answer": "answer or null"
}
```

This eliminates ambiguity and improves reliability.

---

### 2️⃣ Tool Decision Logic

The agent explicitly reasons:

- Can I answer directly?
- Do I need a tool?
- Which tool?
- What input?

This simulates structured function-calling without relying on built-in API features.

---

### 3️⃣ Deterministic Tool Execution

The calculator tool:
- Restricts allowed characters
- Prevents arbitrary Python execution
- Ensures safe mathematical evaluation

---

## 🏗 Architecture

```
User Input
    ↓
LLM (Structured JSON Decision)
    ↓
JSON Validation (Pydantic)
    ↓
Tool Execution (if required)
    ↓
LLM Final Response
    ↓
User Output
```

This architecture mirrors real-world agent systems.

---

## 📁 Project Structure

```
calculator-tool-agent/
│
├── app.py              # Streamlit frontend
├── agent.py            # Core agent logic
├── tools.py            # Calculator tool
├── schema.py           # Pydantic JSON schema
├── requirements.txt
├── .env                # Local secrets (not committed)
└── README.md
```

---

## ⚙️ Installation (Local Development)

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/calculator-tool-agent.git
cd calculator-tool-agent
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Add Environment Variables

Create a `.env` file:

```
GROQ_API_KEY=your_groq_api_key_here
```

Do not commit this file.

---

### 5️⃣ Run the Application

```bash
streamlit run app.py
```

The app will open in your browser.

---

## ☁️ Deployment on Streamlit Cloud

1. Push your project to GitHub
2. Go to https://share.streamlit.io
3. Create a new app
4. Select:
   - Repository
   - Branch: `main`
   - Main file: `app.py`

### Add Secret (TOML format)

```toml
GROQ_API_KEY = "your_groq_api_key_here"
```

Deploy.

---

## 🧪 Example Prompts

Try:

```
What is 234 * 918?
```

```
Calculate (45 + 12) * 8
```

```
Explain what 2 + 2 equals
```

The agent will:
- Decide if the calculator tool is needed
- Execute it safely
- Return a structured final response

---

## 📦 Requirements

```
streamlit
groq
python-dotenv
pydantic
```

---

## 🔒 Security Considerations

- Calculator input is sanitized
- Only mathematical characters are allowed
- API keys are stored via `.env` (local) or Streamlit Secrets (production)
- No sensitive data is committed to version control

---

## 🚀 Future Improvements

- Add automatic JSON retry on parsing failure
- Add multi-step ReAct reasoning loop
- Add reflection mechanism
- Add logging & observability
- Add multiple tool support
- Integrate native function-calling APIs

---

## 📚 Learning Outcomes

After completing this project, you understand:

- Why structured outputs matter in agents
- How to enforce JSON schemas
- How tool routing works internally
- How to reduce hallucinations with deterministic execution
- How professional agent systems are structured

---

## 📜 License

MIT License

---

## 👨‍💻 Author

Built as part of an advanced Agentic AI learning series.

---

## ⭐ Final Note

Most LLM apps stop at:

```
Prompt → Response
```

This project demonstrates:

```
Goal → Structured Reasoning → Tool Decision → Execution → Final Answer
```

That’s the foundation of reliable agent systems.
