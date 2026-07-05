from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Your assigned API key
API_KEY = "ak_gqzj2b8fw4v0nx7yi8la5fzg"

# Your IITM email
EMAIL = "22f2000105@ds.study.iitm.ac.in"


# Request models
class Event(BaseModel):
    user: str
    amount: float
    ts: int


class EventRequest(BaseModel):
    events: list[Event]


@app.post("/analytics")
def analytics(
    data: EventRequest,
    x_api_key: str = Header(None)
):
    # Check API key
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")

    # Total events
    total_events = len(data.events)

    # Unique users
    unique_users = len(set(event.user for event in data.events))

    # Revenue (only positive amounts)
    revenue = sum(event.amount for event in data.events if event.amount > 0)

    # Calculate total positive revenue per user
    user_totals = {}

    for event in data.events:
        if event.amount > 0:
            user_totals[event.user] = user_totals.get(event.user, 0) + event.amount

    # Find top user
    if user_totals:
        top_user = max(user_totals, key=user_totals.get)
    else:
        top_user = ""

    # Return response
    return {
        "email": EMAIL,
        "total_events": total_events,
        "unique_users": unique_users,
        "revenue": revenue,
        "top_user": top_user
    }