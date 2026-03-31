from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
import random

app = FastAPI()

# -------------------- CORS --------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------- Name Pools --------------------
first_names = [
    "Aarav", "Sita", "John", "Emily", "Rohan", "Ayesha", "David",
    "Sophia", "Liam", "Noah", "Maya", "Oliver", "Emma", "Lucas",
    "Isabella", "James", "Mia", "Benjamin", "Amelia", "Elijah"
]

last_names = [
    "Sharma", "Thapa", "Smith", "Brown", "Patel", "Johnson",
    "Williams", "Davis", "Miller", "Wilson", "Moore", "Taylor"
]

# -------------------- Parent Categories (STRING) --------------------
parents = [
    "Admin", "Manager", "Developer", "Designer", "Tester"
]

# -------------------- Fake Database (50+ items) --------------------
items_db = [
    {
        "id": i,
        "name": f"{random.choice(first_names)} {random.choice(last_names)}",
        "order": i,
        "parent": random.choice(parents) if i > 5 else None
    }
    for i in range(1, 61)   # ✅ 60 items (50+ requirement)
]

# -------------------- API --------------------
@app.get("/items")
def get_items(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=50),
    search: Optional[str] = None
):

    data = items_db

    # -------------------- SEARCH --------------------
    if search:
        data = [
            i for i in data
            if search.lower() in i["name"].lower()
        ]

    total = len(data)

    # -------------------- PAGINATION --------------------
    start = (page - 1) * limit
    end = start + limit

    return {
        "total": total,
        "page": page,
        "limit": limit,
        "data": data[start:end]
    }