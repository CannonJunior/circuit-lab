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

### 2026-02-07
- [x] Create comprehensive question bank (200 questions across all 31 subtopics)
  - Created `content/questions/generate_questions.py` - base question generator (97 questions)
  - Created `content/questions/generate_extra_questions.py` - supplemental questions (51 more)
  - Created `content/questions/generate_bonus.py` - final batch (52 more)
  - Updated `content/questions/sample_questions.json` with 200 questions total
  - Coverage: every topic from 1.1-9.3, difficulty levels 1-5
- [x] Fix "No questions available" bug in practice modes
  - Updated `backend/services/adaptive_learning.py` to always return a question
  - Added retake fallback: when all questions have been seen, allows retaking past questions
  - Never returns None from `select_next_question` if the DB has any questions
- [x] Fix frontend to never show "No questions available"
  - Replaced "No questions available" message with retake prompt UI
  - Added `showRetakePrompt()` and `retakePractice()` functions to `practice.js`
  - Added retake button styling to `main.css`
  - Both "Retake Questions" and "Try Balanced Practice" options available
- [x] Re-seeded database with 200 questions and verified all practice modes work

### 2026-01-28
- [x] Add Render deployment configuration
  - Created `render.yaml` with service configuration
  - Created `requirements.txt` for pip installation
  - Created `runtime.txt` with Python version
  - Created `Procfile` for production server
  - Added `gunicorn` dependency to `pyproject.toml`
  - Updated CORS settings to include Render domain
  - Created `.gitignore` file
  - Created `DEPLOYMENT_PLAN.md` documentation

