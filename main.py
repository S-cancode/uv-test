"""Demo of the agent framework."""

from agent import SimpleAgent, get_builtin_tools


def main():
    print("🤖 Building an AI Agent...\n")
    
    # Create an agent
    agent = SimpleAgent(
        name="Assistant",
        system_prompt=(
            "You are a helpful AI assistant that can use tools to accomplish tasks. "
            "You can perform calculations, read/write files, and process data."
        )
    )
    
    # Register built-in tools
    tools = get_builtin_tools()
    agent.register_tools(tools)
    
    print(f"✅ Agent '{agent.name}' created with {len(agent.tools)} tools\n")
    print("Available tools:", ", ".join(agent.tools.keys()))
    print("\n" + "="*60 + "\n")
    
    # Demo interactions
    demos = [
        "What is 15 plus 27?",
        "Multiply 8 by 9",
        "List files in the current directory",
    ]
    
    print("Demo interactions:\n")
    for i, query in enumerate(demos, 1):
        print(f"User: {query}")
        response = agent.chat(query)
        print(f"Agent: {response}\n")
    
    # Show conversation history
    print("="*60)
    print("\nConversation History:")
    print("-"*60)
    for msg in agent.get_conversation_history():
        if msg['role'] != 'system':
            role = msg['role'].upper()
            content = msg['content'][:100] + "..." if len(msg['content']) > 100 else msg['content']
            print(f"[{role}]: {content}")
    
    print("\n" + "="*60)
    print("\n✅ Agent demo complete!")
    print("\nYou can now:")
    print("  1. Create custom agents by extending the Agent class")
    print("  2. Add custom tools using the Tool class")
    print("  3. Integrate with LLMs for more sophisticated reasoning")
    print("  4. Build multi-agent systems")


if __name__ == "__main__":
    main()
