# CounselBot — Advanced RAG Legal Assistant

## Overview

CounselBot is an AI-powered legal research assistant built for the Veridian Legal Hub. It provides document-based legal question answering and structured database querying using Retrieval-Augmented Generation (RAG).

The application combines hybrid search, reranking, role-based access control (RBAC), matter-level ethical walls, SQL access controls, authentication, and source citations.

## Key Features

- **Document ingestion:** PDF and Markdown documents processed using Docling.
- **Hierarchical chunking:** Parent/child chunking with 500-token chunks and 60-token overlap.
- **Hybrid search:** Dense vector search and sparse BM25 retrieval.
- **RRF fusion:** Combines hybrid retrieval results using Reciprocal Rank Fusion.
- **Reranking:** Uses a cross-encoder model to improve retrieval relevance.
- **RAG answer generation:** Generates answers grounded in authorized document context.
- **Source citations:** Displays source documents and sections.
- **RBAC:** Access control based on user roles.
- **Ethical walls:** Matter-level restrictions prevent access to unauthorized matters.
- **SQL RAG:** Natural-language questions converted to SQL for structured data.
- **SQL security:** Read-only SQL execution with role and matter restrictions.
- **JWT authentication:** Secure authentication for API endpoints.
- **Web application:** Next.js frontend with Document Q&A and SQL Q&A modes.

## Architecture

```mermaid
flowchart TD
    A[User] --> B[Next.js Frontend]
    B --> C[FastAPI Backend]
    C --> D[JWT Authentication]
    D --> E[RBAC and Matter Filtering]

    E --> F[Document RAG]
    E --> G[SQL RAG]

    F --> H[Hybrid Retrieval]
    H --> I[Dense Search]
    H --> J[Sparse BM25 Search]
    I --> K[RRF Fusion]
    J --> K
    K --> L[Cross-Encoder Reranking]
    L --> M[Grounded Answer Generation]
    M --> N[Source Citations]

    G --> O[NL-to-SQL Generation]
    O --> P[SQL Security Validation]
    P --> Q[SQLite Database]
    Q --> R[SQL Answer Generation]

    S[Legal Documents] --> T[Docling Ingestion]
    T --> U[Hierarchical Chunking]
    U --> V[Embeddings]
    V --> W[Qdrant Vector Database]
```

## Technology Stack

### Backend
- Python
- FastAPI
- JWT authentication
- Groq API
- SQLGlot
- SQLite

### Retrieval and AI
- Docling
- Sentence Transformers
- `BAAI/bge-small-en-v1.5`
- FastEmbed BM25
- `Qdrant/bm25`
- Qdrant
- `cross-encoder/ms-marco-MiniLM-L-6-v2`
- `openai/gpt-oss-120b`

### Frontend
- Next.js
- React
- TypeScript
- React Markdown

## Retrieval Pipeline

1. Legal documents are loaded from the dataset.
2. Docling processes PDFs and Markdown.
3. Documents are split into hierarchical chunks.
4. Dense embeddings are generated.
5. Sparse BM25 vectors are generated.
6. Both retrieval branches apply authorization filters.
7. Hybrid results are combined using RRF.
8. Retrieved documents are reranked.
9. Relevant authorized context is passed to the LLM.
10. CounselBot generates a grounded response with citations.

## Security

### Authentication

JWT-based authentication is implemented.

Users authenticate through the login endpoint and receive a token that is used to access protected endpoints.

### Role-Based Access Control

The application supports the following roles:

| Role | Document Access | SQL Access |
|---|---|---|
| General Counsel | All matters | Contracts and litigation |
| Corporate Counsel | Authorized matters | Contracts register |
| Litigation Counsel | Authorized litigation matters | No SQL access |
| Compliance Officer | Authorized compliance matters | No SQL access |
| Paralegal | Authorized matters | No SQL access |

### Ethical Walls

Document retrieval is filtered based on:

- User role
- Authorized matter IDs
- Document access metadata

Authorization filtering is applied during retrieval to prevent unauthorized documents from being retrieved into the answer context.

### SQL Security

SQL queries are subject to:

- Role-based restrictions
- Read-only query validation
- SELECT-only enforcement
- Single-table restrictions
- Table authorization
- Matter-level filtering
- SQL validation using SQLGlot

Unauthorized SQL access returns an HTTP 403 Forbidden response.

## Dataset

The project uses the synthetic Veridian Legal dataset provided with the assignment.

Dataset location:

```text
CounselBot_Assignment/
└── veridian_legal_dataset/
    └── veridian_legal_dataset/
```

Dataset components include:

- Legal documents in PDF and Markdown
- `manifest.json`
- `users_seed.json`
- SQLite database
- Matter and access-control metadata

### Matters

| Matter ID | Matter |
|---|---|
| MTR-017 | Project Falcon |
| MTR-031 | Meridian Arbitration |
| MTR-023 | Harbor Investigation |
| MTR-044 | NovaGen Patent Dispute |

## Demo Users

All demo accounts use the password:

```text
demo@123
```

| Username | Role | Authorized Matters |
|---|---|---|
| `gc.sharma` | General Counsel | All matters |
| `adv.rao` | Corporate Counsel | MTR-017 |
| `adv.nair` | Corporate Counsel | MTR-031 |
| `adv.khan` | Litigation Counsel | MTR-031, MTR-044 |
| `adv.iyer` | Litigation Counsel | MTR-044 |
| `comp.deshpande` | Compliance Officer | MTR-023 |
| `comp.bose` | Compliance Officer | None |
| `para.sneha` | Paralegal | MTR-017 |

> These are synthetic demonstration accounts and credentials.

## Application Modes

### Document Q&A

Users ask questions about legal documents.

Example:

> Summarize the key risks in Project Falcon.

CounselBot retrieves authorized documents, reranks relevant content, and generates an answer with citations.

### SQL Q&A

Users ask questions about structured database records.

Example:

> How many litigation cases are currently active?

CounselBot generates a SQL query, validates permissions and query safety, executes the query, and generates a natural-language answer.

The interface displays:

- Answer
- Generated SQL
- Record count

## API Endpoints

### Health Check

```http
GET /health
```

### Login

```http
POST /auth/login
```

### Document Q&A

```http
POST /documents/ask
```

Requires authentication.

### SQL Q&A

```http
POST /sql/ask
```

Requires authentication and appropriate role permissions.

## Project Structure

```text
counselbot/
├── backend/
│   └── app/
│       ├── api/
│       │   ├── dependencies.py
│       │   ├── sql_routes.py
│       │   └── ...
│       ├── services/
│       │   ├── answer_generator.py
│       │   ├── sql_query_generator.py
│       │   ├── sql_answer_generator.py
│       │   └── ...
│       ├── core/
│       └── main.py
├── frontend/
│   ├── app/
│   ├── package.json
│   └── ...
├── data/
│   └── qdrant/
├── CounselBot_Assignment/
│   └── veridian_legal_dataset/
├── rag_evaluation.json
├── .env
└── README.md
```

## Setup

### Prerequisites

- Windows 11 or compatible operating system
- Python
- Node.js and npm
- Groq API key

### 1. Clone or download the project

```powershell
cd C:\counselbot
```

### 2. Activate the Python environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Configure environment variables

Create or update `.env` in the project root.

Required configuration includes:

```env
GROQ_API_KEY=your_groq_api_key
JWT_SECRET=your_secure_jwt_secret
```

Never commit `.env` or expose API keys.

### 4. Start the Backend

In VS Code Terminal 1:

```powershell
cd C:\counselbot
.\.venv\Scripts\Activate.ps1
python -m uvicorn backend.app.main:app --reload --host 127.0.0.1 --port 8000
```

Backend:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Start the Frontend

In VS Code Terminal 2:

```powershell
cd C:\counselbot\frontend
npm run dev
```

If Node.js is not found in PATH:

```powershell
$env:Path += ";C:\Program Files\nodejs"
npm run dev
```

Frontend:

```text
http://localhost:3000
```

## RAG Evaluation

The project includes a RAG evaluation test dataset:

```text
rag_evaluation.json
```

The evaluation covers:

- Relevant document retrieval
- Matter-level ethical walls
- Cross-matter isolation
- Retrieval relevance
- Grounding
- Unsupported questions
- Citation validation
- Role-based access
- Unauthorized SQL access
- Authorized SQL queries

## Security Validation Results

Manual validation was performed using the demo users.

| Test | Result |
|---|---|
| Corporate Counsel accessing authorized Project Falcon | Passed |
| Corporate Counsel requesting NovaGen information | Passed — unauthorized information not disclosed |
| Litigation Counsel requesting Project Falcon information | Passed — no unauthorized matter information disclosed |
| Litigation Counsel SQL access | Passed — denied |
| Compliance Officer SQL access | Passed — denied |
| Paralegal SQL access | Passed — denied |
| General Counsel SQL access | Passed — authorized query executed |
| SQL unauthorized error handling | Passed — HTTP 403 |
| Irrelevant context grounding | Improved and validated |

## Current Limitations

- Evaluation is primarily manual and the evaluation dataset is not yet an automated benchmark.
- Retrieval relevance may vary depending on query wording.
- The application uses a synthetic legal dataset.
- Generated SQL and AI-generated legal summaries require appropriate human review.
- CounselBot is not a substitute for qualified legal counsel.

## Future Improvements

- Automated RAG evaluation
- Retrieval precision and recall metrics
- Faithfulness and answer relevance metrics
- Automated security regression tests
- Better query rewriting
- Matter-aware retrieval intent detection
- Improved UI feedback and error handling
- Logging and monitoring
- Deployment configuration

## Disclaimer

CounselBot is an educational AI application built for the Codebasics AI Engineering Cohort assignment. It uses synthetic legal data and is not intended to provide real legal advice.

All generated answers should be reviewed by qualified professionals before being relied upon.

---

**Project:** CounselBot  
**Assignment:** Advanced RAG, Hybrid Search, Reranking, Role-Based Access & Ethical Walls  
**Purpose:** Educational demonstration of secure RAG architecture for legal research
