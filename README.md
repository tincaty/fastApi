# FastAPI User & Product API

<p align="center">
  <img src="fastapi.png" width="700" alt="FastAPI User & Product API">
</p>

A simple **FastAPI** project demonstrating how to create **Pydantic models**, define API endpoints, and handle structured request data.

This project is designed as a beginner-friendly introduction to building APIs with **FastAPI** and **Pydantic**.

## Features

* Create a **User** data model using Pydantic.
* Create a **Product** data model using Pydantic.
* Create a basic FastAPI application.
* Create a `GET` endpoint.
* Create a `POST` endpoint for handling product-related data.
* Automatic request validation using Pydantic.

## Project Structure

```text
fastApi/
│
├── main.py
├── model.py
├── myfastapienv/
└── README.md
```

## Models

### User

The `User` model contains:

```python
class User(BaseModel):
    id: int
    profile: str
    username: str
    password: str
```

### Product

The `Product` model contains:

```python
class Product(BaseModel):
    id: int
    name: str
    decription: str
    img: str
```

> Note: `decription` appears to be a spelling mistake. The conventional spelling is `description`.

## FastAPI Application

The application is created using:

```python
from fastapi import FastAPI
from model import User, Product

app = FastAPI()
```

### Home Endpoint

```http
GET /
```

Response:

```json
{
  "Welcome to my fastapi"
}
```

### Create Product Endpoint

```http
POST /create/product
```

The current endpoint accepts a `User` object:

```python
@app.post("/create/product")
def createProduct(user: User):
    return user
```

Example request:

```json
{
  "id": 1,
  "profile": "Developer",
  "username": "toma",
  "password": "123456"
}
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

Create a virtual environment:

```bash
python -m venv myfastapienv
```

Activate it on Linux:

```bash
source myfastapienv/bin/activate
```

Install the required packages:

```bash
pip install fastapi uvicorn
```

## Running the Application

Start the FastAPI development server:

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically generates interactive API documentation.

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

## Technologies Used

* **Python**
* **FastAPI**
* **Pydantic**
* **Uvicorn**

## Learning Goals

This project helps beginners understand:

* FastAPI application setup
* Pydantic `BaseModel`
* Data validation
* GET requests
* POST requests
* API routes
* Automatic API documentation

## Future Improvements

The project can later be expanded with:

* Database integration
* User authentication
* Password hashing
* CRUD operations
* Product management
* JWT authentication
* Database relationships
* Error handling
* API testing

## Author

**Toma Nyange**

This project was created as part of my journey learning **Python, FastAPI, REST APIs, and backend development**.
