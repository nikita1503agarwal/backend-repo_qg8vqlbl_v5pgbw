"""
Database Schemas

Define your MongoDB collection schemas here using Pydantic models.
These schemas are used for data validation in your application.

Each Pydantic model represents a collection in your database.
Model name is converted to lowercase for the collection name:
- User -> "user" collection
- Product -> "product" collection
- BlogPost -> "blogs" collection
"""

from pydantic import BaseModel, Field
from typing import Optional

class Booking(BaseModel):
    """
    Bookings collection schema
    Collection name: "booking"
    """
    name: str = Field(..., description="Client full name")
    phone: str = Field(..., description="Contact phone number")
    service_id: str = Field(..., description="Selected service id")
    service_name: str = Field(..., description="Selected service name (redundant for convenience)")
    date: str = Field(..., description="Booking date in YYYY-MM-DD")
    time: str = Field(..., description="Booking time in HH:MM 24h format")
    notes: Optional[str] = Field(None, description="Optional notes or preferences")
