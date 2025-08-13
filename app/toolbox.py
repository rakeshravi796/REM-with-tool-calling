from typing import Callable, Dict, Any

ToolFn   = Callable[..., Any]
ToolDesc = Dict[str, Any]

_REGISTRY: Dict[str, Dict[str, Any]] = {}     # name ➜ {func, schema}

def register_tool(*, name: str, description: str, parameters: dict) -> Callable[[ToolFn], ToolFn]:
    """
    Decorator that adds the wrapped function to the global tool registry
    and stores its JSON schema so it can be advertised to Bedrock.
    """
    def decorator(fn: ToolFn) -> ToolFn:
        if name in _REGISTRY:
            raise ValueError(f"Duplicate tool name: {name}")
        _REGISTRY[name] = {
            "func":   fn,
            "schema": {
                "name": name,
                "description": description,
                "parameters": parameters
            }
        }
        return fn
    return decorator

def get_tool_schema_list() -> list[dict]:
    return [info["schema"] for info in _REGISTRY.values()]

def run_tool(call: dict) -> Any:
    name = call.get("name")
    args = call.get("arguments", {})
    entry = _REGISTRY.get(name)
    if entry is None:
        raise ValueError(f"Unknown tool: {name}")
    return entry["func"](**args)
