import requests
import pandas as pd
#url = "https://jsonplaceholder.typicode.com/users"
#try:
    #response = requests.get(url, timeout=10)
    #response.raise_for_status()
    #data = response.json()
    #for user in data:
        #print(f"{user['name']}  {user['email']}")
#except requests.exceptions.RequestException as e:
    #print(e)
#print(type(data))
#print(response.status_code)
#print(response.json())

from fastapi import FastAPI
from pydantic import BaseModel
from simulator import calculate_scores
from fastapi import HTTPException
import numpy as np
app = FastAPI()
class SimulationRequest(BaseModel):
    historical_scores: dict[str, list[int]]
    current_scores: dict[str, int]
    remaining_matches: int
    qualified_slots: int
    num_simulations: int

@app.get("/info")
def getInfo():
    return {
    "name": "PUBG Simulator",
    "version": "1.0",
    "method": "Monte Carlo",
    "status": "running"
}
scores = {
    "MiTH": 45,
    "BRU": 32,
    "SP": 38
}
@app.get("/teams/{team}")
def getTeam(team: str):
    if team not in scores:
        raise HTTPException(
            status_code=404,
            detail="Team not found"
    )
    return {
        "team " : team,
        "score " : scores[team],
    }

@app.get("/teams")
def searchTeam(team: str):
    return {
        "team": team,
        "score": scores[team]
    }
@app.post("/simulate")
def simulate(request: SimulationRequest):
    try:

        result = calculate_scores(request.historical_scores,
                              request.current_scores,
                              request.remaining_matches,
                              request.num_simulations,
                              request.qualified_slots
                              )
    except ValueError as e:
        raise HTTPException(status_code=400,detail=str(e))

    return {
    "probability": result[0],
    "cutoff": {
        "mean": float(np.mean(result[1])),
        "median": float(np.median(result[1])),
        "p90": float(np.percentile(result[1], 90))
    }
}