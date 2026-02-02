#!/usr/bin/env python3
"""Sendet eine 'Hallo Welt' Nachricht an Telegram."""

import sys
import urllib.request
import urllib.parse
import json

# Konfiguration – hier eigene Werte eintragen oder per Umgebungsvariable setzen
BOT_TOKEN = "<BOT_TOKEN>"
CHAT_ID = "<CHAT_ID>"


def send_message(bot_token: str, chat_id: str, text: str) -> dict:
    """Sendet eine Textnachricht über die Telegram Bot API."""
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    data = urllib.parse.urlencode({"chat_id": chat_id, "text": text}).encode()

    req = urllib.request.Request(url, data=data)
    with urllib.request.urlopen(req) as response:
        return json.loads(response.read().decode())


def main():
    import os

    bot_token = os.environ.get("TELEGRAM_BOT_TOKEN", BOT_TOKEN)
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", CHAT_ID)

    if "<BOT_TOKEN>" in bot_token or "<CHAT_ID>" in chat_id:
        print(
            "Fehler: Bitte BOT_TOKEN und CHAT_ID konfigurieren.\n"
            "Entweder direkt im Script oder per Umgebungsvariable:\n"
            "  export TELEGRAM_BOT_TOKEN='dein-token'\n"
            "  export TELEGRAM_CHAT_ID='deine-chat-id'"
        )
        sys.exit(1)

    result = send_message(bot_token, chat_id, "Hallo Welt")

    if result.get("ok"):
        print("Nachricht 'Hallo Welt' erfolgreich gesendet!")
    else:
        print(f"Fehler beim Senden: {result}")
        sys.exit(1)


if __name__ == "__main__":
    main()
