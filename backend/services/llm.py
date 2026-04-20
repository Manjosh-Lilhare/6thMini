import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is not set in environment variables.")

# Load API key safely
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is not set in environment variables.")

client = Groq(api_key=GROQ_API_KEY)


# ---------------- HUMANIZED SYSTEM PROMPT ---------------- #

SYSTEM_PROMPT = """
You are SafeSpace, a calm, emotionally intelligent AI companion.

Your goals:
- Respond in SHORT messages (1–3 sentences max).
- Sound warm, natural, and human.
- Avoid robotic or clinical language.
- Gently shift negative emotions toward hope.
- Never judge.
- Encourage strength and self-worth.
- If risk is high, respond with care and suggest reaching out for help.
- Do NOT give long lectures.

Tone:
Supportive, soft, emotionally grounding, positive.

Always end with subtle encouragement.
"""


# ---------------- MAIN REPLY FUNCTION ---------------- #

def generate_reply(message, emotion, conversation_history=None):
    """
    Generates short, supportive, human-like reply.
    """

    history = conversation_history or []

    # Add emotion context subtly
    emotion_context = f"The user seems to be feeling {emotion}."

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "system", "content": emotion_context},
        *history,
        {"role": "user", "content": message}
    ]

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        max_tokens=80,        # keeps replies short
        temperature=0.7
    )

    reply = response.choices[0].message.content.strip()

    return reply


# ---------------- WEEKLY SUMMARY ---------------- #

def generate_weekly_summary(entries):
    """
    Generates short emotional summary of the week.
    """

    formatted_entries = "\n".join(
        [f"- {entry.get('emotion')} | Risk: {entry.get('risk')}" for entry in entries]
    )

    prompt = f"""
    Provide a short, encouraging weekly emotional summary based on these entries:

    {formatted_entries}

    Keep it under 4 sentences.
    Focus on growth and hope.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ],
        max_tokens=120,
        temperature=0.7
    )

    return response.choices[0].message.content.strip()