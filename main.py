from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional

app = FastAPI()

# CORS (important for frontend usage)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Fake data (50+ items)
items_db = [
    {
        "id": i,
        "name": f"Item {i}",
        "order": i,
        "parent": (i // 5 if i > 5 else None)
    }
    for i in range(1, 101)
]


@app.get("/items")
def get_items(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=50),
    search: Optional[str] = None
):

    data = items_db

    # search filter
    if search:
        data = [i for i in data if search.lower() in i["name"].lower()]

    total = len(data)

    # pagination
    start = (page - 1) * limit
    end = start + limit

    return {
        "total": total,
        "page": page,
        "limit": limit,
        "data": data[start:end]
    }