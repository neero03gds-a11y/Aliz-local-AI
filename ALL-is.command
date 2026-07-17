#!/bin/bash

# Docker indítása
open -a Docker

# Ollama indítása, ha nem fut
if ! pgrep -x "ollama" >/dev/null; then
    /opt/homebrew/bin/ollama serve &
fi

# Várakozás, amíg az Ollama elérhető
until curl -s http://127.0.0.1:11434/api/tags >/dev/null
do
    sleep 1
done

# Várakozás, amíg a WebUI elérhető
until curl -s http://localhost:3000 >/dev/null
do
    sleep 1
done

# Böngésző megnyitása
open http://localhost:3000