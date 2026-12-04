from fastapi.responses import FileResponse
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Exstra Seat Booking API")

STATUS_FREE =  "free"
STATUS_HOLD = "hold"
STATUS_BOOKED = "booked"

seats = {}
for row in range(1,31):
    for letter in ["A", "B", "C", "D", "E", "F"]:
        seats[f"{row}{letter}"] = STATUS_FREE



@app.get("/seats")
def get_seats():
    return {"flight": "SU-100", "seats": seats}

@app.post("/seats/{seat_id}/hold")
def hold_seat(seat_id:str):
    seat_id = seat_id.upper()
    if seat_id not in seats:
        raise HTTPException(
            status_code=404, detail=f"Seat {seat_id} is not found"
        )
    if seats[seat_id] !=STATUS_FREE:
        raise HTTPException(
            status_code=409, detail=f"Seat {seat_id} is not available"
        )
    seats[seat_id] = STATUS_HOLD
    return {"seat_id": seat_id, "status": seats[seat_id]}

@app.post("/seats/{seat_id}/book")
def book_seat(seat_id: str):
    seat_id = seat_id.upper()
    if seat_id not in seats:
          raise HTTPException(
              status_code=404, detail=f"Seat {seat_id} is not found"
          )
    if seats[seat_id] !=STATUS_HOLD:
        raise HTTPException(
            status_code=409, detail=f"Seat {seat_id} is not available"
        )
    seats[seat_id] = STATUS_BOOKED
    return {"seat_id": seat_id, "status": seats[seat_id]}

@app.post("/seats/{seat_id}/release")
def release_seat(seat_id: str):
    seat_id = seat_id.upper()
    if seat_id not in seats:
        raise HTTPException(status_code=404, detail=f"Seat {seat_id} is not found")
    if seats[seat_id] != STATUS_HOLD:
        raise HTTPException(
            status_code=409, detail=f"Seat {seat_id} is not hold"
        )
    seats[seat_id] = STATUS_FREE
    return {"seat_id": seat_id, "status": seats[seat_id]}

@app.get("/")
def home():
    return FileResponse("index.html")