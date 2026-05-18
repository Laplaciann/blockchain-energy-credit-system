# ⚡ Blockchain Energy Credit System

## Renewable Energy Tokenization & Sustainability Analytics Platform

A full-stack renewable energy accounting and tokenization platform designed to simulate a transparent green-energy ecosystem using FastAPI, PostgreSQL, Streamlit, Docker, and blockchain-inspired ledger concepts.

---

# 📌 Project Overview

The Blockchain Energy Credit System is a sustainability-focused engineering platform where renewable energy generation is converted into tokenized digital energy credits.

The platform simulates how modern renewable energy marketplaces and ESG accounting systems may internally manage:

* renewable energy generation
* sustainability accounting
* carbon offset tracking
* tokenized renewable energy credits
* blockchain-inspired transaction ledgers
* analytics dashboards
* transparent energy accounting

Rather than building a cryptocurrency application, the project focuses on understanding how blockchain concepts such as transparency, immutable ledgers, tokenization, and transaction traceability can improve renewable energy ecosystems.

The project was developed as a flagship internship-ready engineering platform relevant to energy-tech, sustainability analytics, and infrastructure engineering roles.

---

# 🚀 Core Features

## Renewable Energy Producer Management

Renewable energy producers can register into the system with:

* renewable energy source
* production capacity
* verification state
* location metadata

---

## Renewable Energy Accounting

The platform stores renewable energy generation records containing:

* generated energy (kWh)
* timestamps
* verification status
* estimated carbon offsets

This simulates renewable sustainability accounting systems used in ESG reporting platforms.

---

## Tokenized Renewable Energy Credits

Verified renewable generation can mint digital energy credits.

Example:

```text
5000 kWh Renewable Energy Generated
                ↓
5000 Energy Tokens Minted
```

The token lifecycle includes:

```text
Energy Generated
      ↓
Token Minted
      ↓
Token Transferred
      ↓
Token Retired
```

---

## Blockchain-Inspired Ledger

The system maintains a transparent transaction ledger inspired by blockchain principles.

Every token transfer records:

* sender
* receiver
* amount
* transaction timestamps
* unique transaction hashes

The goal was to model blockchain-style traceability using relational systems and backend business logic.

---

## Smart Contract Simulation

The platform implements smart-contract-style business rules using Python service layers.

Validation rules include:

* only verified generation can mint tokens
* token quantity cannot exceed generated energy
* retired tokens cannot be transferred

This demonstrates programmable business logic similar to blockchain smart contracts.

---

## Sustainability Analytics Dashboard

The Streamlit dashboard provides:

* renewable energy KPIs
* carbon offset analytics
* renewable energy generation trends
* renewable energy source distribution
* token lifecycle analytics
* producer leaderboards
* sustainability metrics

Interactive Plotly visualizations transform backend data into executive-style sustainability analytics.

---

# 🏗️ System Architecture

```text
                ┌──────────────────────┐
                │  Streamlit Dashboard │
                │ Sustainability UI    │
                └──────────┬───────────┘
                           │
                           ▼
                ┌──────────────────────┐
                │    FastAPI Backend   │
                │ API + Business Logic │
                └──────────┬───────────┘
                           │
                           ▼
                ┌──────────────────────┐
                │     PostgreSQL DB    │
                │ Renewable Ledger     │
                └──────────────────────┘
```

---

# 🛠️ Tech Stack

| Layer                  | Technology              |
| ---------------------- | ----------------------- |
| Backend                | FastAPI                 |
| Database               | PostgreSQL              |
| ORM                    | SQLAlchemy              |
| Dashboard              | Streamlit               |
| Analytics              | Plotly + Pandas         |
| Containerization       | Docker + Docker Compose |
| Data Simulation        | Faker                   |
| Environment Management | uv                      |
| API Documentation      | Swagger/OpenAPI         |

---

# 📂 Project Structure

```text
blockchain-energy-credit-system/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── db/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── scripts/
│   │   └── seed_data.py
│   │
│   ├── Dockerfile
│   ├── requirements.txt
│   └── .env
│
├── dashboard/
│   ├── app.py
│   ├── Dockerfile
│   ├── requirements.txt
│   └── .env
│
├── docker-compose.yml
├── README.md
└── docs/
```

---

# 🗄️ Database Design

The database schema models a renewable energy ecosystem using relational entities.

Core entities include:

* users
* renewable producers
* energy generation records
* energy tokens
* token transactions

Relationships were modeled using PostgreSQL foreign keys and SQLAlchemy ORM relationships.

---

# 📊 Dashboard Analytics

The dashboard aggregates renewable energy data into sustainability insights.

Key analytics include:

* daily renewable energy generation
* carbon offset trends
* token lifecycle distribution
* renewable energy source mix
* top renewable producers
* sustainability KPIs

One important analytics-engineering lesson learned during development was that dashboards should communicate insights rather than expose raw database records.

---

# 🧪 Synthetic Ecosystem Simulation

The project includes a synthetic data generator using Faker.

The seeding engine generates:

* renewable producers
* energy generation histories
* token activity
* transaction histories

This creates realistic datasets for analytics dashboards and testing.

---

# 🐳 Dockerized Infrastructure

The platform is fully containerized using Docker Compose.

Services include:

* PostgreSQL container
* FastAPI backend container
* Streamlit dashboard container

Docker Compose orchestrates:

* networking
* startup order
* persistent storage
* service communication

---

# ⚠️ Important DevOps Learning

## Docker Database Isolation

One important engineering lesson encountered during development involved Docker container isolation.

The PostgreSQL database running inside Docker is completely separate from the local Fedora PostgreSQL installation.

As a result, the dashboard initially appeared blank after container deployment because the Docker PostgreSQL container had no seeded data.

The issue was resolved by manually entering the backend container and seeding the Docker database.

### Commands Used

```bash
docker exec -it blockchain-energy-credit-system-backend-1 bash
python -m scripts.seed_data
```

This became an important real-world lesson in:

* isolated infrastructure environments
* containerized databases
* persistent Docker volumes
* multi-service orchestration

---

# ⚙️ Local Development Setup

## Clone Repository

```bash
git clone <your-repo-url>
cd blockchain-energy-credit-system
```

---

## Backend Setup

```bash
cd backend
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
```

---

## Dashboard Setup

```bash
cd dashboard
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
```

---

# 🐳 Docker Deployment

## Build Containers

```bash
docker compose build
```

---

## Start Platform

```bash
docker compose up
```

---

## Access URLs

| Service              | URL                                                      |
| -------------------- | -------------------------------------------------------- |
| FastAPI Swagger Docs | [http://localhost:8000/docs](http://localhost:8000/docs) |
| Streamlit Dashboard  | [http://localhost:8501](http://localhost:8501)           |

---
<!-- 
# 📸 Suggested Screenshots

Add screenshots for:

* dashboard homepage
* renewable energy trends
* token lifecycle analytics
* Docker containers running
* FastAPI Swagger documentation

These significantly improve recruiter perception and project presentation.

--- -->

# 📚 Key Engineering Concepts Learned

This project involved learning and implementing:

* REST API engineering
* relational database design
* SQLAlchemy ORM systems
* renewable energy accounting
* blockchain-inspired architectures
* token lifecycle systems
* smart-contract simulation
* sustainability analytics
* dashboard aggregation design
* Docker networking
* container isolation
* infrastructure orchestration
* multi-service deployment
* backend debugging
* production-style project organization

The project evolved from a backend API exercise into a complete interdisciplinary engineering platform.

---

# 💼 Resume Impact

This project demonstrates:

* backend engineering
* sustainability technology understanding
* infrastructure engineering
* blockchain-inspired system design
* full-stack integration
* analytics engineering
* Dockerized deployment
* production-oriented architecture

---

# 🧠 Future Improvements

Potential future upgrades include:

* JWT authentication
* Web3 wallet integration
* Solidity smart contracts
* Kubernetes deployment
* AI-based energy forecasting
* ESG reporting engine
* smart-grid simulation
* renewable energy trading marketplace

---

# 📄 Final Report

A complete engineering report documenting the entire project journey, architectural decisions, infrastructure debugging, sustainability concepts, and deployment learnings is included in:

```text
docs/Blockchain_Energy_Credit_System_Final_Report.pdf
```

---

# 👨‍💻 Author

Developed as a flagship renewable-energy and sustainability engineering project focused on backend systems, analytics engineering, blockchain-inspired architectures, and infrastructure orchestration.
