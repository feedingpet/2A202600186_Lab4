from typing import Annotated, Any
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage
from tools import search_flights, search_hotels, calculate_budget
from dotenv import load_dotenv

load_dotenv()

# 1. Đọc System Prompt
with open("system_propmt.txt", "r", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read()

# 2. Khai báo State
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]

# 3. Khởi tạo LLM và Tools
tools_list = [search_flights, search_hotels, calculate_budget]
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
llm_with_tools = llm.bind_tools(tools_list)

# 4. Agent Node
def agent_node(state: AgentState) -> dict[str, list]:
    """Node xử lý chính của Agent, nhận state và trả về dict chứa message mới."""
    messages = state["messages"]
    
    # Tiêm System Prompt vào đầu chuỗi hội thoại nếu chưa có
    if not isinstance(messages[0], SystemMessage):
        messages = [SystemMessage(content=SYSTEM_PROMPT)] + messages

    response = llm_with_tools.invoke(messages)

    # === LOGGING CHUYÊN NGHIỆP ===
    if response.tool_calls:
        for tc in response.tool_calls:
            print(f"[LOG] Đang gọi công cụ: {tc['name']} | Tham số: {tc['args']}")
    else:
        print(f"[LOG] Agent trả lời trực tiếp không dùng công cụ.")

    return {"messages": [response]}

# 5. Xây dựng Graph
builder = StateGraph(AgentState)
builder.add_node("agent", agent_node)

tool_node = ToolNode(tools_list)
builder.add_node("tools", tool_node)

# Khai báo edges
builder.add_edge(START, "agent")
builder.add_conditional_edges("agent", tools_condition)
builder.add_edge("tools", "agent")

graph = builder.compile()

# 6. Chat loop
if __name__ == "__main__":
    print("=" * 60)
    print("TravelBuddy - Trợ lý Du lịch Thông minh")
    print("   Gõ 'quit' để thoát")
    print("=" * 60)

    while True:
        user_input = input("\nBạn: ").strip()
        if user_input.lower() in ("quit", "exit", "q"):
            break

        print("\nTravelBuddy đang suy nghĩ...")
        result = graph.invoke({"messages": [("human", user_input)]})
        final = result["messages"][-1]
        
        # Xử lý văn bản sạch sẽ bất kể định dạng trả về của Gemini
        if isinstance(final.content, str):
            # Xử lý khi API trả về chuỗi văn bản thông thường
            output_text = final.content
        elif isinstance(final.content, list):
            # Xử lý khi API trả về danh sách (khi dùng tools nhiều bước hoặc kích hoạt guardrails)
            output_text = "".join(
                block["text"] 
                for block in final.content 
                if isinstance(block, dict) and "text" in block
            )
        else:
            # Fallback an toàn
            output_text = str(final.content)
            
        print(f"\nTravelBuddy: {output_text}")