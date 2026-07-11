# 🛡️ TripNest Backend: Enterprise Security Vault & API

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Prisma](https://img.shields.io/badge/Prisma_ORM-5.17-2D3748?style=for-the-badge&logo=prisma&logoColor=white)
![Security](https://img.shields.io/badge/Security-Zero_Trust-red?style=for-the-badge&logo=security-scorecard&logoColor=white)

> **Powered by DecodeLabs Industrial Training Kit (Batch 2026)** > *Moving beyond "it works" basic logins to enterprise-grade Application Security and Zero Trust Architecture.*

---

## 📌 About the Project
**TripNest Backend** is a robust, highly structured REST API designed to power a modern travel planning application. Built with **FastAPI** and **PostgreSQL**, this backend serves as the single source of truth for user accounts, authentication lifecycles, and future itinerary management.

This project was developed with an **Architect Mindset**:
> *The database was stolen, the network was sniffed, and an attacker tried to bypass the UI—but the system remains completely secure.*

Rather than relying on outdated session cookies or plain-text storage, TripNest implements **stateless authentication** using cryptographic proofs, memory-hard password hashing, and custom middleware gatekeepers to defend the API perimeter.

---

## 🏗️ System Architecture & Tech Stack

| Component | Technology | Architectural Purpose |
| :--- | :--- | :--- |
| **Web Framework** | FastAPI (Python) | High-performance, asynchronous REST API with automatic OpenAPI documentation. |
| **Relational Database** | PostgreSQL | ACID-compliant, highly concurrent data storage for permanent state. |
| **ORM & Migrations** | Prisma Client Python | Type-safe SQL translation layer preventing SQL injection and managing schema sync. |
| **Password Hashing** | Argon2id | OWASP-recommended memory-hard algorithmic defense against GPU brute-force attacks. |
| **Stateless Auth** | JSON Web Tokens (RFC 7519) | Compact, URL-safe cryptographic wristbands (HMAC-SHA256) for instant verification. |
| **API Gatekeeper** | HTTPBearer Middleware | Mandatory security checkpoint intercepting and validating tokens on protected routes. |

---

## 🔒 The 3 Pillars of Security (How It Works)

[User Request] ──> 1. The Front Door (Argon2id Hash) ──> [PostgreSQL Vault]
│
[Protected API] <── 3. The Bouncer (Middleware Check) <── 2. The VIP Wristband (JWT)
