# Microservice Template

This repository demonstrates how to build a microservice-based application step by step.  
The goal is to showcase the architecture, structure, and best practices for designing microservices that communicate through a common gateway while remaining isolated in their own domains.

Each service will have its own database, models, routers, and configurations—but they will work together as part of a distributed system.

---

## 📌 Features

- **Service isolation** — Each service owns its logic and data.
- **Authentication & Authorization** — JWT-based token verification.
- **Scalable structure** — Easy to add new services as the application grows.
- **Container-ready** — Services are designed to be deployed in pods/containers.
- **Database integration** — PostgreSQL with SQLAlchemy ORM.

---

## 🧰 Tech Stack

- Python 3.11+

- FastAPI (for service APIs)

- SQLAlchemy & Alembic (database + migrations)

- PostgreSQL (per-service database)

- JWT (PyJWT) (auth & tokens)

- Docker/Kubernetes (container orchestration)

# 🚀 Phases of Development
## Phase 1: Common Service
- Create a common/ folder for shared modules.
- Implement jwt_verify in auth.py to validate JWT tokens.
- Use __init__.py with __all__ for clean imports.
- Define service requirements with pyproject.toml.

## Phase 2: Authentication Service
- Build the auth-svc/ for login, registration, and token issuance.
- Users receive a UUID and JWT token after registration.
- Create database models and schemas with SQLAlchemy ORM + Pydantic.
- Implement routers for user endpoints.
- Add security.py for token handling.
- Configure database connection in config.py with SessionLocal and Base.

## ⚙️ Project Setup

Clone the repository:

```bash
git clone https://github.com/KyoldFusion/microservice-template.git
cd microservice-template
```

## 📖 Learning Goals

This template is educational and aims to:

Break down the concept of microservices into practical steps.

Show how to separate concerns across services.

Teach JWT authentication and service-to-service communication.

Provide a foundation for scalable cloud deployments.

# 🤝 Contributing

Contributions are welcome! Please open issues or submit pull requests to improve this template.
