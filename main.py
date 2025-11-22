import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from database import db, create_document, get_documents
from schemas import Booking

app = FastAPI(title="Barber Shop API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Barber Shop API Running"}

@app.get("/test")
def test_database():
    response = {
        "backend": "✅ Running",
        "database": "❌ Not Available",
        "database_url": None,
        "database_name": None,
        "connection_status": "Not Connected",
        "collections": []
    }

    try:
        if db is not None:
            response["database"] = "✅ Available"
            response["database_url"] = "✅ Configured"
            response["database_name"] = db.name if hasattr(db, 'name') else "✅ Connected"
            response["connection_status"] = "Connected"

            try:
                collections = db.list_collection_names()
                response["collections"] = collections[:10]
                response["database"] = "✅ Connected & Working"
            except Exception as e:
                response["database"] = f"⚠️  Connected but Error: {str(e)[:50]}"
        else:
            response["database"] = "⚠️  Available but not initialized"

    except Exception as e:
        response["database"] = f"❌ Error: {str(e)[:50]}"

    import os
    response["database_url"] = "✅ Set" if os.getenv("DATABASE_URL") else "❌ Not Set"
    response["database_name"] = "✅ Set" if os.getenv("DATABASE_NAME") else "❌ Not Set"

    return response

class CreateBookingRequest(Booking):
    pass

@app.get("/api/services")
def list_services():
    return [
        {"id": "cut", "name": "Haircut", "duration": 30, "price": 25},
        {"id": "cut-beard", "name": "Haircut + Beard", "duration": 45, "price": 35},
        {"id": "beard", "name": "Beard Trim", "duration": 20, "price": 15},
        {"id": "fade", "name": "Skin Fade", "duration": 40, "price": 30},
        {"id": "kids", "name": "Kids Cut", "duration": 25, "price": 20},
    ]

@app.post("/api/bookings")
def create_booking(payload: CreateBookingRequest):
    try:
        booking_id = create_document("booking", payload)
        return {"success": True, "id": booking_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/bookings")
def get_bookings(date: str | None = None):
    try:
        filter_dict = {"date": date} if date else {}
        docs = get_documents("booking", filter_dict=filter_dict, limit=100)
        for d in docs:
            d["_id"] = str(d["_id"])  # serialize ObjectId
        return docs
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
