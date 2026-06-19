from pinecone import Pinecone, ServerlessSpec
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("PINECONE_API_KEY")

pc = Pinecone(api_key=api_key)

print("Pinecone connected successfully")

index = pc.Index('rag')


print(index.describe_index_stats()) 

# Upsert a record with metadata
index.upsert_records(
    namespace="__default__",
    records=[
        {
            "_id": "ai-1",
            "text": "Artificial Intelligence is transforming the world.",
            "category": "AI",
            "author": "Maneesha",
            "year": 2026
        }
    ]
)

# Fetch vector using ID
result = index.fetch(ids=["ai-1"])

print(result)
