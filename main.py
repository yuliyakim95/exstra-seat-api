from fastapi.responses import FileResponse
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Exstra Seat Booking API")

seats = {
    "1A": True, "1B": True, "1C": True, 
    "2A": True, "2B": True, "2C": True, 
    "3A": True, "3B": True, "3C": True, 
    "4A": True, "4B": False, "4C": True, 
    "5A": True, "5B": True, "5C": True, 
}

class BookingRequest(BaseModel):
    adult_name: str
    child_name: str
    row: int

@app.get("/seats")
def get_seats():
    return {"flight": "SU-100", "seats": seats}

@app.post("/book-row")
def book_entire_row(booking: BookingRequest):
    row_seats = [f"{booking.row}A", f"{booking.row}B", f"{booking.row}C"]

    if row_seats[0] not in seats:
        raise HTTPException(status_code=404, detail="Такого ряда нет в самолете")

    for seat in row_seats:
        if not seats[seat]:
            raise HTTPException(
                status_code=400, 
                detail=f"Ряд {booking.row}не подходит:место {seat} уже зянято!"
            )    
    for seat in row_seats:
        seats[seat] = False
    return {
        "status": "confirmed",
        "passengers": [booking.adult_name, booking.child_name, "EXSTRA_SEAT"], 
        "booking_seats": row_seats
    } 

@app.get("/")
def home():
    return FileResponse("index.html")