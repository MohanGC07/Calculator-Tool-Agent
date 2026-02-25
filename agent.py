# agent.py

import os
import json
from dotenv import load_dotenv
from groq import Groq
from schema import AgentResponse
from tools import calculator

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

TOOLS = {
    "calculator": calculator
}

class CalculatorAgent:

    def __init__(self, model="llama-3.3-70b-versatile"):
        self.model = model

    def call_llm(self, prompt):
        response = client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )
        return response.choices[0].message.content

    def run(self, goal: str):

        prompt = f"""
You are a structured AI agent.

Respond ONLY in valid JSON format.

Schema:
{{
  "thought": string,
  "tool": string or null,
  "input": string or null,
  "final_answer": string or null
}}

Rules:
- If calculation required, use calculator tool.
- If tool is used, final_answer must be null.
- If no tool needed, tool and input must be null.

Goal: {goal}
"""

        llm_output = self.call_llm(prompt)

        try:
            data = json.loads(llm_output)
            parsed = AgentResponse(**data)
        except Exception as e:
            return f"Invalid JSON from model: {e}"

        # If tool required
        if parsed.tool:
            tool_result = TOOLS[parsed.tool](parsed.input)

            final_prompt = f"""
Tool result: {tool_result}

Now provide final answer in JSON format:

{{
  "thought": string,
  "tool": null,
  "input": null,
  "final_answer": string
}}
"""

            final_output = self.call_llm(final_prompt)

            return final_output

        return parsed.final_answer