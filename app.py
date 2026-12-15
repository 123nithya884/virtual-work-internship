from flask import Flask, request, redirect, url_for
import os
import time
import psycopg2
from psycopg2.extras import RealDictCursor

app = Flask(__name__)


def connect_db():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        dbname=os.getenv("DB_NAME", "events"),
        user=os.getenv("DB_USER", "events_app"),
        password=os.environ["DB_PASSWORD"],
        connect_timeout=3,
    )


def initialize_db():
    for attempt in range(30):
        try:
            with connect_db() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        CREATE TABLE IF NOT EXISTS events (
                            id SERIAL PRIMARY KEY,
                            title TEXT NOT NULL,
                            event_date DATE NOT NULL,
                            created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
                        )
                    """)
            return
        except psycopg2.OperationalError:
            if attempt == 29:
                raise
            time.sleep(2)


@app.get("/health")
def health():
    return "ok", 200, {"Content-Type": "text/plain; charset=utf-8"}


@app.get("/")
def index():
    initialize_db()
    with connect_db() as connection:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute("SELECT id, title, event_date FROM events ORDER BY event_date, id")
            events = cursor.fetchall()
    rows = "".join(
        f"<tr><td>{event['title']}</td><td>{event['event_date']}</td></tr>"
        for event in events
    ) or '<tr><td colspan="2">No events yet. Add the first one below.</td></tr>'
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Campus Events</title><style>
body{{font:16px system-ui,sans-serif;background:#f3f6fb;color:#172033;margin:0}}main{{max-width:760px;margin:48px auto;padding:28px;background:white;border-radius:16px;box-shadow:0 8px 32px #1a2b4412}}h1{{margin-top:0}}.tag{{color:#4b5f82}}form{{display:flex;gap:10px;flex-wrap:wrap;margin:24px 0}}input,button{{font:inherit;padding:10px;border:1px solid #ccd5e2;border-radius:8px}}button{{background:#234fce;color:white;border:0;cursor:pointer}}table{{width:100%;border-collapse:collapse}}td,th{{text-align:left;padding:12px;border-bottom:1px solid #e7ebf2}}
</style></head><body><main><p class="tag">COLLEGE EVENT PORTAL</p><h1>Campus Events</h1><p>Browse upcoming events and keep the campus connected.</p>
<form method="post" action="/events"><input name="title" placeholder="Event name" required maxlength="120"><input name="event_date" type="date" required><button type="submit">Add event</button></form>
<table><thead><tr><th>Event</th><th>Date</th></tr></thead><tbody>{rows}</tbody></table>
<p class="tag">Service health: <a href="/health">/health</a></p></main></body></html>"""


@app.post("/events")
def add_event():
    title = request.form.get("title", "").strip()
    event_date = request.form.get("event_date", "")
    if title and event_date:
        initialize_db()
        with connect_db() as connection:
            with connection.cursor() as cursor:
                cursor.execute("INSERT INTO events (title, event_date) VALUES (%s, %s)", (title, event_date))
    return redirect(url_for("index"))
