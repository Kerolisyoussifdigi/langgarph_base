"""Optional FastAPI server exposing the graph"""
from __future__ import annotations

from fastapi import FastAPI

from .schema import Message

app = FastAPI(title="LangGraph API")


@app.post("/run")
def run_graph(msg: Message) -> dict:
    # placeholder behavior
    return {"echo": msg.content}
