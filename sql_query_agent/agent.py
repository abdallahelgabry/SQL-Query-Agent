from typing import Literal
from langchain_core.messages import AIMessage
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode
from sql_tools import get_sql_tools, get_llm
from prompts import get_sql_generation_prompt, get_response_formatter_prompt

# Init LLM and tools
llm = get_llm()
tools, db = get_sql_tools()

query_tool = next(tool for tool in tools if tool.name == "sql_db_query")
execute_tool_node = ToolNode([query_tool], name="execute_tool")


# Nodes
def init_agent(state: MessagesState):
    message = AIMessage(content="I can help you find product information! What would you like to know?")
    return {"messages": [message]}


def generate_query(state: MessagesState):
    table_info = db.get_table_info()

    system_prompt = f"""
{get_sql_generation_prompt()}

ACTUAL DATABASE SCHEMA:
{table_info}

Use the EXACT column names from the schema above.
"""

    system_message = {"role": "system", "content": system_prompt}
    messages = [system_message] + state["messages"]
    llm_with_tools = llm.bind_tools([query_tool])
    response = llm_with_tools.invoke(messages)

    return {"messages": state["messages"] + [response]}


def check_and_format(state: MessagesState):
    return {"messages": state["messages"]}


def format_response(state: MessagesState):
    """Format the raw database result into a human-readable response"""

    tool_result = state["messages"][-1].content

    user_question = ""
    for msg in reversed(state["messages"]):
        if (hasattr(msg, 'type') and msg.type == "human") or \
           (hasattr(msg, '__class__') and msg.__class__.__name__ == 'HumanMessage'):
            user_question = msg.content
            break

    if not user_question:
        for msg in reversed(state["messages"]):
            if hasattr(msg, 'content') and isinstance(msg.content, str):
                content = msg.content.lower()
                if not any(phrase in content for phrase in ['i can help', 'what would you like', 'system']):
                    user_question = msg.content
                    break

    system_message = {"role": "system", "content": get_response_formatter_prompt()}
    format_message = {"role": "user", "content": f"User asked: {user_question}\n\nDatabase result: {tool_result}"}

    response = llm.invoke([system_message, format_message])

    return {"messages": state["messages"] + [response]}


def should_continue(state: MessagesState) -> Literal["format_response", "generate_query"]:
    """Check if there's an error in the query result and retry if needed"""
    last_message = state["messages"][-1]
    result = str(last_message.content).lower()

    error_patterns = ["error", "ora-", "exception", "invalid identifier", "syntax error", "not found"]
    has_error = any(pattern in result for pattern in error_patterns)

    if has_error:
        error_count = sum(1 for msg in state["messages"]
                         if hasattr(msg, 'content') and
                         any(pattern in str(msg.content).lower() for pattern in error_patterns))
        if error_count <= 3:
            return "generate_query"

    return "format_response"


# Build graph
builder = StateGraph(MessagesState)
builder.add_node(init_agent)
builder.add_node(generate_query)
builder.add_node(execute_tool_node, "execute_tool")
builder.add_node(check_and_format)
builder.add_node(format_response)

builder.add_edge(START, "init_agent")
builder.add_edge("init_agent", "generate_query")
builder.add_edge("generate_query", "execute_tool")
builder.add_edge("execute_tool", "check_and_format")
builder.add_conditional_edges(
    "check_and_format", should_continue,
    {
        "generate_query": "generate_query",
        "format_response": "format_response"
    }
)
builder.add_edge("format_response", END)

agent = builder.compile()


def build_agent():
    return agent