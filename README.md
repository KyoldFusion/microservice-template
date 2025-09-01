# Microservice Template

This repository demonstrates how to build a microservice-based application step by step.  
The goal is to showcase the architecture, structure, and best practices for designing microservices that communicate through a common gateway while remaining isolated in their own domains.

Each service will have its own database, models, routers, and configurations—but they will work together as part of a distributed system.

This eventually can serve as a starter template for development purposes to remove the setup time for developing apps.
---

## 📌 Features

- **Service isolation** — Each service owns its logic and data.
- **Authentication & Authorization** — JWT-based token verification.
- **Scalable structure** — Easy to add new services as the application grows.
- **Container-ready** — Services are designed to be deployed in pods/containers.
- **Database integration** — PostgreSQL with SQLAlchemy ORM.

---

## 🧰 Tech Stack

### Core Languages & Frameworks
- **Python 3.11+**
- **FastAPI** — high-performance API framework
- **Uvicorn** — ASGI server for running FastAPI apps

### Database & ORM
- **PostgreSQL** — relational database (per-service DB ownership)
- **SQLAlchemy** — ORM for defining models and mapping to DB tables
- **Alembic** — database migrations (schema versioning)

### Authentication & Security
- **PyJWT** — JSON Web Token (JWT) encoding/decoding
- **Passlib** — password hashing utilities
- **Python Decouple** — environment variable management (for secrets/configs)

### Testing
- **Pytest** — testing framework
- **HTTPX** — testing HTTP endpoints (FastAPI compatibility)

### Packaging & Dependency Management
- **pyproject.toml** (PEP 621) — dependency management & packaging
- **Pydantic** — data validation and serialization for request/response models

### Containerization & Deployment
- **Docker** — containerization of services
- **Kubernetes** (planned) — orchestration of microservices (WIP)
- **API Gateway / Reverse Proxy** (Traefik)

### Future Candididate Additions
- **Celery / Redis** — background tasks & async job queues
- **Prometheus + Grafana** — monitoring & metrics
- **GitHub Actions** — CI/CD pipelines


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

### **Phase 3: Application Service (app-svc)**
- Added `app-svc/` as a working example service that connects to the application endpoints.
- This service demonstrates how a microservice can:
  - Consume JWTs issued by `auth-svc`
  - Verify the user exists before serving a response
  - Interact with its own database (if required)
- ⚠️ **Note**: At this stage, the only security in place is JWT verification.  
  Fine-grained authorization, role-based access, and other security measures will be added in future phases.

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
