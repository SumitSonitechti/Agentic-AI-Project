import os
import json

from google import genai
from google.genai import types

from dotenv import load_dotenv
from tools import execute_tool

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = "gemini-2.5-flash"

tools = [
    types.Tool(
        function_declarations=[

            types.FunctionDeclaration(
                name="get_date",
                description="Get today's date",
                parameters=types.Schema(
                    type=types.Type.OBJECT,
                    properties={}
                )
            ),

            types.FunctionDeclaration(
                name="calculator",
                description="Perform mathematical calculations",
                parameters=types.Schema(
                    type=types.Type.OBJECT,
                    properties={
                        "expression": types.Schema(
                            type=types.Type.STRING,
                            description="Mathematical expression"
                        )
                    },
                    required=["expression"]
                )
            ),

            types.FunctionDeclaration(
                name="search_notes",
                description="Search educational notes",
                parameters=types.Schema(
                    type=types.Type.OBJECT,
                    properties={
                        "topic": types.Schema(
                            type=types.Type.STRING,
                            description="Topic to search"
                        )
                    },
                    required=["topic"]
                )
            )

        ]
    )
]

def run_agent(user_input):

    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part(text=user_input)
            ]
        )
    ]

    for step in range(5):

        response = client.models.generate_content(
            model=MODEL,
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction="""
                You are AgentX, an autonomous AI assistant.

                Your responsibilities:
                1. Understand the user's task.
                2. Decide which tool is needed.
                3. Call the appropriate tool.
                4. Observe the result.
                5. Generate a helpful final response.

                Use available tools whenever appropriate.
                """,
                tools=tools,
                temperature=0.2
            )
        )

        contents.append(response.candidates[0].content)

        function_calls = response.function_calls

        if not function_calls:
            return response.text

        tool_responses = []

        for call in function_calls:

            function_name = call.name
            arguments = call.args or {}

            print("Executing:", function_name)

            if function_name == "calculator":
                argument = arguments.get("expression", "")

            elif function_name == "search_notes":
                argument = arguments.get("topic", "")

            else:
                argument = ""

            result = execute_tool(
                function_name,
                argument
            )

            tool_responses.append(
                types.Part.from_function_response(
                    name=function_name,
                    response={
                        "result": str(result)
                    }
                )
            )

        contents.append(
            types.Content(
                role="user",
                parts=tool_responses
            )
        )

    return "Maximum agent execution steps reached."