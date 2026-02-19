# Indonesia Region Search API

A Flask REST API to search Indonesian provinces, cities, districts, subdistricts, and postal codes.

## Requirements
- Python 3.9+
- PostgreSQL (running via Docker)

## Setup

```bash
# 1. Clone the repo and enter the directory
cd flask-api

# 2. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python app.py
```

The API will run at `http://localhost:5000`

---

## Authentication

### Get Token
```
POST /login
Content-Type: application/json

{
  "username": "admin",
  "password": "password123"
}
```

**Response:**
```json
{
  "access_token": "<your_token>",
  "token_type": "bearer",
  "expires_in": 600
}
```

Token is valid for **10 minutes**.

---

## Search Endpoint

```
GET /search/?q=<keyword>&page=<page_number>
Authorization: Bearer <your_token>
```

### Parameters
| Param | Type   | Required | Description                          |
|-------|--------|----------|--------------------------------------|
| q     | string | Yes      | Search keyword (name or postal code) |
| page  | int    | No       | Page number (default: 1)             |

### Example Request
```bash
curl -X GET "http://localhost:5000/search/?q=tangerang&page=1" \
  -H "Authorization: Bearer <your_token>"
```

### Example Response
```json
{
  "query": "tangerang",
  "page": 1,
  "page_size": 25,
  "total_results": 312,
  "total_pages": 13,
  "data": [
    {
      "id": 1,
      "province": "BANTEN",
      "city": "KOTA TANGERANG",
      "district": "CILEDUG",
      "subdistrict": "PARUNG SERAB",
      "postcode": 15153
    },
    ...
  ]
}
```

---

## Project Structure
```
flask-api/
├── app.py            # App factory & entry point
├── extensions.py     # SQLAlchemy instance
├── models.py         # Database models
├── middleware.py     # JWT auth decorator
├── requirements.txt
└── routes/
    ├── auth.py       # POST /login
    └── search.py     # GET /search/
```
