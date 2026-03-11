# URL Shortener API

A backend service that converts long URLs into short, shareable links.

## Features

- Generate unique short URLs
- Redirect short links to original URLs
- REST API built with FastAPI
- PostgreSQL database with SQLAlchemy ORM

## Tech Stack

- FastAPI
- PostgreSQL
- SQLAlchemy
- Python

## API Endpoints

POST /shorten  
GET /{code}

## Run Locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```
