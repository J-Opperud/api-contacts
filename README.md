Contacts API
## Overview

A simple FastAPI application for managing contacts with Pydantic validation.

## Features

    Create contacts with validated input
    List all contacts
    Filter contacts by category
    Retrieve a contact by ID
    Partially update contacts
    Validation with Pydantic and custom email validation
    Swagger UI for interactive API testing
    In-memory data storage

## Contact Fields

    first_name — required, 1–50 characters
    last_name — required, 1–50 characters
    email — required, must contain @
    phone — optional, 10–15 characters
    category — personal, work, or family

## Endpoints
    Method	Endpoint	Description
    POST	/contacts	Create a contact
    GET	/contacts	List contacts
    GET	/contacts?category=work	Filter by category
    GET	/contacts/{id}	Get a contact
    PATCH	/contacts/{id}	Update a contact
    Run Locally

## Run

uvicorn app.main:app --reload

Open Swagger UI:

http://127.0.0.1:8000/docs

## Tech Stack

    Python
    FastAPI
    Pydantic
    Uvicorn

    Note: This project uses in-memory storage for learning purposes. Data is reset when the server restarts.
