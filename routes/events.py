from fastapi import APIRouter
from database import events_collection
from models.event import Event

router = APIRouter(prefix="/api/events", tags=["Events"])

@router.get("/")
async def get_events():
    events = []
    async for e in events_collection.find():
        e["_id"] = str(e["_id"])
        events.append(e)
    return events

@router.post("/")
async def create_event(event: Event):
    await events_collection.insert_one(event.dict())
    return {"message": "Event created"}

router = APIRouter()

@router.post("/events")
async def create_event(event: Event):
    await events_collection.insert_one(event.dict())
    return {"message": "Event created"}

@router.get("/events")
async def list_events():
    events = await events_collection.find({}, {"_id": 0}).to_list(100)
    return events
