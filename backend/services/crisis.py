CRISIS_KEYWORDS = [
    "suicide",
    "kill myself",
    "end my life",
    "die",
    "i can't go on"
]

def check_crisis(text: str):
    lowered = text.lower()
    for word in CRISIS_KEYWORDS:
        if word in lowered:
            return True
    return False