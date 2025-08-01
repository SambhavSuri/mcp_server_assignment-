from langchain_mcp_adapters.client import MultiServerMCPClient 
from langgraph.prebuilt import create_react_agent 
from langchain_groq import ChatGroq 
from dotenv import load_dotenv 
load_dotenv() 
import asyncio 
async def main():
    client = MultiServerMCPClient(
        {
            "math":{
                "command":"python3",
                "args":["mathserver.py"],
                "transport":"stdio"
            },
            "weather":{
                "command":"python3",
                "args":["weather.py"],
                "transport":"stdio"
            }
        }
    )
    import os 
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")  
    tools = await client.get_tools()
    model = ChatGroq(model="qwen/qwen3-32b")
    
    agent = create_react_agent(model,tools) 
    math_response = await agent.ainvoke({"messages":[{"role":"user","content":"What is underoot of 4 multiply 16?"}]}) 
    
    # Get the final AI message
    final_message = math_response['messages'][-1]
    print("Response:", final_message.content) 
asyncio.run(main())