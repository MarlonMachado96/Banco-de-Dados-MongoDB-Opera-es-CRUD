from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from typing import Any, Dict, List, Optional

class MongoCRUD:
    def __init__(self, uri: str, db_name: str, collection_name: str):
        self.uri = uri
        self.db_name = db_name
        self.collection_name = collection_name
        self.client: Optional[MongoClient] = None
        self.db = None
        self.collection = None
        self.connect()

    def connect(self):
        try:
            self.client = MongoClient(self.uri, serverSelectionTimeoutMS=5000)
            self.client.admin.command("ping")
            self.db = self.client[self.db_name]
            self.collection = self.db[self.collection_name]
        except ConnectionFailure as e:
            raise ConnectionFailure(f"Não foi possível conectar ao MongoDB: {e}")

    def create_one(self, document: Dict[str, Any]) -> str:
        result = self.collection.insert_one(document)
        return str(result.inserted_id)

    def create_many(self, documents: List[Dict[str, Any]]) -> List[str]:
        result = self.collection.insert_many(documents)
        return [str(_id) for _id in result.inserted_ids]

    def read_one(self, filter_query: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        return self.collection.find_one(filter_query)

    def read_many(self, filter_query: Dict[str, Any] = {}, limit: int = 0) -> List[Dict[str, Any]]:
        cursor = self.collection.find(filter_query)
        if limit > 0:
            cursor = cursor.limit(limit)
        return list(cursor)

    def update_one(self, filter_query: Dict[str, Any], update_fields: Dict[str, Any]) -> int:
        result = self.collection.update_one(filter_query, {"$set": update_fields})
        return result.modified_count

    def update_many(self, filter_query: Dict[str, Any], update_fields: Dict[str, Any]) -> int:
        result = self.collection.update_many(filter_query, {"$set": update_fields})
        return result.modified_count

    def delete_one(self, filter_query: Dict[str, Any]) -> int:
        result = self.collection.delete_one(filter_query)
        return result.deleted_count

    def delete_many(self, filter_query: Dict[str, Any]) -> int:
        result = self.collection.delete_many(filter_query)
        return result.deleted_count

    def drop_collection(self):
        self.collection.drop()
