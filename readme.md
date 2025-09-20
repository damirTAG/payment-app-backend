# Simple Payment App (backend)

### Simple realisation of a payment system with backend (FastAPI), integrated with Stripe.

---

## Overview

This project is a minimal implementation of a payment application with authentication, database persistence, can be implemented as a micro-service.

---

## On server side:

Built with **FastAPI** and **PostgreSQL**, using **SQLAlchemy** as ORM and **Alembic** for database migrations.

-   **Authentication**: JWT-based (secure login / token refresh)
-   **Database**: PostgreSQL
-   **ORM**: SQLAlchemy
-   **Migrations**: Alembic
-   **Payments**: Stripe integration (checkout sessions, webhooks)
-   **API**: REST endpoints built with FastAPI

## On client side:

👉 [payment-app](https://github.com/damirTAG/payment-app)
