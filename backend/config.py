import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "supersecretkey")
    MONGO_URI = os.environ.get(
        "MONGO_URI",
        "mongodb+srv://koushik_mac_db:UW1doG3Bzj00LoXw@cluster0.flotwsd.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
    )
