import os
import ast
import copy
from pathlib import Path
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

MONGO_URI = os.environ.get("MONGO_URI")
MONGO_DB = os.environ.get("MONGO_DB")
COLLECTION = os.environ.get("MONGO_COLLECTION", "tweets")

QUERY_DIR = Path(__file__).resolve().parent

def connect_db():
    client = MongoClient(MONGO_URI)
    return client[MONGO_DB][COLLECTION]

collection = connect_db()

def load_pipeline(filename):
    return ast.literal_eval((QUERY_DIR / filename).read_text())

def status():
    collection.database.client.admin.command("ping")
    return {"db": MONGO_DB, "collection": COLLECTION, "documents": collection.estimated_document_count()}

def query1(screen_name="blcklcfr"):
    pipeline = load_pipeline("query1.py")
    pipeline[0]["$match"]["user.screen_name"]["$eq"] = screen_name
    return list(collection.aggregate(pipeline))

def query2(limit=1):
    pipeline = load_pipeline("query2.py")
    pipeline[-1]["$limit"] = int(limit)
    return list(collection.aggregate(pipeline))

def query3(limit=1):
    pipeline = load_pipeline("query3.py")
    pipeline[-1]["$limit"] = int(limit)
    return list(collection.aggregate(pipeline))

def query4(limit=100):
    pipeline = load_pipeline("query4.py")
    pipeline[-2]["$limit"] = int(limit)
    return list(collection.aggregate(pipeline))

def query5():
    pipeline = load_pipeline("query5.py")
    return list(collection.aggregate(pipeline))

def query6():
    pipeline = load_pipeline("query6.py")
    return list(collection.aggregate(pipeline))