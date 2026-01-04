# llm_client.py
# ------------------------------------
# Simulated LLM → MCP client controller
# ------------------------------------

from mcp_client import call_tool


def call_llm(user_text: str):
    """
    Simulated LLM.
    In real life, this will be OpenAI / Gemini.
    """
    text = user_text.lower()

    if "rent" in text:
        return {
            "tool": "add_transaction",
            "params": {
                "narration": "Office rent paid again",
                "amount": 15000,
                "payment_mode": "Cash"
            }
        }

    # If LLM doesn't understand
    return {
        "question": "Sorry, I did not understand the request."
    }


def handle_user_input(user_text: str):
    """
    Orchestrates:
    User → LLM → MCP → Result
    """
    llm_response = call_llm(user_text)

    # Case 1: LLM asks a question
    if "question" in llm_response:
        print("LLM:", llm_response["question"])
        return

    # Case 2: LLM returns tool call
    tool = llm_response["tool"]
    params = llm_response["params"]

    try:
        result = call_tool(tool, params)
        print("Result:", result)
    except Exception as e:
        print("Error:", e)


# ------------------------------------
# ENTRY POINT
# ------------------------------------
if __name__ == "__main__":
    user_input = input("Enter transaction: ")
    handle_user_input(user_input)
