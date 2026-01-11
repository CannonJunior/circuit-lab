# Circuit Lab Study Guide - Task Tracker

## Current Sprint: Phase 1 - Core Infrastructure
**Start Date**: 2026-01-10
**Goal**: Build foundational backend, database, and frontend structure

---

## Phase 1: Core Infrastructure (Week 1-2)

### Backend Setup
- [ ] Initialize Python environment with uv
- [ ] Create FastAPI application on port 8989
- [ ] Set up SQLAlchemy database models
- [ ] Implement user authentication system
- [ ] Create API endpoint structure

### Database Schema
- [ ] Users table
- [ ] User competencies table (NEW - competency tracking)
- [ ] Question attempts table (NEW - detailed tracking)
- [ ] User preferences table (NEW - adaptive learning modes)
- [ ] Questions table with explanations
- [ ] Progress tracking tables
- [ ] Badges and achievements tables

### Services
- [ ] Competency tracking service (NEW)
- [ ] Adaptive learning service (NEW - question selection algorithm)
- [ ] Explanation service (NEW - format explanations)
- [ ] Progress tracking service
- [ ] Badge/achievement service
- [ ] Analytics service

### API Endpoints
- [ ] `/api/auth/*` - Authentication
- [ ] `/api/competencies` - Competency dashboard (NEW)
- [ ] `/api/competencies/{topic_id}` - Topic details (NEW)
- [ ] `/api/recommendations` - Focus area recommendations (NEW)
- [ ] `/api/practice/start` - Start practice session (NEW)
- [ ] `/api/practice/next` - Get next question (adaptive) (NEW)
- [ ] `/api/practice/submit` - Submit answer with explanation (NEW)
- [ ] `/api/preferences` - User preferences (NEW)
- [ ] `/api/progress` - Progress tracking

### Frontend Setup
- [ ] Basic HTML/CSS/JS structure
- [ ] Login/registration interface
- [ ] Dashboard layout
- [ ] Competency visualization dashboard (NEW)
- [ ] Practice mode selector (NEW)
- [ ] Question interface with explanations (NEW)

### Configuration
- [ ] Environment variables (.env template)
- [ ] Application config (config.yaml)
- [ ] Topic taxonomy definition (topics.yaml)
- [ ] Difficulty settings (difficulty.yaml)
- [ ] Points and badges config

### Testing
- [ ] Unit tests for database models
- [ ] Unit tests for competency service
- [ ] Unit tests for adaptive learning algorithm
- [ ] Unit tests for API endpoints
- [ ] Integration tests

### Documentation
- [ ] README.md with setup instructions
- [ ] API documentation
- [ ] Database schema documentation

**Milestone**: User can log in, see competency dashboard, select practice mode, answer questions with explanations

---

## Phase 2: Content & Question Bank (Week 2-3)
- [ ] Write lesson content for Levels 0-10
- [ ] Create 500+ questions with detailed explanations
- [ ] Build formula reference sheets
- [ ] Create circuit definitions
- [ ] Tag all questions with topic taxonomy

---

## Phase 3-10: Future Phases
(To be detailed as Phase 1 completes)

---

## Discovered During Work
(Items discovered during development will be added here)

---

## Completed Tasks
(Completed tasks will be moved here with completion date)

