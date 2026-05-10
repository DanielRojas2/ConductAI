from memory import planning_context

def detect_planning_intent(text):

    text = text.lower()

    keywords = [
        "rutina",
        "cronograma",
        "horario",
        "plan",
        "organizar",
        "estudiar",
        "hábito",
    ]

    return any(
        word in text
        for word in keywords
    )

def update_context(user_text):

    text = user_text.lower()

    if (
        "examen" in text or
        "estudio" in text
    ):

        planning_context["goal"] = user_text

    if (
        "viernes" in text or
        "lunes" in text
    ):

        planning_context["deadline"] = user_text

    if (
        "7" in text or
        "pm" in text or
        "noche" in text
    ):

        planning_context["available_time"] = user_text

def ready_for_schedule():

    return all([
        planning_context["goal"],
        planning_context["deadline"],
        planning_context["available_time"],
    ])
