# Agent Framework

A flexible, extensible agent framework for building AI agents with tool execution capabilities.

## Features

- 🤖 **Base Agent Class**: Extensible agent framework with memory and tool execution
- 🛠️ **Tool System**: Easy-to-use tool registration and execution
- 💾 **Memory Management**: Conversation history with configurable memory limits
- 📦 **Built-in Tools**: Calculator, file operations, and data processing tools
- 🔧 **Extensible**: Easy to add custom tools and agent behaviors

## Quick Start

**👉 For a complete usage guide, see [QUICKSTART.md](QUICKSTART.md)**

### Basic Usage

```python
from agent import SimpleAgent, get_builtin_tools

# Create an agent
agent = SimpleAgent(name="Assistant")

# Register built-in tools
agent.register_tools(get_builtin_tools())

# Chat with the agent
response = agent.chat("What is 15 plus 27?")
print(response)  # "The sum of 15.0 and 27.0 is 42.0."
```

### Running the Demos

```bash
# Basic demo
uv run python main.py

# Interactive chat session
PYTHONPATH=. uv run python usage_example.py interactive

# Advanced demo with custom tools
PYTHONPATH=. uv run python examples/advanced_agent.py
```

## Architecture

### Core Components

1. **Agent Base Class** (`agent/base.py`)
   - Abstract base class for all agents
   - Manages memory and conversation history
   - Handles tool registration and execution
   - Provides message management

2. **Tool System** (`agent/tools.py`)
   - Tool class for defining executable functions
   - Built-in tools (calculator, file ops, JSON processing)
   - Easy tool registration and discovery

3. **Simple Agent** (`agent/simple_agent.py`)
   - Rule-based agent implementation
   - Demonstrates basic tool usage
   - Can be extended for more sophisticated behavior

## Creating Custom Agents

### Extend the Agent Class

```python
from agent import Agent, Tool

class MyAgent(Agent):
    def process(self, user_input: str) -> str:
        # Your custom logic here
        # Use self.execute_tool() to call tools
        # Use self.memory to access conversation history
        return "Response"
```

### Add Custom Tools

```python
from agent import Tool

def my_custom_function(param1: str, param2: int) -> str:
    """Do something useful."""
    return f"Result: {param1} {param2}"

# Create a tool
custom_tool = Tool(
    name="my_tool",
    description="Does something useful",
    func=my_custom_function,
    parameters={"param1": "str", "param2": "int"}
)

# Register it
agent.register_tool(custom_tool)
```

## Built-in Tools

### Calculator
- `add(a, b)` - Add two numbers
- `subtract(a, b)` - Subtract numbers
- `multiply(a, b)` - Multiply numbers
- `divide(a, b)` - Divide numbers
- `power(base, exponent)` - Exponentiation
- `sqrt(number)` - Square root

### File Operations
- `read_file(filepath)` - Read file contents
- `write_file(filepath, content)` - Write to file
- `list_files(directory)` - List directory contents

### Data Processing
- `json_parse(json_string)` - Parse JSON string
- `json_stringify(data)` - Convert dict to JSON

## Examples

See `examples/advanced_agent.py` for a complete example with:
- Custom tools (weather, task management)
- Extended agent class
- Multiple tool types

## Next Steps

To build a production-ready agent:

1. **Integrate with LLMs**: Replace rule-based logic with LLM calls (OpenAI, Anthropic, etc.)
2. **Add More Tools**: Create tools for APIs, databases, web scraping, etc.
3. **Multi-Agent Systems**: Build agents that can communicate with each other
4. **Persistent Memory**: Add database storage for conversation history
5. **Error Handling**: Enhance error recovery and retry logic

## Project Structure

```
.
├── agent/
│   ├── __init__.py          # Package exports
│   ├── base.py              # Base Agent class
│   ├── tools.py             # Built-in tools
│   └── simple_agent.py      # Simple agent implementation
├── examples/
│   └── advanced_agent.py    # Advanced example
├── main.py                  # Basic demo
└── pyproject.toml          # Dependencies
```

## License

MIT

