import json

from langgraph.graph import END, StateGraph
from langchain_core.messages import ToolMessage, BaseMessage, SystemMessage, HumanMessage, AIMessage
from langchain_core.runnables import RunnableConfig
from langgraph.graph.message import add_messages

from typing import Annotated, TypedDict, Sequence
from prompt_template import CUSTOM_AGENT_SYSTEM_TEMPLATE

from src.memory.chat_history import ChatMessageHistory
from src.utils.tools import ALL_TOOLS
from src.llm.llm_client import LLMService

tools = {tool.name: tool for tool in ALL_TOOLS}
model = LLMService(provider="gemini",
                   model_name="gemini-2.0-flash").get_model()


class AgentState(TypedDict):
    message: Annotated[Sequence[BaseMessage], add_messages]
    session_id: str


def tools_node(state: AgentState) -> AgentState:
    output = []
    tools_calls = state["message"][-1].tool_calls
    for tool_call in tools_calls:
        try:
            result = tools[tool_call["name"]].invoke(tool_call["args"])
            output.append(
                ToolMessage(
                    name=tool_call["name"],
                    content=json.dumps(result),
                    tool_call_id=tool_call["id"]
                )
            )
        except Exception as e:
            error_msg = f"Error executing tool {tool_call["name"]}: {e}"
            output.append(ToolMessage(content=error_msg,
                          name=tool_call["name"], tool_call_id=tool_call["id"]))

    return {"message": output, "session_id": state["session_id"]}


def call_model(state: AgentState, config: RunnableConfig):
    system_prompt = SystemMessage(
        content=CUSTOM_AGENT_SYSTEM_TEMPLATE
    )

    messages = state["message"]
    response = model.invoke([system_prompt] + messages, config=config)
    output = [response]

    return {"message": output, "session_id": state["session_id"]}


def should_continue(state: AgentState):
    if not state["message"][-1].tool_calls:
        return END
    else:
        return "continue"


workflow = StateGraph(AgentState)
workflow.add_node("call_model", call_model)
workflow.add_node("tools_node", tools_node)
workflow.set_entry_point("call_model")
workflow.set_conditional_entry_point("call_model", should_continue, {
                                     "continue": "tools_node", END: END})
workflow.add_edge("tools_node", "call_model")
app = workflow.compile()


def run_agent_chat_with_memory(user_input: str, session_id: str) -> str:

    history_manager = ChatMessageHistory(session_id=session_id)
    history_manager.add_user_message(HumanMessage(content=user_input))

    final_ai_response = None

    config = RunnableConfig(tags=[f"session:{session_id}", "agent_run"])

    for s in app.stream({"messages": [HumanMessage(content=user_input)], "session_id": session_id}, config=config):
        if '__end__' in s:
            final_messages_at_end = s['__end__']['messages']
            if final_messages_at_end:
                last_message = final_messages_at_end[-1]
                if isinstance(last_message, AIMessage):
                    final_ai_response = last_message.content
                    history_manager.add_ai_message(
                        AIMessage(content=final_ai_response))
            break

    return final_ai_response if final_ai_response else "Xin lỗi, tôi không thể tạo ra phản hồi lúc này."
