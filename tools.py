import datetime
import math

def get_date():
    return datetime.datetime.now().strftime("%d-%m-%Y")

def calculator(expression):
    try:
        allowed = {
            "sqrt": math.sqrt,
            "pow": pow,
            "pi": math.pi
        }

        return str(eval(
            expression,
            {"__builtins__": {}},
            allowed
        ))

    except Exception:
        return "Invalid mathematical expression"

def search_notes(topic):

    notes = {
        "agentic ai": "Agentic AI refers to AI systems that can plan, make decisions and execute tasks using tools.",

        "machine learning": "Machine Learning allows computers to learn patterns from data.",

        "python": "Python is a high-level programming language."
    }

    return notes.get(
        topic.lower(),
        "No matching notes found."
    )

def execute_tool(tool_name, argument=""):

    if tool_name == "get_date":
        return get_date()

    elif tool_name == "calculator":
        return calculator(argument)

    elif tool_name == "search_notes":
        return search_notes(argument)

    return "Tool not found"