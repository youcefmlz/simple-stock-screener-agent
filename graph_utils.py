# Graph utilities for the stock screener agent
from typing import Annotated 
from langgraph.graph import START, END, StateGraph
from langgraph.graph.message import add_messages 
from langgraph.checkpoint.memory import InMemorySaver 
from langchain_ollama import ChatOllama
from langgraph.prebuilt import ToolNode 
from tool import simple_screener
import json
import re

# Create LLM
llm = ChatOllama(model='qwen2.5:14b', temperature=0)

# Create tool
tools = [simple_screener]
# Bind LLM with tools
llm_with_tools = llm.bind_tools(tools)
# Create Tool Node 
tool_node = ToolNode(tools)

# Create state
class State(dict): 
    messages: Annotated[list, add_messages]

# Helper function to parse tool calls from text
def parse_tool_calls_from_text(content: str):
    """Parse tool calls from text content that contains <tool_call> tags"""
    tool_calls = []
    pattern = r'<tool_call>\s*(\{.*?\})\s*</tool_call>'
    matches = re.findall(pattern, content, re.DOTALL)
    
    for match in matches:
        try:
            tool_data = json.loads(match)
            tool_calls.append({
                "name": tool_data["name"],
                "args": tool_data["arguments"],
                "id": f"call_{len(tool_calls)}"
            })
        except json.JSONDecodeError:
            continue
    
    return tool_calls

# Build LLM node 
def chatbot(state:State): 
    response = llm_with_tools.invoke(state['messages'])
    
    # Check if response contains tool calls in text format
    if '<tool_call>' in response.content:
        tool_calls = parse_tool_calls_from_text(response.content)
        if tool_calls:
            # Create a proper AIMessage with tool calls
            from langchain_core.messages import AIMessage
            response = AIMessage(
                content=response.content,
                tool_calls=tool_calls,
                additional_kwargs=response.additional_kwargs,
                response_metadata=response.response_metadata,
                id=response.id,
                usage_metadata=response.usage_metadata
            )
    
    return {"messages":[response]}

# Create Router Node
def router(state:State): 
    last_message = state['messages'][-1]
    # Check for tool calls
    if hasattr(last_message, 'tool_calls') and last_message.tool_calls: 
        return "tools" 
    else: 
        return END 

def create_graph():
    """Create and return the compiled graph"""
    # Assemble Graph 
    graph_builder = StateGraph(State)
    graph_builder.add_node("chatbot", chatbot)
    graph_builder.add_node("tools", tool_node)
    graph_builder.add_edge(START, "chatbot")
    graph_builder.add_edge("tools", "chatbot")
    graph_builder.add_conditional_edges("chatbot", router)
    
    # Add Memory and Compile Graph 
    memory = InMemorySaver() 
    graph = graph_builder.compile(checkpointer=memory)
    
    return graph

def run_query(query: str, thread_id: str = "default"):
    """Run a query through the graph and return the result"""
    graph = create_graph()
    result = graph.invoke(
        {"messages":[{"role":"user", "content": query}]}, 
        config={"configurable":{"thread_id": thread_id}}
    )
    return result['messages'][-1].content
