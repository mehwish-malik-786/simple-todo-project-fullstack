# Hackathon II Todo App Constitution v5.0.0

## Overview
This constitution defines the requirements and specifications for the Hackathon II Todo App project across 5 distinct phases. The project follows a spec-driven development approach with emphasis on reusable intelligence, cloud blueprints, and advanced deployment strategies.

## Core Principles
- **Spec-Driven Development**: All implementation must follow `/sp.specify → clarify → plan → tasks → implement` workflow
- **No Manual Coding**: All code generation must be specification-driven
- **Reusable Intelligence**: Use agents/subagents/skills for validation across all phases
- **Cloud Blueprints**: Infrastructure as code with automated deployment
- **Bonus Features**: Urdu support and voice capabilities

## Phase I: Python Console Application
### Objective
Build a console-based todo application with in-memory storage and basic CRUD operations.

### Requirements
- **Language**: Python 3.11+
- **Storage**: In-memory data structures (no external database)
- **Features**:
  - Add new todo items
  - Delete todo items
  - Update todo items
  - View all todo items
  - Mark todo items as complete
- **Validation**: Use `auth-validator`, `db-schema-validator`, and `api-spec-generator` agents for validation
- **Testing**: Pytest for unit and integration tests
- **UV Package Manager**: Use uv for dependency management and virtual environment
- **No Manual Coding**: All implementation must be spec-driven

### Deliverables
- Functional console application with all 5 basic features
- Test suite with >90% coverage
- Specification documents

## Phase II: Full-Stack Web Application
### Objective
Develop a modern full-stack web application with Next.js frontend and FastAPI backend.

### Frontend Requirements
- **Framework**: Next.js 16+ with App Router
- **Styling**: Tailwind CSS
- **Language**: TypeScript
- **UI Components**: Lucide Icons
- **Animations**: Framer Motion
- **Design Elements**:
  - Professional and unique UI with gradients and shadows
  - Card zoom hover effects
  - Clean typography
  - Responsive design
  - Dark mode support
  - Loading states and error toasts
- **Deployment**: Vercel

### Backend Requirements
- **Framework**: FastAPI
- **Database ORM**: SQLModel
- **Database**: Neon PostgreSQL
- **Authentication**: Better Auth/JWT
- **Testing**: Pytest
- **Port**: 8000

### Monorepo Structure
```
project-root/
├── /frontend (Next.js application)
├── /backend (FastAPI application)
├── /specs (Specification documents)
└── /packages (Shared libraries)
```

### Validation
- Use `auth-validator` to verify JWT/Better Auth implementation
- Use `db-schema-validator` to validate SQLModel/Neon schema
- Use `api-spec-generator` to generate REST endpoints documentation

## Phase III: AI Chatbot Integration
### Objective
Integrate an AI-powered chatbot for natural language todo management.

### Frontend Requirements
- **Framework**: OpenAI ChatKit frontend components
- **Integration**: Seamless integration with existing UI
- **Features**: Natural language processing for todo operations

### Backend Requirements
- **Framework**: FastAPI
- **AI SDK**: OpenAI Agents SDK
- **MCP SDK**: Official MCP SDK integration
- **Endpoints**: Stateless chat endpoint
- **Database**: Conversation state persistence in database
- **MCP Tools**: Integration for task operations

### Validation
- Use `auth-validator` to ensure secure chat endpoints
- Use `db-schema-validator` to verify conversation state schema
- Use `api-spec-generator` to document chatbot API endpoints

## Phase IV: Local Kubernetes Deployment
### Objective
Deploy the application locally using Kubernetes with automation tools.

### Requirements
- **Containerization**: Docker
- **Orchestration**: Minikube
- **Package Management**: Helm Charts
- **AIOps**: kubectl-ai/kagent for automated operations
- **Docker Optimization**: Gordon for Docker optimization
- **Infrastructure as Code**: All deployment configurations in version control

### Validation
- Use `auth-validator` to verify security configurations in Kubernetes
- Use `db-schema-validator` to validate database deployment in cluster
- Use `api-spec-generator` to document service endpoints

## Phase V: Advanced Cloud Deployment
### Objective
Deploy the application to production cloud infrastructure with advanced features.

### Advanced Features
- **Priorities**: Priority levels for todo items
- **Tags**: Tagging system for categorization
- **Search**: Full-text search functionality
- **Filter/Sort**: Advanced filtering and sorting options
- **Recurring Tasks**: Support for recurring todo items
- **Due Dates**: Due date functionality with reminders
- **Reminders**: Automated reminder system

### Architecture Requirements
- **Event-Driven**: Dapr for distributed application runtime
- **Pub/Sub**: Kafka/Redpanda for messaging
- **Kubernetes**: DigitalOcean DOKS (DigitalOcean Kubernetes)
- **CI/CD**: GitHub Actions for continuous integration/deployment
- **Monitoring**: Comprehensive logging and monitoring solution

### Validation
- Use `auth-validator` to ensure production security compliance
- Use `db-schema-validator` to validate production database schema
- Use `api-spec-generator` to document all production APIs

## Reusable Intelligence Agents
### Auth Validator Agent
- **Purpose**: Validate JWT and Better Auth implementations
- **Functionality**: Check authentication flows, token validation, security headers
- **Usage**: Integrate into all phases for authentication validation

### DB Schema Validator Agent
- **Purpose**: Validate SQLModel schemas and database connections
- **Functionality**: Schema validation, migration verification, connection testing
- **Usage**: Integrate into all phases for database validation

### API Spec Generator Agent
- **Purpose**: Generate REST API specifications
- **Functionality**: Auto-generate OpenAPI/Swagger docs, endpoint validation
- **Usage**: Integrate into all phases for API documentation

## Environment Variables
```env
# Authentication
BETTER_AUTH_SECRET=t3cX1nA0uZ1OZkiv22tjodLiTYj0N44k

# Database
DATABASE_URL=postgresql://neondb_owner:npg_cpJNLvKDs7j6@ep-damp-feather-ai9ld0vz-pooler.c-4.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require

# Backend
PORT=8000

# Frontend
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Testing Strategy
- **Backend**: Pytest with comprehensive unit and integration tests
- **Frontend**: Jest for component and integration testing
- **Validation**: All agents must validate their respective components during testing

## Deployment Strategy
- **Frontend**: Vercel deployment
- **Backend**: DigitalOcean Kubernetes (DOKS)
- **Database**: Neon PostgreSQL
- **CI/CD**: GitHub Actions workflows

## Bonus Features
- **Urdu Language Support**: Internationalization with Urdu language option
- **Voice Capabilities**: Voice input/output for todo management
- **Accessibility**: WCAG 2.1 AA compliance

## Success Criteria
- All 5 phases completed successfully
- Spec-driven development followed throughout
- All validation agents utilized in each phase
- Production-ready code with comprehensive testing
- Successful deployment to cloud infrastructure
- Bonus features implemented (Urdu support and voice capabilities)