from pymongo.mongo_client import MongoClient

client = MongoClient("mongodb://localhost:27017")

db = client.batch_db
collection_name = db['batch_collection']