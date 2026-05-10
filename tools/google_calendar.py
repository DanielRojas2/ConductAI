from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

from datetime import datetime, timedelta

import pickle
import os
import time

SCOPES = [
    "https://www.googleapis.com/auth/calendar"
]

def google_auth():

    creds = None

    if os.path.exists("token.pickle"):

        with open("token.pickle", "rb") as token:
            creds = pickle.load(token)

    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:

            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json",
                SCOPES
            )

            creds = flow.run_local_server(port=0)

        with open("token.pickle", "wb") as token:
            pickle.dump(creds, token)

    return creds

creds = google_auth()

calendar_service = build(
    "calendar",
    "v3",
    credentials=creds
)

def create_study_schedule(context):

    calendar_url = (
        "https://calendar.google.com/calendar/u/0/r"
    )

    now = datetime.now()

    topics = [
        "Álgebra",
        "Aritmética",
        "Repaso",
    ]

    current_day = 1

    for topic in topics:

        start_time = (
            now +
            timedelta(days=current_day)
        ).replace(
            hour=19,
            minute=0,
            second=0,
            microsecond=0
        )

        end_time = start_time + timedelta(hours=2)

        event = {
            "summary": f"ConductAI - {topic}",
            "description": (
                f"Objetivo:\n{context['goal']}"
            ),
            "start": {
                "dateTime": start_time.isoformat(),
                "timeZone": "America/La_Paz",
            },
            "end": {
                "dateTime": end_time.isoformat(),
                "timeZone": "America/La_Paz",
            },
        }

        calendar_service.events().insert(
            calendarId="primary",
            body=event
        ).execute()

        time.sleep(1)

        current_day += 1

    return calendar_url
