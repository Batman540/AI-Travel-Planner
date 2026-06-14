from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey

from app.database.db import Base


class Trip(Base):

    __tablename__ = "trips"

    id = Column(Integer, primary_key=True, index=True)

    destination = Column(String)

    days = Column(Integer)

    budget = Column(String)

    interests = Column(String)

    itinerary = Column(String)

    #user_id = Column(Integer, ForeignKey("users.id"))