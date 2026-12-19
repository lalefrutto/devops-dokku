import os
import socket
from datetime import datetime, timezone

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="devops-dokku")

STARTED_AT = datetime.now(timezone.utc)
VERSION = os.environ.get("GIT_REV", "local")[:7]


def info() -> dict:
    return {
        "app": "devops-dokku",
        "version": VERSION,
        "host": socket.gethostname(),
        "started_at": STARTED_AT.isoformat(timespec="seconds"),
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/api/info")
def api_info():
    return info()


@app.get("/", response_class=HTMLResponse)
def index():
    i = info()
    return f"""<!doctype html>
<html lang="ru">
<head><meta charset="utf-8"><title>devops-dokku</title>
<style>
  body {{ font-family: system-ui, sans-serif; max-width: 40rem; margin: 4rem auto; }}
  code {{ background: #f2f2f2; padding: .1rem .3rem; }}
</style></head>
<body>
  <h1>Hello from Dokku 🚀</h1>
  <p>Задеплоено через GitHub Actions на self-hosted runner.</p>
  <ul>
    <li>Версия (коммит): <code>{i['version']}</code></li>
    <li>Контейнер: <code>{i['host']}</code></li>
    <li>Запущен: <code>{i['started_at']}</code></li>
  </ul>
</body>
</html>"""
