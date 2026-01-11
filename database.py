from motor.motor_asyncio import AsyncIOMotorClient

class Database:
    client: AsyncIOMotorClient = None

db = Database()

def get_database():
    return db.client.get_database("livekit_platform")
