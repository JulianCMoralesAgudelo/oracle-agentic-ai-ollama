"""
=============================================================================
OCI Enterprise AI Agents — Your First Agent (OCI Responses API)
=============================================================================
Companion code for the "OCI Enterprise AI Agents — Beginner Course"

Same 4 math tools and test cases as the LangChain demo — but here the
OCI Responses API IS the agentic loop. We build the loop by hand once,
so you can SEE what frameworks like LangChain do for you behind the scenes.

Prerequisites:
  pip install openai python-dotenv

Authentication (one-time setup):
  1. OCI Console → Generative AI → API Keys → create a key
  2. Add the IAM policy that lets the key use the GenAI service
  3. Put the key in a .env file next to this script:
       OCI_GENAI_API_KEY=your-key-here
  4. Set OCI_REGION and OCI_PROJECT_ID below to match your tenancy

Reference:
  https://docs.oracle.com/en-us/iaas/Content/generative-ai/agents.htm
=============================================================================
"""

from langchain_ollama import ChatOllama
import json
import math

# Configuración del modelo local mediante Ollama
MODEL = "qwen2.5:7b"
model = ChatOllama(model=MODEL, temperature=0)

print("Modelo local:", MODEL)
print("Proveedor: Ollama")
print("Endpoint: http://127.0.0.1:11434")


# =============================================================================
# STEP 1: Define the Math Tools
# =============================================================================
#      "An agent is only as useful as its tools. These are 4 plain Python
#       functions — the actual work happens here."

def add(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b

def multiply(a: float, b: float) -> float:
    """Multiply two numbers together."""
    return a * b

def divide(a: float, b: float) -> str:
    """Divide the first number by the second."""
    if b == 0:
        return "Error: Cannot divide by zero"   # graceful, not a crash
    return str(a / b)

def square_root(number: float) -> str:
    """Calculate the square root of a number."""
    if number < 0:
        return "Error: Cannot take square root of a negative number"
    return str(math.sqrt(number))


#      "The model never SEES this Python at runtime — it only knows the tools
#       we declare to it. So we describe each one as JSON: its name, what it
#       does, and its inputs. That JSON is the contract the model uses to
#       request a call, and the API uses to check the arguments. In LangChain
#       the @tool decorator generated this JSON for you — here we write it out."

from langchain_core.tools import StructuredTool

# Convertir las funciones Python en herramientas compatibles con LangChain.
MATH_TOOLS = [
    StructuredTool.from_function(add),
    StructuredTool.from_function(multiply),
    StructuredTool.from_function(divide),
    StructuredTool.from_function(square_root),
]

TOOL_DISPATCH = {tool.name: tool for tool in MATH_TOOLS}

# =============================================================================
# STEP 2: The Agent Loop  ← the heart of the demo
# =============================================================================
#      "This is what an 'agent' really is. The model doesn't do math — it
#       decides WHICH tool to call. We run the tool, hand the answer back, and
#       let it decide again. We repeat until it stops asking for tools.
#       LangChain hides this loop. Today we build it ourselves."
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

# El modelo recibe las herramientas, pero su ejecución sigue siendo manual.
model_with_tools = model.bind_tools(MATH_TOOLS)

def run_agent(client, question: str, max_iterations: int = 10):
    print(f"🧑 User: {question}")
    print("-" * 50)
    messages = [
        SystemMessage(content="For every arithmetic question, always use the appropriate mathematical tool. Never calculate arithmetic mentally or answer an arithmetic question without calling a tool. For division, always call divide, including when the denominator is zero. Call only one mathematical tool at a time. Wait for its result before requesting the next operation."),
        HumanMessage(content=question)
    ]
    iteration = 0
    execution_cache = {}

    while iteration < max_iterations:
        iteration += 1
        response = client.invoke(messages)
        messages.append(response)
        tool_calls = response.tool_calls

        if not tool_calls:
            print(f"🤖 Agent: {response.content}")
            break

        for index, tc in enumerate(tool_calls):
            if index > 0:
                result = "Tool call rejected: execute one tool at a time and request the next operation after receiving the previous result."
            else:
                tool = TOOL_DISPATCH.get(tc["name"])
                if tool is None:
                    result = f"Error: Unknown tool {tc["name"]}"
                else:
                    cache_key = (tc["name"], json.dumps(tc["args"], sort_keys=True))
                    if cache_key in execution_cache:
                        result = execution_cache[cache_key]
                        print(f"  ♻️ Cached result reused for {tc.get('name')}")
                    else:
                        try:
                            validated_args = tool.args_schema.model_validate(tc["args"])
                            result = tool.invoke(validated_args.model_dump())
                        except Exception as exc:
                            result = f"Tool execution error ({type(exc).__name__}): {exc}"
                        execution_cache[cache_key] = result

            print(f"  🔧 Step {iteration}: {tc["name"]}({tc["args"]}) → {result}")
            messages.append(ToolMessage(content=str(result), tool_call_id=tc["id"]))
    else:
        print(f"⚠️ Agent stopped: maximum of {max_iterations} iterations reached.")

    print("=" * 50)
    print()


# =============================================================================
# EXAMPLE 1: Simple Chat (no tools)
# =============================================================================
#      "Before tools, the simplest possible call: text in, text out. Proves
#       our connection to OCI works."
def simple_chat_example(client):
    print("=" * 60)
    print("EXAMPLE 1: Simple Chat (Ollama)")
    print("=" * 60)
    response = client.invoke("Explain what an AI agent is in 3 sentences, using a real-world analogy.")
    print(f"\n🤖 {response.content}\n")


def math_agent_example(client):
    print("=" * 60)
    print("EXAMPLE 2: Math Agent (add, multiply, divide, square_root)")
    print("=" * 60)
    print("\n=== Available Tools ===")
    for tool in MATH_TOOLS:
        print(f"  • {tool.name}: {tool.description}")
    print()

    run_agent(client, "What is 42 + 58?")
    run_agent(client, "What is 15 multiplied by 8, then divided by 3?")
    run_agent(client, "I have a rectangle with width 12 and height 7. What is its area, and what is the square root of that area?")
    run_agent(client, "What is 100 divided by 0?")


# =============================================================================
# Main
# =============================================================================
if __name__ == "__main__":
    print()
    print("─" * 60)
    print("  Local Agent — LangChain + Ollama")
    print("─" * 60)
    print(f"  Endpoint : http://127.0.0.1:11434")
    print(f"  Model    : {MODEL}\n")

    simple_chat_example(model)
    math_agent_example(model_with_tools)

    print("─" * 60)
    print("  Done! Manual agentic loop executed locally.")
    print("─" * 60)
    print()
