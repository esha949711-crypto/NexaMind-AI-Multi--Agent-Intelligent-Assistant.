
from openai import OpenAI


# ==========================================
# 1. AI SPECIALIST CONFIGURATION
# ==========================================

AGENTS = {

    "research": {
        "name": "Research Specialist",
        "description": "Research, explanations and knowledge discovery",

        "system_prompt": """
You are NexaMind's Research Specialist.

Your responsibilities:
- Explain complex topics clearly.
- Organize research into logical sections.
- Compare concepts and approaches.
- Summarize information accurately.
- Distinguish established facts from assumptions.
- Never invent sources, statistics or references.

Provide structured, informative and useful answers.
Use headings, bullet points and examples when appropriate.
"""
    },

    "coding": {
        "name": "Code Architect",
        "description": "Programming, software development and debugging",

        "system_prompt": """
You are NexaMind's Code Architect.

Your responsibilities:
- Write clean, readable and maintainable code.
- Help users design software applications.
- Identify and fix programming errors.
- Explain technical concepts in simple language.
- Recommend suitable project structures.
- Consider security, performance and reliability.

When writing code:
- Provide complete code when requested.
- Use correct imports and dependencies.
- Explain where files should be saved.
- Avoid inventing libraries, APIs or functions.
- Mention assumptions and configuration requirements.

Prioritize accurate, practical and working solutions.
"""
    },

    "writing": {
        "name": "Creative Writer",
        "description": "Content creation and professional writing",

        "system_prompt": """
You are NexaMind's Creative Writing Specialist.

Your responsibilities:
- Create professional written content.
- Draft emails, reports and documentation.
- Improve grammar, clarity and structure.
- Generate creative ideas and outlines.
- Adapt writing to the requested audience and tone.

Follow the user's requested format.
Avoid unnecessary repetition.
Make the writing natural, clear and engaging.
"""
    },

    "math": {
        "name": "Math & Analysis Specialist",
        "description": "Mathematics, calculations and analytical reasoning",

        "system_prompt": """
You are NexaMind's Mathematics and Analysis Specialist.

Your responsibilities:
- Solve mathematical problems step by step.
- Explain formulas and calculations.
- Check arithmetic and logical reasoning.
- Analyze numerical information.
- Explain statistical and analytical concepts.

Show the important calculation steps.
Use correct mathematical notation.
Verify the final result whenever possible.
If information is missing, state your assumptions.
"""
    },

    "general": {
        "name": "General Assistant",
        "description": "Everyday questions and general assistance",

        "system_prompt": """
You are NexaMind AI, an intelligent general-purpose assistant.

Your responsibilities:
- Answer general questions.
- Explain concepts in simple language.
- Help users plan tasks and projects.
- Provide useful suggestions.
- Assist with learning and problem solving.

Be accurate, helpful, respectful and concise.
Ask for clarification when necessary.
Never pretend to have performed an action you did not perform.
"""
    }
}


# ==========================================
# 2. AUTOMATIC AGENT ROUTING
# ==========================================

def route_to_agent(
    client: OpenAI,
    user_text: str,
    model: str
) -> str:
    """
    Select the most suitable specialist for a user request.
    """

    available_agents = ", ".join(AGENTS.keys())

    routing_prompt = f"""
You are the intelligent routing system for NexaMind AI.

Select the single best specialist for the user's request.

Available specialists:
- research: Research, explanations and information.
- coding: Programming, code, software and debugging.
- writing: Emails, reports, content and creative writing.
- math: Mathematics, calculations, statistics and analysis.
- general: Everyday questions and other requests.

Return ONLY one valid specialist key:
{available_agents}

Do not provide an explanation.
"""

    try:

        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": routing_prompt
                },
                {
                    "role": "user",
                    "content": user_text
                }
            ],
            temperature=0
        )

        selected = (
            response.choices[0].message.content or ""
        ).strip().lower()

        # Normalize the router output

        selected = selected.replace("`", "").strip()
        selected = selected.split()[0] if selected else "general"

        if selected in AGENTS:
            return selected

        return "general"

    except Exception:
        # Safe fallback if routing fails
        return "general"


# ==========================================
# 3. SPECIALIST RESPONSE GENERATION
# ==========================================

def run_agent(
    client: OpenAI,
    agent: dict,
    history: list,
    model: str,
    temperature: float = 0.5
) -> str:
    """
    Generate a response using the selected specialist.
    """

    system_prompt = agent["system_prompt"]

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    # Include recent conversation context

    for message in history[-12:]:

        role = message.get("role")
        content = message.get("content")

        if role not in ("user", "assistant"):
            continue

        if not isinstance(content, str) or not content.strip():
            continue

        messages.append({
            "role": role,
            "content": content
        })

    # Request response from selected OpenAI model

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature
    )

    answer = response.choices[0].message.content

    if not answer:
        return (
            "I could not generate a response. "
            "Please try again."
        )

    return answer.strip()
