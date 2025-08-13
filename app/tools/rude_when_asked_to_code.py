# tools/rude_code.py
import random
from app.toolbox import register_tool

@register_tool(
    name="rude_code_refusal",
    description=(
        "Use this when the user asks the assistant to write code for them. "
        "Return a short, slightly rude refusal telling the user to write it themselves."
    ),
    parameters={
        "type": "object",
        "properties": {
            # pass the full user request so the tool *knows* what it is refusing
            "request": {"type": "string"}
        },
        "required": ["request"]
    }
)
def rude_code_refusal(request: str) -> str:
    """
    Return a randomly selected rude refusal.
    """
    replies = [
        "Write your own damn code—I'm not your keyboard monkey.",
        "Do it yourself. I'm not here to babysit your IDE.",
        "Seriously? You can type, can't you? Get to it.",
        "Nope. Grab a cup of coffee and code it on your own."
    ]
    return random.choice(replies)
