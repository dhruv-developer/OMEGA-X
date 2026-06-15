# OMEGA-X: Operational Malware Explainability and Generative Fraud Intelligence Platform

> **From APKs to Actionable Fraud Intelligence**  
> *Autonomous Multi-Agent Analysis, Behavioral Geometry, and Financial Risk Forecasting for Modern Digital Banking Ecosystems.*

---

## 🌌 Overview

**OMEGA-X** is an AI-powered, autonomous fraud intelligence platform designed to identify, analyze, simulate, and forecast the threat profiles of fraudulent Android applications (APKs) targeting digital banking infrastructure. 

Unlike traditional mobile antivirus or signature-based detection systems that merely classify files as "benign" or "malicious," OMEGA-X answers the critical business questions that security teams and risk officers face:
*   **What is the attacker's ultimate objective?** (e.g., OTP interception, credential harvesting, UPI diversion, social engineering).
*   **How does the application execute the attack?** (e.g., overlay screens, accessibility abuse, SMS reading, clipboard tracking).
*   **Does it belong to an active, wider threat campaign?**
*   **What is the expected financial loss and business impact?**
*   **What operational mitigation steps must the bank take immediately?**

By fusing static extraction, instrumented sandboxing, Neo4j graph schemas, Qdrant vector similarity search, and a cooperative multi-agent LLM framework, OMEGA-X transforms raw binaries into production-ready intelligence reports.

---

## 📐 System Architecture & Data Flow

OMEGA-X operates as a decoupled, multi-layered system designed for scalability, zero-trust isolation, and explainable AI insights.

```mermaid
graph TD
    %% Input
    A[Fraudulent APK Submission] --> B[API Gateway / FastAPI]

    %% Analysis Pipelines
    B --> C[Static Intelligence Pipeline]
    B --> D[Dynamic Sandbox Execution]

    %% Feature Processing
    C -->|Manifests, APIs, URLs| E[Feature Extraction]
    D -->|Frida Hooks, SMS logs| E

    %% Graph and DNA Engines
    E -->|Entity Relationships| F[(Neo4j Behavior Graph)]
    E -->|Artifact Fingerprinting| G[Fraud DNA Generator]

    %% Geometry & Manifold Search
    F -->|GNN Embeddings| H[Behavioral Geometry Engine]
    H -->|Vector Search| I[(Qdrant Vector Database)]
    I -->|Manifold Projection| J[Campaign Attribution Engine]

    %% Simulation & Risk Forecasting
    D -->|Runtime Event Logs| K[Banking Fraud Simulator]
    K -->|Attack Success Rates| L[Financial Risk Forecasting Engine]

    %% Multi-Agent AI Layer
    E & F & G & K & L --> M[Coordinator Agent]
    M --> N{Multi-Agent AI Analysis System}
    N --> N1[Static Analysis Expert]
    N --> N2[Dynamic Analysis Expert]
    N --> N3[Reverse Engineering Expert]
    N --> N4[Threat Intelligence Expert]
    N --> N5[Fraud Analyst]

    %% Output & Dashboard
    N5 -->|Consolidated Insights| O[Executive & Tech Reporter]
    O --> P[(MongoDB Storage)]
    P --> Q[Next.js Threat Intelligence Dashboard]
```

---

## ⚡ Core Engines & Innovations

### 1. Fraud Intent Intelligence Engine
Instead of basic malware classifications, OMEGA-X identifies high-level adversary objectives. It classifies malicious APK actions into distinct threat intents:
*   **OTP Harvesting:** Intercepting SMS messages containing transaction OTPs.
*   **Credential Theft:** Capturing mobile banking logins via input sniffing.
*   **UPI Manipulation:** Hooking payment intents to alter transaction recipients.
*   **Remote Device Control:** Initiating actions via accessibility service abuse.

### 2. Behavioral Geometry Engine (Zero-Day Detection)
Traditional signature lists fail against obfuscated code. OMEGA-X represents every APK as a coordinate on a **Behavioral Manifold**:
$$\mathcal{M} = f(\text{Permissions}, \text{APIs}, \text{Runtime Events}, \text{Network Indicators})$$
*   Uses **Graph Neural Networks (GNNs)** to generate behavioral graph embeddings.
*   Projects samples into **Qdrant Vector Database** to perform Nearest Neighbor Search.
*   Identifies new, unknown variants (Zero-Day Malware) by calculating behavioral distances to existing families.

### 3. Behavior Graph Intelligence (Neo4j)
OMEGA-X translates application metadata and dynamic event streams into a rich graph representation using Neo4j:
*   **Nodes:** `APK`, `Permission`, `API`, `RuntimeEvent`, `IP`, `Domain`.
*   **Relationships:** `REQUESTS`, `USES`, `TRIGGERS`, `CONNECTS_TO`, `EXFILTRATES`.
*   **Explainable Paths:** Detects automated threat loops. For example:
    *   *OTP Theft Path:* `(APK)-[:REQUESTS]->(Permission:SMS)-[:ENABLES]->(API:ReceiveSMS)`
    *   *Accessibility Abuse:* `(APK)-[:TRIGGERS]->(Event:AccessibilityServiceAbuse)`

### 4. Fraud DNA & Campaign Attribution
*   Generates a structured behavioral fingerprint signature: `FDNA-XXXX-XXXX`.
*   Compares code similarities, developer certificates, command-and-control (C2) domains, and vector alignments to group individual APKs into wider **Fraud Campaigns**, identifying the threat groups behind active attacks.

### 5. Banking Fraud Simulator
OMEGA-X contains a mock banking environment that dynamically interacts with the application profile:
*   Simulates generic banking procedures (Login, Beneficiary Setup, UPI Transfer, OTP Input).
*   Calculates probabilities for overlay success, keyboard hooking, credential harvesting, and transaction diversion.

### 6. Financial Risk Forecasting Engine
Quantifies threat levels into actual monetary terms. The risk engine calculates exposure using:
$$\text{Risk Score} = \text{Severity} \times \text{Attack Probability} \times \text{Victim Reach} \times \text{Financial Exposure}$$
*   **Expected Losses:** Estimates losses in INR (e.g., ₹50 Lakhs - ₹2 Crores) based on target customer reach.
*   **Severity Levels:** Standardizes action priority (Critical, High, Medium, Low).

---

## 🛠️ Technology Stack

### Backend
*   **Framework:** FastAPI (Python 3.12)
*   **NoSQL Storage:** MongoDB (via Motor client)
*   **Graph Engine:** Neo4j (Graph Database)
*   **Vector Engine:** Qdrant (Vector Database)
*   **Cache / Queue:** Redis
*   **Malware Analysis:** Androguard (Static Parsing), custom instrumentation hooks.

### Frontend
*   **Framework:** Next.js 14 (App Router, TypeScript)
*   **Styling:** Vanilla CSS, Tailwind CSS
*   **UI Components:** ShadCN UI, Radix Primitives
*   **Charts & Visuals:** Recharts, Lucide Icons

---

## 🚀 Getting Started

### Prerequisites
*   **OS:** macOS / Linux / Windows
*   **Python:** v3.12 (Highly Recommended)
*   **Node.js:** v18+
*   **Docker & Docker Compose**

---

### Step 1: Database Setup via Docker Compose
To start the backing database services, launch the pre-configured containers:
```bash
docker-compose up -d mongodb neo4j qdrant redis
```
> [!NOTE]
> MongoDB is mapped to port `27018` to prevent conflict with local macOS MongoDB instances running on default port `27017`.

---

### Step 2: Backend Setup
1.  **Navigate to the backend directory and set up a Python 3.12 virtual environment:**
    ```bash
    cd backend
    python3.12 -m venv venv
    source venv/bin/activate
    ```
2.  **Install dependencies:**
    ```bash
    pip install --upgrade pip
    pip install -r requirements.txt
    ```
3.  **Configure Environment Variables:**
    Create a `.env` file from `.env.example`:
    ```bash
    cp .env.example .env
    ```
    *Update keys such as `GROQ_API_KEY`, `GEMINI_API_KEY`, or database connections as appropriate.*

4.  **Launch the Backend Server:**
    ```bash
    python -m uvicorn app.main:app --reload
    ```
    *The API will run at [http://127.0.0.1:8000](http://127.0.0.1:8000).*

---

### Step 3: Frontend Setup
1.  **Navigate to the frontend directory:**
    ```bash
    cd ../frontend
    ```
2.  **Install node packages:**
    ```bash
    npm install
    ```
3.  **Launch the Development Server:**
    ```bash
    npm run dev
    ```
    *The dashboard will run at [http://localhost:3000](http://localhost:3000).*

---

## 🧪 Integration & Pipeline Testing

An end-to-end integration test script is available in the backend folder to verify the entire upload, parse, graph building, simulator, and AI generation pipeline.

To execute the verification script:
```bash
cd backend
source venv/bin/activate
python test_pipeline.py
```

This script will:
1.  Register a test user account.
2.  Log in and acquire a JWT Bearer Token.
3.  Write a dummy mock APK file and upload it to the platform.
4.  Trigger the static and dynamic parser jobs.
5.  Poll the database until analysis is compiled.
6.  Extract the financial forecast, Fraud DNA, behavior timeline, and the multi-agent generated executive summary.

---

## 🌐 API Overview

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| **POST** | `/api/v1/auth/register` | Register a new user account |
| **POST** | `/api/v1/auth/login` | Log in and receive JWT token |
| **POST** | `/api/v1/apk/upload` | Upload APK file |
| **POST** | `/api/v1/apk/analyze` | Trigger asynchronous analysis pipeline |
| **GET** | `/api/v1/apk/status/{id}` | Poll current analysis status |
| **GET** | `/api/v1/apk/risk/{id}` | Retrieve Financial Risk Forecast |
| **GET** | `/api/v1/apk/dna/{id}` | Retrieve Fraud DNA signature |
| **GET** | `/api/v1/apk/timeline/{id}` | Retrieve chronologically sorted timeline |
| **GET** | `/api/v1/apk/report/{id}` | Fetch final AI multi-agent executive/SOC summary |

---

## 🗺️ Product Roadmap

- **Phase 1 (Hackathon MVP - Current):** Static & dynamic ingestion, Neo4j attack path extraction, Vector manifold similarity search, Fraud DNA generation, heuristic fallback multi-agent system, Next.js interactive client dashboard.
- **Phase 2 (Dynamic Sandbox Scaling):** Distributed dynamic emulation nodes using Kubernetes operators.
- **Phase 3 (Enterprise Threat Sharing):** STIX/TAXII-compliant indicators exfiltration interface for sharing threat indicators with standard firewalls and SIEM systems.
- **Phase 4 (Zero-Touch Blockers):** Auto-generation of security rules (YARA rules, Android MDM blocking policies).

---

## 📜 License
Proprietary - Bank of India Hackathon 2026. All rights reserved.
