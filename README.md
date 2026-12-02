
# Module 13 - JWT Authentication and Playwright E2E Testing

## Overview

This project builds upon Module 12 by implementing JWT-based authentication, registration and login pages, client-side validation, and automated end-to-end testing.

## Features

- User registration and login
- Secure password hashing using Argon2
- JWT generation and verification
- Client-side form validation
- JWT storage using localStorage
- Authenticated user endpoint
- PostgreSQL database integration
- Calculation BREAD endpoints
- Unit, integration, and Playwright E2E testing
- Automated CI/CD with GitHub Actions
- Docker image security scanning using Trivy
- Automated Docker Hub deployment

## Setup

Clone the repository:

    git clone https://github.com/fzheng04/assignment13.git
    cd assignment13

Generate a JWT secret:

    export JWT_SECRET_KEY=$(python3 -c "import secrets; print(secrets.token_hex(32))")

Build and start the application:

    docker compose up -d --build

## Application Pages

- Homepage: http://localhost:8000
- Registration: http://localhost:8000/register
- Login: http://localhost:8000/login
- API Documentation: http://localhost:8000/docs

## Authentication Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /register | Register a new user |
| POST | /login | Authenticate and return JWT |
| GET | /me | Retrieve authenticated user |

## Testing

Run unit tests:

    docker compose exec web python -m pytest tests/unit/ -v -o addopts=""

Run integration tests:

    docker compose exec web python -m pytest tests/integration/ -v -o addopts=""

Run Playwright E2E tests:

    docker compose run --rm --user root web sh -c "python -m playwright install --with-deps chromium && python -m app.init_db && python -m pytest tests/e2e/ -v -o addopts=''"

## Playwright Test Scenarios

- Successful registration
- Successful login and JWT storage
- Registration with an invalid password
- Login with incorrect credentials
- Existing calculator functionality

## CI/CD Pipeline

GitHub Actions automatically performs:

1. Unit testing
2. Integration testing
3. Playwright E2E testing
4. Docker image building
5. Trivy security scanning
6. Docker Hub deployment

## Docker Hub

https://hub.docker.com/r/fzheng04/601_module13

Pull the image:

    docker pull fzheng04/601_module13:latest
