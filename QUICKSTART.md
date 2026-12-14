# Quick Start Guide: Using Your Agent

## 🚀 Three Ways to Use the Agent

### 1. Basic Usage (Simple Script)

```python
from agent import SimpleAgent, get_builtin_tools

# Create agent
agent = SimpleAgent(name="My Assistant")

# Add tools
agent.register_tools(get_builtin_tools())

# Use it!
response = agent.chat("What is 15 plus 27?")
print(response)  # "The sum of 15.0 and 27.0 is 42.0."
```

**Run it:**
```bash
uv run python main.py
```

### 2. Interactive Chat

Have a conversation with your agent:

```bash
PYTHONPATH=. uv run python usage_example.py interactive
```

Or just:
```bash
PYTHONPATH=. uv run python usage_example.py
# Then choose option 2
```

### 3. Programmatic Usage

```python
from agent import SimpleAgent, get_builtin_tools

agent = SimpleAgent()
agent.register_tools(get_builtin_tools())

# Multiple interactions
agent.chat("Add 5 and 3")
agent.chat("Now multiply that by 2")
agent.chat("What files are in this directory?")

# Access conversation history
history = agent.get_conversation_history()
for msg in history:
    print(f"{msg['role']}: {msg['content']}")
```

## 🛠️ Adding Custom Tools

```python
from agent import Tool, SimpleAgent

# Define your function
def reverse_string(text: str) -> str:
    """Reverse a string."""
    return text[::-1]

# Create a tool
my_tool = Tool(
    name="reverse",
    description="Reverse a string",
    func=reverse_string,
    parameters={"text": "str"}
)

# Register it
agent = SimpleAgent()
agent.register_tool(my_tool)

# Use it
result = agent.execute_tool("reverse", text="Hello")
print(result)  # "olleH"
```

## 📝 Common Use Cases

### Calculator Operations
```python
agent.chat("What is 25 times 4?")
agent.chat("Calculate 100 divided by 5")
agent.chat("What's the square root of 64?")
```

### File Operations
```python
agent.chat("List files in the current directory")
agent.chat('Read file "README.md"')
agent.execute_tool("write_file", filepath="output.txt", content="Hello World")
```

### Direct Tool Execution
```python
# Execute tools directly without chat
result = agent.execute_tool("add", a=10, b=20)
print(result)  # 30

result = agent.execute_tool("multiply", a=5, b=6)
print(result)  # 30
```

## 🎯 Building Your Own Agent

Create a custom agent with specialized behavior:

```python
from agent import Agent, Tool

class MyCustomAgent(Agent):
    def process(self, user_input: str) -> str:
        # Your custom logic here
        if "hello" in user_input.lower():
            return "Hi there! How can I help?"
        
        # Use tools
        if "calculate" in user_input.lower():
            # Extract numbers and calculate
            # ... your logic ...
            result = self.execute_tool("add", a=5, b=3)
            return f"The result is {result}"
        
        return "I'm not sure how to help with that."

# Use it
agent = MyCustomAgent(name="Custom Bot")
agent.register_tools(get_builtin_tools())
response = agent.chat("Hello!")
```

## 📚 Available Tools

### Calculator
- `add(a, b)` - Add two numbers
- `subtract(a, b)` - Subtract
- `multiply(a, b)` - Multiply
- `divide(a, b)` - Divide
- `power(base, exponent)` - Exponentiation
- `sqrt(number)` - Square root

### Files
- `read_file(filepath)` - Read file
- `write_file(filepath, content)` - Write file
- `list_files(directory)` - List directory

### Data
- `json_parse(json_string)` - Parse JSON
- `json_stringify(data)` - Convert to JSON

## 🔍 Exploring the Agent

```python
# See what tools are available
print(agent.get_available_tools())

# Check conversation history
history = agent.get_conversation_history()
print(f"Total messages: {len(history)}")

# Access memory directly
for msg in agent.memory:
    print(f"{msg.role}: {msg.content}")
```

## 💡 Tips

1. **Start Simple**: Use `SimpleAgent` for basic tasks
2. **Extend When Needed**: Create custom agents for specialized behavior
3. **Use Tools Directly**: For programmatic use, call `execute_tool()` directly
4. **Check Examples**: See `examples/advanced_agent.py` for inspiration

## 🎬 Try It Now!

```bash
# Quick demo
uv run python main.py

# Interactive session
PYTHONPATH=. uv run python usage_example.py interactive

# See advanced example
PYTHONPATH=. uv run python examples/advanced_agent.py
```

