import asyncio
from collections.abc import AsyncIterable, Iterable

from fastapi import FastAPI
from fastapi.sse import EventSourceResponse, ServerSentEvent
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None


items = [
    Item(name="Plumbus", description="A multi-purpose household device."),
    Item(name="Portal Gun", description="A portal opening device."),
    Item(name="Meeseeks Box", description="A box that summons a Meeseeks."),
]


@app.get("/items/stream", response_class=EventSourceResponse)
async def sse_items():
    for item in items:
        await asyncio.sleep(2)
        yield ServerSentEvent(data=item.json(), event="item_update", id=str(items.index(item) + 1), retry=5000)

# Code below omitted 👇


@app.get("/items/serverSentEvents", response_class=EventSourceResponse)
async def stream_items() -> AsyncIterable[ServerSentEvent]:
    yield ServerSentEvent(comment="stream of item updates")
    for i, item in enumerate(items):
        await asyncio.sleep(2)
        yield ServerSentEvent(data=item, event="item_update", id=str(i + 1), retry=5000)        