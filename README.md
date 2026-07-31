# 📝 Blog API

A secure and scalable RESTful Blog API built with **FastAPI**, **PostgreSQL**, and **SQLAlchemy**. This project provides user authentication, blog management, search functionality, pagination, and secure authorization using JWT.

---

# 🚀 Features

- Secure Login with JWT Authentication
- Automated API Route Protection via FastAPI Dependencies
- Create Blog Posts (Protected)
- Read All Blogs with Server-Side Pagination
- Case-Insensitive Filtering/Search
- Read Single Blog
- Update Blog (Protected)
- Delete Blog (Protected)
- PostgreSQL Database Integration
- SQLAlchemy ORM Data Modeling
- Environment Variables (.env) Support
- RESTful API Design

---

# 🛠 Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic v2
- JWT Authentication
- Uvicorn

---

# 📂 Project Structure

```text
blog_api/
│
├── main.py          # Application entry point & route controllers
├── database.py      # Database connection & session configuration
├── models.py        # SQLAlchemy database models
├── schemas.py       # Pydantic data validation schemas
├── auth.py          # JWT token generation & verification logic
├── config.py        # Environment configuration
├── requirements.txt # Project dependencies
├── README.md        # Project documentation
└── .gitignore       # Git ignore file
```

---

# 🔐 Authentication

The API uses JSON Web Tokens (JWT) for stateless session security. 

Protected endpoints require the token passed via the HTTP authorization header:
```text
Authorization: Bearer <your_access_token>
```

---

# 📌 API Endpoints

## Authentication

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/login` | Authenticate credentials and receive JWT Bearer Token |

## Blog Management

| Method | Endpoint | Auth Required | Description |
|---------|----------|:---:|-------------|
| GET | `/` | No | Health check / home route |
| GET | `/blogs` | **Yes** | Get all blogs (Supports search & pagination) |
| POST | `/blogs` | **Yes** | Create a new blog post |
| GET | `/blogs/{id}` | No | Get details of a single blog |
| PUT | `/blogs/{id}` | **Yes** | Update an existing blog |
| DELETE | `/blogs/{id}` | **Yes** | Delete a blog |

---

## 🔍 Search & Pagination Query Parameters

### Case-Insensitive Search
Filter articles dynamically by matching keywords inside titles.
```text
GET /blogs?search=fastapi
```

### Server-Side Pagination
Control payload sizes using `page` numbers and explicit item `limit` configurations.
```text
GET /blogs?page=1&limit=5
```

---

# 📄 Example JSON Responses

### Successful Pagination Payload (`GET /blogs`)
```json
{
    "page": 1,
    "limit": 5,
    "total": 1,
    "data": [
        {
            "id": 1,
            "title": "FastAPI Authentication",
            "content": "JWT authentication using OAuth2 dependencies..."
        }
    ]
}
```

---

# ⚙️ Installation

1. Clone the repository:
```bash
git clone https://github.com
cd blog-api
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the environment:
* **Windows:** `venv\Scripts\activate`
* **Linux / macOS:** `source venv/bin/activate`

4. Install dependencies:
```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file in the root directory:
```env
DATABASE_URL=postgresql://user:password@localhost:5432/blog_db
SECRET_KEY=your_super_secret_jwt_signing_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

# ▶️ Run the Server

Start the local development environment server using Uvicorn:
```bash
uvicorn main:app --reload
```

### Interactive API Sandboxes
* **Swagger UI:** [http://127.0.0](http://127.0.0)
* **ReDoc:** [http://127.0.0](http://127.0.0)

---

# 📈 Future Improvements

- Fully implemented User Registration (`/register`) mapping to an `owner_id` relational foreign key.
- Nested database schemas for Blog Comments and Categories.
- Multi-user access tiers (Admin vs. Author content modification rights).
- Containerization with Docker & Docker Compose.

---

# 👨‍💻 Author

**Muhammad Shehzad**  
Software Engineering Student | Backend Developer  
FastAPI | PostgreSQL | SQLAlchemy
