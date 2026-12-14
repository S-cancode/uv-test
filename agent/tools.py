"""Built-in tools for the agent."""

import os
import json
import math
from typing import Any, Dict, List
from agent.base import Tool


# Calculator Tools
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Subtract b from a."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Divide a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(base: float, exponent: float) -> float:
    """Raise base to the power of exponent."""
    return base ** exponent


def sqrt(number: float) -> float:
    """Calculate square root of a number."""
    if number < 0:
        raise ValueError("Cannot calculate square root of negative number")
    return math.sqrt(number)


# File Operations
def read_file(filepath: str) -> str:
    """Read contents of a file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {filepath}")
    except Exception as e:
        raise Exception(f"Error reading file: {str(e)}")


def write_file(filepath: str, content: str) -> str:
    """Write content to a file."""
    try:
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(filepath) if os.path.dirname(filepath) else '.', exist_ok=True)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"Successfully wrote to {filepath}"
    except Exception as e:
        raise Exception(f"Error writing file: {str(e)}")


def list_files(directory: str = ".") -> List[str]:
    """List files in a directory."""
    try:
        return os.listdir(directory)
    except Exception as e:
        raise Exception(f"Error listing directory: {str(e)}")


# Data Processing
def json_parse(json_string: str) -> Dict[str, Any]:
    """Parse a JSON string into a dictionary."""
    try:
        return json.loads(json_string)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON: {str(e)}")


def json_stringify(data: Dict[str, Any]) -> str:
    """Convert a dictionary to a JSON string."""
    try:
        return json.dumps(data, indent=2)
    except Exception as e:
        raise ValueError(f"Error converting to JSON: {str(e)}")


# Built-in tool registry
def get_builtin_tools() -> List[Tool]:
    """Get all built-in tools."""
    return [
        # Calculator tools
        Tool(
            name="add",
            description="Add two numbers together",
            func=add,
            parameters={"a": "float", "b": "float"}
        ),
        Tool(
            name="subtract",
            description="Subtract second number from first number",
            func=subtract,
            parameters={"a": "float", "b": "float"}
        ),
        Tool(
            name="multiply",
            description="Multiply two numbers",
            func=multiply,
            parameters={"a": "float", "b": "float"}
        ),
        Tool(
            name="divide",
            description="Divide first number by second number",
            func=divide,
            parameters={"a": "float", "b": "float"}
        ),
        Tool(
            name="power",
            description="Raise base to the power of exponent",
            func=power,
            parameters={"base": "float", "exponent": "float"}
        ),
        Tool(
            name="sqrt",
            description="Calculate square root of a number",
            func=sqrt,
            parameters={"number": "float"}
        ),
        # File operations
        Tool(
            name="read_file",
            description="Read the contents of a file",
            func=read_file,
            parameters={"filepath": "str"}
        ),
        Tool(
            name="write_file",
            description="Write content to a file",
            func=write_file,
            parameters={"filepath": "str", "content": "str"}
        ),
        Tool(
            name="list_files",
            description="List files in a directory",
            func=list_files,
            parameters={"directory": "str (optional, defaults to current directory)"}
        ),
        # Data processing
        Tool(
            name="json_parse",
            description="Parse a JSON string into a dictionary",
            func=json_parse,
            parameters={"json_string": "str"}
        ),
        Tool(
            name="json_stringify",
            description="Convert a dictionary to a JSON string",
            func=json_stringify,
            parameters={"data": "dict"}
        ),
    ]

