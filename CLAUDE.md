# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python agent framework for building AI agents with tool execution capabilities. It uses `uv` as the package manager and requires Python 3.14+.

## Commands

```bash
# Install dependencies
uv sync

# Run basic demo
uv run python main.py

# Interactive chat session
PYTHONPATH=. uv run python usage_example.py interactive

# Run advanced example with custom tools
PYTHONPATH=. uv run python examples/advanced_agent.py

# Run usage example modes
PYTHONPATH=. uv run python usage_example.py          # simple mode
PYTHONPATH=. uv run python usage_example.py custom   # custom tool demo
```

## Architecture

### Core Components

- **`agent/base.py`**: Contains `Agent` (abstract base class), `Tool`, and `Message` dataclasses
  - `Agent`: Abstract class with memory management, tool registration, and `chat()` interface
  - `Tool`: Wraps callable functions with name, description, and parameter metadata
  - `Message`: Conversation history entries with role, content, timestamp, and optional tool results

- **`agent/simple_agent.py`**: `SimpleAgent` - rule-based implementation using regex pattern matching for tool invocation (not LLM-based)

- **`agent/tools.py`**: Built-in tools and `get_builtin_tools()` factory
  - Calculator: add, subtract, multiply, divide, power, sqrt
  - File ops: read_file, write_file, list_files
  - Data: json_parse, json_stringify

### Key Patterns

**Creating an agent:**
```python
from agent import SimpleAgent, get_builtin_tools
agent = SimpleAgent(name="Assistant")
agent.register_tools(get_builtin_tools())
response = agent.chat("message")
```

**Extending Agent (must implement `process` method):**
```python
class MyAgent(Agent):
    def process(self, user_input: str) -> str:
        # Use self.execute_tool(name, **kwargs) for tool calls
        # Use self.memory for conversation history
        return "response"
```

**Creating custom tools:**
```python
Tool(name="my_tool", description="...", func=my_func, parameters={"param": "type"})
```

### Data Flow

1. `agent.chat(input)` adds user message to memory
2. Calls `agent.process(input)` (subclass implementation)
3. `process()` may call `execute_tool()` which logs tool results to memory
4. Response added to memory and returned
