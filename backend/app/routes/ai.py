from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.db import get_db

from app.models.trip import Trip

import requests

router = APIRouter()

OLLAMA_URL = "http://localhost:11434/api/generate"


@router.post("/generate-trip")
def generate_trip(
    destination: str,
    days: int,
    budget: str,
    interests: str,
    db: Session = Depends(get_db)
):
    prompt = f"""
    You are a professional travel planner.

    Create a detailed itinerary:

    Destination: {destination}
    Days: {days}
    Budget: {budget}
    Interests: {interests}

    Include:
    - Day-wise itinerary
    - Places to visit
    - Food recommendations
    - Travel tips
    - Budget breakdown
    """

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "phi3",
            "prompt": prompt,
            "stream": False
        }
    )

    data = response.json()
    itinerary = data.get("response", "")

    new_trip = Trip(
        destination=destination,
        days=days,
        budget=budget,
        interests=interests,
        itinerary=itinerary,
    )

    db.add(new_trip)
    db.commit()

    return {
        "trip_plan": itinerary
    }


@router.get("/all-trips")
def get_all_trips(
    db: Session = Depends(get_db)
):

    trips = db.query(Trip).all()

    return trips

    prompt = f"""
    You are a professional travel planner.

    Create a detailed itinerary:

    Destination: {destination}
    Days: {days}
    Budget: {budget}
    Interests: {interests}

    Include:
    - Day-wise itinerary
    - Places to visit
    - Food recommendations
    - Travel tips
    - Budget breakdown
    """

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "phi3",
            "prompt": prompt,
            "stream": False
        }
    )

    data = response.json()

    itinerary = data.get("response", "")

    # SAVE TO DATABASE
    new_trip = Trip(
        destination=destination,
        days=days,
        budget=budget,
        interests=interests,
        itinerary=itinerary,
        
    )

    db.add(new_trip)

    db.commit()

    return {
        "trip_plan": itinerary
    }