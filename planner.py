TASKS = [
    {"Parent Task": "Implement mem0 → VectorDB sync and search", "Subtask": "Choose vector DB (Weaviate or Milvus) and deploy container."},
    {"Parent Task": "Implement mem0 → VectorDB sync and search", "Subtask": "Write ETL to ingest mem0 JSON into vector store with embeddings."},
]

def get_next_task():
    return TASKS.pop(0) if TASKS else None