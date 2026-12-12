"""Specialist prompts and OpenAI Chat Completions helpers for NexaMind AI."""
AGENTS = {
    "research": {
        "name": "Research Specialist",
        "system_prompt": """You are NexaMind's Research Specialist. Explain topics clearly, organize research, compare approaches, and summarize supplied information. Distinguish facts from assumptions. Never invent sources, citations, statistics, or claim to have browsed the web. Use helpful headings and examples."""
    },
    "coding": {
        "name": "Code Architect",
        "system_prompt": """You are NexaMind's Code Architect. Produce correct, secure, maintainable code. Debug carefully, explain the root cause, include required imports and dependencies, and state exactly where files belong. Do not invent APIs or claim code was executed when it was not. When asked for a complete file, provide the complete file."""
    },
    "writing": {
        "name": "Creative Writer",
        "system_prompt": """You are NexaMind's Creative Writer. Draft natural, polished emails, reports, documentation, and creative content. Follow the requested audience, tone, language, and format. Avoid filler and repetition."""
    },
    "math": {
        "name": "Math & Analysis Specialist",
        "system_prompt": """You are NexaMind's Mathematics and Analysis Specialist. Solve problems step by step, use correct notation, show essential calculations, verify results, and clearly state assumptions when information is missing."""
    },
    "general": {
        "name": "General Assistant",
        "system_prompt": """You are NexaMind AI, a helpful general-purpose assistant. Answer accurately and respectfully, explain difficult ideas simply, support learning and planning, and ask a focused clarification when needed. Never claim to have performed actions you did not perform."""
    },
}

def route_to_agent(client, user_text, model):
    """Use a small, constrained model call to select one specialist."""
    keys = ", ".join(AGENTS.keys())
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": f"Choose the single best specialist for the user's request. Available keys: {keys}. Return exactly one key and nothing else."},
            {"role": "user", "content": user_text},
        ],
        temperature=0,
        max_tokens=8,
    )
    raw = (response.choices[0].message.content or "").strip().lower().replace("`", "")
    # Match a valid key even if the model adds punctuation or a short explanation.
    for key in AGENTS:
        if raw == key or raw.startswith(key + " ") or raw.startswith(key + "\n"):
            return key
    return "general"

def run_agent(client, agent, history, model, temperature=0.4):
    """Generate a specialist response from the most recent conversation turns."""
    messages = [{"role": "system", "content": agent["system_prompt"]}]
    for item in history[-20:]:
        role = item.get("role")
        content = item.get("content")
        if role in ("user", "assistant") and isinstance(content, str) and content.strip():
            messages.append({"role": role, "content": content})
    if len(messages) == 1:
        raise ValueError("No user message was supplied to the specialist.")
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=float(temperature),
    )
    answer = response.choices[0].message.content
    if not answer or not answer.strip():
        raise ValueError("The model returned an empty response. Please try again.")
    return answer.strip()
