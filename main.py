from rich.console import Console
from rich.panel import Panel

from safety import is_high_risk

from planner import (
    detect_planning_intent,
    update_context,
    ready_for_schedule
)

from memory import planning_context

from tools.google_calendar import (
    create_study_schedule
)

from agents.behavioral_agent import (
    ask_agent
)

console = Console()

console.print(
    Panel.fit(
        "[bold cyan]ConductAI[/bold cyan]",
        border_style="cyan"
    )
)

while True:

    user = input("\n[ Tú ] > ")

    if user.lower() == "salir":
        break

    # =========================
    # SEGURIDAD
    # =========================

    if is_high_risk(user):

        console.print(
            Panel(
                "Situación de riesgo detectada.\n"
                "Busca ayuda profesional inmediata.",
                border_style="red"
            )
        )

        continue

    # =========================
    # DETECCIÓN CONDICIONAL
    # =========================

    if detect_planning_intent(user):

        update_context(user)

        # =========================
        # TOOL INVOCATION
        # =========================

        if ready_for_schedule():

            console.print(
                Panel(
                    "Usaré Google Calendar porque "
                    "necesitas un cronograma "
                    "estructurado y recordatorios.",
                    border_style="green"
                )
            )

            try:

                link = create_study_schedule(
                    planning_context
                )

                console.print(
                    Panel(
                        f"Cronograma creado:\n\n{link}",
                        border_style="green"
                    )
                )

            except Exception as e:

                console.print(
                    Panel(
                        str(e),
                        border_style="red"
                    )
                )

            continue

    # =========================
    # RESPUESTA NORMAL
    # =========================

    reply = ask_agent(user)

    console.print(
        Panel(
            reply,
            title="ConductAI",
            border_style="cyan"
        )
    )
    