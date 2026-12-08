from fastapi import FastAPI
from pydantic import BaseModel
from simulator import calculate_scores
from player_service import predict_kills
from fastapi import HTTPException
import numpy as np

players = {
    "KISS": [5, 3, 7],
    "Jacob": [2, 4, 1],
    "Baren": [3, 2, 4]
}
app = FastAPI()
@app.get("/players/{player}")
def getplayer(player:str):
    if player not in players:
        raise HTTPException(status_code=404,detail="not Found")
    return{
        "player" : player,
        "total_kills" : sum(players[player]),

    }
@app.get("/players")
def searchPlayers(player:str):
    if player not in players:
        raise HTTPException(status_code=404,detail="not found")
    return{
        "player" : player,
        "kills_total": sum(players[player]),
    }

class PredictionModel(BaseModel):
    player :str
    remaining_matches :int
@app.post("/predict")
def predictionKills(request:PredictionModel):
    result = predict_kills(
    players[request.player],
    request.remaining_matches
)
    return {
    "player": request.player,
    "average_kills": result[0],
    "predicted_kills": result[1],
}
 