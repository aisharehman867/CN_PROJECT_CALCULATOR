from backend.database import Base, engine
from backend.models import User,Calculation

if engine:
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")
else:
    print("Database connection not available!")
