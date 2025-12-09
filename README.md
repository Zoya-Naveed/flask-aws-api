# Flask AWS API

A **RESTful backend service** built with **Python and Flask**, containerized with **Docker**, and integrated with **CI/CD pipelines via GitHub Actions**. This project demonstrates a production-ready backend workflow including unit testing, containerization, and automated builds.

---

## Project Overview

This project provides a simple API with endpoints to manage items, supporting **GET** and **POST** requests. The service is designed with maintainable code, following the Flask factory pattern, and includes automated unit tests to validate core functionality.

**Key Features:**

- RESTful API built with Python Flask  
- Containerized using Docker for consistent environments  
- Unit tests with `pytest` to validate functionality  
- CI/CD workflows using GitHub Actions for automated tests and builds  
- Ready for deployment to **AWS ECS Fargate** or any containerized platform  

---

## API Endpoints

| Endpoint           | Method | Description                  |
|------------------|--------|------------------------------|
| `/health`          | GET    | Check service health         |
| `/items`           | GET    | List all items               |
| `/items/<id>`      | GET    | Retrieve a single item       |
| `/items`           | POST   | Create a new item            |

**Example request:**

```bash
curl -X POST http://localhost:5000/items \
     -H "Content-Type: application/json" \
     -d '{"name": "Gamma", "value": 300}'
