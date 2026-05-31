from pymongo import MongoClient
from bson.objectid import ObjectId
from . import __name__ as pkg
from config import Config

client = None

def init_db():
    global client
    if client is None:
        client = MongoClient(Config.MONGO_URI)
    return client[Config.MONGO_URI.rsplit('/', 1)[-1]]

def get_db():
    if client is None:
        return init_db()
    return client[Config.MONGO_URI.rsplit('/', 1)[-1]]

def obj_id(id_str):
    try:
        return ObjectId(id_str)
    except Exception:
        return None
