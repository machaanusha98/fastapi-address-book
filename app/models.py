from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class Address(Base):
    __tablename__ = "addresses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    street = Column(String)
    city = Column(String)
    latitude = Column(Float)
    longitude = Column(Float)