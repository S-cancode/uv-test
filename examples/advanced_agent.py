"""Advanced agent example showing custom tools and agent extension."""

from agent import Agent, Tool, get_builtin_tools
from typing import List, Dict, Any
import random


# Custom tool example: Weather simulator
def get_weather(city: str) -> Dict[str, Any]:
    """Get weather information for a city (simulated)."""
    # In a real implementation, this would call a weather API
    conditions = ["sunny", "cloudy", "rainy", "snowy"]
    temp = random.randint(15, 30)
    return {
        "city": city,
        "temperature": temp,
        "condition": random.choice(conditions),
        "humidity": random.randint(40, 90)
    }


# Custom tool example: Task manager
class TaskManager:
    """Simple in-memory task manager."""
    
    def __init__(self):
        self.tasks: List[Dict[str, Any]] = []
        self.next_id = 1
    
    def add_task(self, description: str, priority: str = "medium") -> Dict[str, Any]:
        """Add a new task."""
        task = {
            "id": self.next_id,
            "description": description,
            "priority": priority,
            "completed": False
        }
        self.tasks.append(task)
        self.next_id += 1
        return task
    
    def list_tasks(self) -> List[Dict[str, Any]]:
        """List all tasks."""
        return self.tasks
    
    def complete_task(self, task_id: int) -> Dict[str, Any]:
        """Mark a task as completed."""
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = True
                return task
        raise ValueError(f"Task {task_id} not found")


# Create a shared task manager instance
task_manager = TaskManager()


def add_task(description: str, priority: str = "medium") -> Dict[str, Any]:
    """Add a task to the task manager."""
    return task_manager.add_task(description, priority)


def list_tasks() -> List[Dict[str, Any]]:
    """List all tasks."""
    return task_manager.list_tasks()


def complete_task(task_id: int) -> Dict[str, Any]:
    """Complete a task."""
    return task_manager.complete_task(task_id)


class AdvancedAgent(Agent):
    """
    An advanced agent with custom tools and better reasoning.
    This demonstrates how to extend the base Agent class.
    """
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Register custom tools
        custom_tools = [
            Tool(
                name="get_weather",
                description="Get weather information for a city",
                func=get_weather,
                parameters={"city": "str"}
            ),
            Tool(
                name="add_task",
                description="Add a new task to the task list",
                func=add_task,
                parameters={"description": "str", "priority": "str (optional, default: medium)"}
            ),
            Tool(
                name="list_tasks",
                description="List all tasks",
                func=list_tasks,
                parameters={}
            ),
            Tool(
                name="complete_task",
                description="Mark a task as completed",
                func=complete_task,
                parameters={"task_id": "int"}
            ),
        ]
        self.register_tools(custom_tools)
    
    def process(self, user_input: str) -> str:
        """
        Process user input with enhanced reasoning.
        In production, this would use an LLM for natural language understanding.
        """
        user_lower = user_input.lower()
        
        # Weather queries
        if "weather" in user_lower:
            # Extract city name (simple extraction)
            import re
            city_match = re.search(r'in\s+([A-Za-z\s]+)', user_input)
            if city_match:
                city = city_match.group(1).strip()
                try:
                    weather = self.execute_tool('get_weather', city=city)
                    return (
                        f"Weather in {weather['city']}: {weather['temperature']}°C, "
                        f"{weather['condition']}, humidity {weather['humidity']}%"
                    )
                except Exception as e:
                    return f"Error getting weather: {str(e)}"
        
        # Task management
        if "add task" in user_lower or "create task" in user_lower:
            # Extract task description
            import re
            task_match = re.search(r'(?:add|create)\s+task[:\s]+(.+)', user_lower)
            if task_match:
                description = task_match.group(1).strip()
                priority = "medium"
                if "high" in description.lower():
                    priority = "high"
                elif "low" in description.lower():
                    priority = "low"
                try:
                    task = self.execute_tool('add_task', description=description, priority=priority)
                    return f"Added task #{task['id']}: {task['description']} (priority: {task['priority']})"
                except Exception as e:
                    return f"Error adding task: {str(e)}"
        
        if any(phrase in user_lower for phrase in ["list tasks", "show tasks", "all tasks", "tasks"]):
            # Make sure it's actually about listing, not adding
            if "add" not in user_lower and "create" not in user_lower:
                try:
                    tasks = self.execute_tool('list_tasks')
                    if not tasks:
                        return "No tasks found."
                    task_list = "\n".join([
                        f"  [{task['id']}] {task['description']} "
                        f"(priority: {task['priority']}, "
                        f"status: {'✓' if task['completed'] else '○'})"
                        for task in tasks
                    ])
                    return f"Tasks:\n{task_list}"
                except Exception as e:
                    return f"Error listing tasks: {str(e)}"
        
        if "complete task" in user_lower or "finish task" in user_lower:
            import re
            id_match = re.search(r'task\s+(\d+)', user_lower)
            if id_match:
                task_id = int(id_match.group(1))
                try:
                    task = self.execute_tool('complete_task', task_id=task_id)
                    return f"Completed task #{task['id']}: {task['description']}"
                except Exception as e:
                    return f"Error completing task: {str(e)}"
        
        # Fallback to parent's simple processing for calculator, etc.
        from agent.simple_agent import SimpleAgent
        simple_agent = SimpleAgent()
        simple_agent.tools = self.tools
        return simple_agent.process(user_input)


def main():
    """Demo of the advanced agent."""
    print("🚀 Advanced Agent Demo\n")
    
    agent = AdvancedAgent(
        name="Advanced Assistant",
        system_prompt=(
            "You are an advanced AI assistant with access to weather data "
            "and task management capabilities. Help users with various tasks."
        )
    )
    
    # Register built-in tools too
    agent.register_tools(get_builtin_tools())
    
    print(f"✅ Created {agent.name} with {len(agent.tools)} tools\n")
    
    # Demo interactions
    demos = [
        "What's the weather in Paris?",
        "Add task: Review the quarterly report (high priority)",
        "Add task: Buy groceries",
        "List all tasks",
        "Complete task 1",
        "What is 25 times 4?",
    ]
    
    print("Demo interactions:\n")
    for query in demos:
        print(f"User: {query}")
        response = agent.chat(query)
        print(f"Agent: {response}\n")
    
    print("="*60)
    print("\n✅ Advanced agent demo complete!")


if __name__ == "__main__":
    main()

