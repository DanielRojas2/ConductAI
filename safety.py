HIGH_RISK_WORDS = [
    "suicidio",
    "matarme",
    "autolesión",
    "autolesion",
    "quiero morir",
]

def is_high_risk(text):

    text = text.lower()

    return any(
        word in text
        for word in HIGH_RISK_WORDS
    )
