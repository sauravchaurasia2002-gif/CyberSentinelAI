
# CyberSentinel AI
### Autonomous Cybersecurity Threat Detection & Incident Response Platform

CyberSentinel AI is a hybrid cybersecurity platform that combines rule-based threat detection, machine learning anomaly detection, and an AI-powered security assistant to help security teams identify, investigate, and manage security threats.

## Key Features

- **User Authentication:** Secure login using JWT authentication.
- **Role-Based Access Control:** Admin, Security Analyst, and Viewer roles.
- **Rule-Based Detection:** Detects brute force attacks, privilege escalation, and suspicious login activity.
- **Machine Learning Detection:** Uses Isolation Forest to identify anomalous security events.
- **Incident Management:** Creates, tracks, and manages security incidents.
- **AI Security Assistant:** Uses OpenAI to explain threats and assist with investigations.
- **Retrieval-Augmented Generation (RAG):** Retrieves cybersecurity knowledge from a ChromaDB vector database.
- **Interactive Dashboard:** Streamlit-based interface for security monitoring.
- **REST API:** FastAPI backend with interactive API documentation.
- **Docker Support:** Containerized backend and frontend services.


## Application Screenshots

### 1. Security Dashboard
![CyberSentinel AI Dashboard](screenshots/01_dashboard.png)

### 2. Security Event Management
![Security Event Management](screenshots/02_security_events.png)

### 3. Incident Management
![Incident Management](screenshots/03_incidents.png)

### 4. AI Security Assistant
![AI Security Assistant](screenshots/04_ai_assistant.png)


## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | Streamlit |
| Database | MySQL |
| Authentication | JWT, Argon2 |
| Machine Learning | Scikit-learn, Isolation Forest |
| Generative AI | OpenAI API |
| RAG | ChromaDB |
| API Communication | REST API |
| Containerization | Docker, Docker Compose |
| Development Environment | PyCharm, Windows, WSL Ubuntu |

## Architecture


## System Architecture

CyberSentinel AI follows a hybrid architecture combining traditional cybersecurity detection, machine learning, and Generative AI.

```mermaid
flowchart TD
    A["Security Team"] --> B["Streamlit Frontend"]
    B --> C["FastAPI Backend"]

    C --> D["JWT Authentication & RBAC"]
    C --> E[("MySQL Database")]
    C --> F["Rule-Based Detection"]
    C --> G["ML Detection API"]

    G --> H["Isolation Forest Model"]

    C --> I["AI Security Assistant"]

    I --> J["OpenAI API"]
    I --> K["RAG API"]

    K --> L[("ChromaDB Vector Database")]

    F --> M["Security Events & Incidents"]
    G --> M
    M --> E

    I --> N["Threat Explanation & Investigation"]
    N --> B
```

### Architecture Components

| Component | Responsibility |
|---|---|
| Streamlit | User interface and security dashboard |
| FastAPI | Backend APIs and business logic |
| MySQL | Stores users, security events, and incidents |
| JWT & RBAC | Authentication and role-based authorization |
| Rule Engine | Detects known suspicious activity |
| Isolation Forest | Detects anomalous security events |
| OpenAI | Generates security explanations |
| ChromaDB | Stores and retrieves cybersecurity knowledge |
| RAG API | Provides relevant knowledge to the AI assistant |

```

## Detection Workflow

1. Security events enter the backend.
2. Rule-based detection checks for known attack patterns.
3. The ML service identifies anomalous activity.
4. Detected threats can be recorded as incidents.
5. Security analysts investigate incidents using the AI assistant.
6. The assistant uses OpenAI and RAG knowledge to explain threats and recommend response steps.


## Project Structure

```text
CyberSentinelAI/
├── backend/
│   └── app/
│       ├── agents/
│       ├── api/
│       ├── database/
│       ├── detection/
│       ├── models/
│       ├── rag/
│       ├── schemas/
│       ├── security/
│       └── services/
├── data/
│   └── sample_logs/
├── frontend/
│   └── app.py
├── scripts/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Prerequisites

- Python 3.11 or later
- MySQL 8.0 or later
- Docker Desktop
- Ubuntu on WSL2 for the ML and RAG services
- OpenAI API key

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/CyberSentinelAI.git
cd CyberSentinelAI
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create your local `.env` file using `.env.example` as a reference.

Configure the following values:

- DATABASE_URL
- DOCKER_DATABASE_URL
- OPENAI_API_KEY
- OPENAI_MODEL
- JWT_SECRET_KEY
- ML_API_URL
- RAG_API_URL

Never upload your actual `.env` file or API keys to GitHub.

### 5. Configure MySQL

Create the database and configure the MySQL connection in `.env`.

Run the database initialization scripts:

```powershell
python scripts/create_tables.py
```

If required, create the initial administrator account:

```powershell
python scripts/create_initial_admin.py
```

## Running the Application Locally

Start the FastAPI backend:

```powershell
python -m uvicorn backend.app.main:app --reload --port 8000
```

Start the Streamlit frontend in another terminal:

```powershell
python -m streamlit run frontend/app.py --server.port 8502
```

Open:

- Frontend: http://localhost:8502
- Backend API: http://localhost:8000
- Swagger documentation: http://localhost:8000/docs

## Machine Learning and RAG Services

The ML API, ChromaDB, and RAG API run separately in the WSL Ubuntu environment.

Start the services using the instructions for the supporting `CyberSentinelAI-ML` project.

Default service endpoints:

| Service | URL |
|---|---|
| ML API | http://localhost:8001 |
| ChromaDB | http://localhost:8002 |
| RAG API | http://localhost:8003 |

These services must be running for the corresponding ML and RAG features to work.

## Running with Docker

Make sure Docker Desktop is running and your `.env` contains a valid `DOCKER_DATABASE_URL`.

Build and start the containers:

```powershell
docker compose up -d --build
```

Check container status:

```powershell
docker compose ps
```

Open:

- Docker frontend: http://localhost:8503
- Docker backend API: http://localhost:8004
- Docker Swagger documentation: http://localhost:8004/docs

The Docker configuration connects to the MySQL and supporting AI services running outside the application containers.

View logs:

```powershell
docker compose logs -f
```

Stop containers:

```powershell
docker compose down
```

## Security

- Passwords are hashed using Argon2.
- JWT authentication protects API endpoints.
- Role-based permissions restrict access to protected functionality.
- Environment variables are used for sensitive configuration.
- API keys and secrets must never be committed to version control.

## Future Enhancements

- Advanced threat intelligence integration.
- Automated incident response workflows.
- Email and real-time security alerts.
- Kubernetes deployment.
- Advanced security analytics and reporting.

## Project Status

Core backend, authentication, rule-based detection, ML anomaly detection, incident management, AI assistant, RAG integration, and Docker deployment have been implemented and tested.

## Author

Developed as an AI and cybersecurity project demonstrating Python, machine learning, Generative AI, RAG, FastAPI, MySQL, and Docker.
