"""Base agent framework with tool execution and memory management."""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional, Callable
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Message:
    """Represents a message in the agent's conversation history."""
    role: str  # 'user', 'assistant', 'system', 'tool'
    content: str
    timestamp: datetime = field(default_factory=datetime.now)
    tool_name: Optional[str] = None
    tool_result: Optional[Any] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert message to dictionary."""
        return {
            'role': self.role,
            'content': self.content,
            'timestamp': self.timestamp.isoformat(),
            'tool_name': self.tool_name,
            'tool_result': self.tool_result,
        }


@dataclass
class Tool:
    """Represents a tool that the agent can use."""
    name: str
    description: str
    func: Callable
    parameters: Dict[str, Any] = field(default_factory=dict)

    def execute(self, **kwargs) -> Any:
        """Execute the tool with given arguments."""
        return self.func(**kwargs)

    def to_dict(self) -> Dict[str, Any]:
        """Convert tool to dictionary for agent understanding."""
        return {
            'name': self.name,
            'description': self.description,
            'parameters': self.parameters,
        }


class Agent(ABC):
    """Base agent class with tool execution and memory."""

    def __init__(
        self,
        name: str = "Agent",
        system_prompt: Optional[str] = None,
        max_memory: int = 100,
    ):
        self.name = name
        self.system_prompt = system_prompt or self._default_system_prompt()
        self.max_memory = max_memory
        self.memory: List[Message] = []
        self.tools: Dict[str, Tool] = {}
        
        # Initialize with system message
        if self.system_prompt:
            self.memory.append(
                Message(role='system', content=self.system_prompt)
            )

    def _default_system_prompt(self) -> str:
        """Default system prompt for the agent."""
        return (
            f"You are {self.name}, a helpful AI agent. "
            "You can use tools to accomplish tasks. "
            "Think step by step and use tools when needed."
        )

    def register_tool(self, tool: Tool):
        """Register a tool for the agent to use."""
        self.tools[tool.name] = tool
        return self

    def register_tools(self, tools: List[Tool]):
        """Register multiple tools."""
        for tool in tools:
            self.register_tool(tool)
        return self

    def get_available_tools(self) -> List[Dict[str, Any]]:
        """Get list of available tools as dictionaries."""
        return [tool.to_dict() for tool in self.tools.values()]

    def add_message(self, role: str, content: str, **kwargs):
        """Add a message to the agent's memory."""
        message = Message(role=role, content=content, **kwargs)
        self.memory.append(message)
        
        # Trim memory if it exceeds max_memory (keep system message)
        if len(self.memory) > self.max_memory + 1:  # +1 for system message
            # Keep system message and recent messages
            system_msg = self.memory[0] if self.memory[0].role == 'system' else None
            self.memory = (
                ([system_msg] if system_msg else []) + 
                self.memory[-(self.max_memory):]
            )

    def execute_tool(self, tool_name: str, **kwargs) -> Any:
        """Execute a tool by name."""
        if tool_name not in self.tools:
            raise ValueError(f"Tool '{tool_name}' not found. Available tools: {list(self.tools.keys())}")
        
        tool = self.tools[tool_name]
        try:
            result = tool.execute(**kwargs)
            self.add_message(
                role='tool',
                content=f"Executed {tool_name}",
                tool_name=tool_name,
                tool_result=result
            )
            return result
        except Exception as e:
            error_msg = f"Error executing {tool_name}: {str(e)}"
            self.add_message(
                role='tool',
                content=error_msg,
                tool_name=tool_name,
                tool_result={'error': str(e)}
            )
            raise

    def get_conversation_history(self, limit: Optional[int] = None) -> List[Dict[str, Any]]:
        """Get conversation history as dictionaries."""
        messages = self.memory
        if limit:
            messages = messages[-limit:]
        return [msg.to_dict() for msg in messages]

    @abstractmethod
    def process(self, user_input: str) -> str:
        """
        Process user input and return a response.
        This should be implemented by subclasses to define agent behavior.
        """
        pass

    def chat(self, user_input: str) -> str:
        """Main chat interface - adds user message and processes."""
        self.add_message(role='user', content=user_input)
        response = self.process(user_input)
        self.add_message(role='assistant', content=response)
        return response

