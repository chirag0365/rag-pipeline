from pymongo import MongoClient, UpdateOne
from app.core.config import settings

class Document:
    def __init__(self, payload):
        self.payload = payload

class VectorStore:
    def __init__(self):
        self.client = MongoClient(settings.MONGO_URI)
        self.db = self.client[settings.MONGO_DB_NAME]
        self.collection = self.db[settings.COLLECTION_NAME]

    def upsert(self, ids, vectors, payloads):
        operations = []
        for i in range(len(ids)):
            doc = {
                "id": ids[i],
                "embedding": vectors[i].tolist() if hasattr(vectors[i], "tolist") else vectors[i],
                "payload": payloads[i]
            }
            operations.append(UpdateOne({"id": ids[i]}, {"$set": doc}, upsert=True))
        
        if operations:
            self.collection.bulk_write(operations)

    def search(self, query_vector, k=10):
        pipeline = [
            {
                "$vectorSearch": {
                    "index": "vector_index",
                    "path": "embedding",
                    "queryVector": query_vector.tolist() if hasattr(query_vector, "tolist") else query_vector,
                    "numCandidates": k * 10,
                    "limit": k
                }
            },
            {
                "$project": {"_id": 0, "payload": 1, "score": {"$meta": "vectorSearchScore"}}
            }
        ]
        results = list(self.collection.aggregate(pipeline))
        return [Document(r["payload"]) for r in results]
