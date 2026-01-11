# ⚡ Circuit Cadet Academy

> **Interactive Study Guide for Science Olympiad Circuit Lab Event**

A gamified learning platform designed for 6th-grade students to master DC circuit concepts and excel in the Science Olympiad Circuit Lab competition.

---

## 🎯 Features

### Core Learning Features
- **10 Progressive Levels**: From basic electricity to competition-ready skills
- **Adaptive Learning**: AI-powered question selection based on your competencies
- **Detailed Explanations**: Every answer explained with step-by-step solutions
- **Competency Tracking**: Real-time tracking of your mastery across all topics
- **Multiple Practice Modes**:
  - 🎯 Balanced: Mix of new content, review, and weak areas
  - ⚠️ Weak Focus: 70% practice on struggling topics
  - 🔄 Review: Reinforce previously learned material
  - 🏆 Competition Simulation: Realistic test conditions

### Engagement Features
- **Gamification**: Points, badges, leaderboards, and achievements
- **Progress Visualization**: Interactive dashboards showing strengths/weaknesses
- **Immediate Feedback**: Learn from mistakes instantly
- **Water Analogy**: Consistent metaphor to make abstract concepts concrete

### Technical Features
- **Zero Cost**: Runs entirely locally (no cloud dependencies)
- **Fast API**: Modern Python backend with FastAPI
- **Responsive UI**: Works on desktop and tablet
- **Comprehensive Content**: 500+ questions across all competition topics

---

## 🚀 Quick Start

### Prerequisites
- **Python 3.11+** installed
- **uv** package manager (recommended) or pip
- Web browser (Chrome, Firefox, Edge, Safari)

### Installation

1. **Clone the repository** (or navigate to project directory):
   ```bash
   cd /path/to/circuit-lab
   ```

2. **Install dependencies with uv** (recommended):
   ```bash
   uv sync
   ```

   Or with pip:
   ```bash
   pip install -e .
   ```

3. **Configure environment** (optional):
   ```bash
   cp .env.template .env
   # Edit .env if you want to change any settings
   ```

4. **Run the application**:

   **Option A: Using the convenience script (recommended)**
   ```bash
   ./start.sh
   ```

   This script will:
   - Check if port 8989 is in use
   - Kill any existing process on that port
   - Seed the database if needed
   - Start the application

   **Option B: Manual start**
   ```bash
   uv run backend/server.py
   ```

   Or with Python:
   ```bash
   python backend/server.py
   ```

5. **Open your browser**:
   ```
   http://localhost:8989
   ```

### Managing the Application

**Start the application:**
```bash
./start.sh
```

**Stop the application:**
```bash
./stop.sh
```

**Restart the application:**
```bash
./restart.sh
```

---

## 📁 Project Structure

```
circuit-lab/
├── backend/               # FastAPI backend application
│   ├── api/              # API routes and request/response models
│   ├── database/         # Database models and connection
│   ├── services/         # Business logic (competency, adaptive learning)
│   ├── config/           # Configuration and settings
│   └── server.py         # Main application entry point
├── frontend/             # Web interface
│   ├── components/       # JavaScript UI components
│   ├── styles/           # CSS stylesheets
│   ├── utils/            # API client and utilities
│   └── index.html        # Main HTML page
├── content/              # Learning content (questions, lessons)
│   ├── lessons/          # Lesson markdown files
│   ├── questions/        # Question banks (JSON)
│   ├── circuits/         # Circuit definitions
│   └── config/           # Topic taxonomy and configuration
├── tests/                # Unit tests
├── data/                 # Database and user data (created on first run)
├── outputs/              # Generated reports and exports
├── docs/                 # Documentation
├── .env                  # Environment configuration
├── pyproject.toml        # Python dependencies
├── TASK.md               # Development task tracker
└── README.md             # This file
```

---

## 🎓 How to Use

### For Students

1. **Start Learning**:
   - Choose a practice mode on the dashboard
   - Answer questions and review explanations
   - Track your progress and competencies

2. **Focus on Weak Areas**:
   - Check your competency dashboard
   - Use "Weak Area Focus" mode to improve struggling topics
   - Review recommendations for personalized guidance

3. **Prepare for Competition**:
   - Complete all 10 levels
   - Use "Competition Simulation" mode for timed practice
   - Aim for 80%+ competition readiness score

### For Teachers/Coaches

1. **Monitor Progress**:
   - Review student competency dashboards
   - Identify common weak areas across the team
   - Assign focused practice on specific topics

2. **Customize Content**:
   - Add custom questions in `content/questions/`
   - Modify difficulty curves in `content/config/`
   - Create team-specific lesson content

---

## 🧩 Learning Topics

### Level 0: Electricity Basics
- Atoms, electrons, and charge
- Complete circuits
- Water analogy introduction

### Level 1: The Big Three
- Voltage (electrical "pressure")
- Current (electron flow)
- Resistance (opposition to flow)
- Circuit symbols

### Level 2: Ohm's Law
- V = I × R relationship
- Solving for V, I, and R
- Unit conversions

### Level 3: Power & Energy
- P = V × I, P = I²R, P = V²/R
- Battery life calculations
- Heat in resistors

### Level 4: Series Circuits
- Current is same everywhere
- Voltage division
- R_total = R₁ + R₂ + R₃...

### Level 5: Parallel Circuits
- Voltage is same across branches
- Current division
- 1/R_total = 1/R₁ + 1/R₂...

### Level 6: Component Master
- Resistor color codes
- Capacitors and time constants
- Diodes (LED, Zener, etc.)
- Inductors

### Level 7: Kirchhoff's Laws
- KCL: Current in = Current out
- KVL: Voltage around loop = 0
- Node and mesh analysis

### Level 8: Advanced Circuits
- Thevenin/Norton equivalents
- Wheatstone Bridge
- Combined series-parallel circuits

### Level 9: Lab Skills
- Virtual breadboard tutorial
- Virtual multimeter usage
- Building circuits from schematics

### Level 10: Competition Ready
- Full 50-minute practice tests
- Mixed question types
- Performance analysis

---

## ⚙️ Configuration

### Port Management (CRITICAL)
**This application ALWAYS runs on port 8989.** Never change this without explicit permission.

To modify the port (not recommended):
```bash
# Edit .env file
PORT=8989  # Change this value
```

### Environment Variables

See `.env.template` for all configurable options:

- `APP_NAME`: Application name
- `DEBUG`: Enable debug mode (true/false)
- `PORT`: Server port (default: 8989)
- `DATABASE_URL`: Database connection string
- `SECRET_KEY`: Security key for authentication
- `ALLOWED_ORIGINS`: CORS allowed origins

### Content Configuration

Edit `content/config/topics.yaml` to:
- Add new topics or subtopics
- Adjust target accuracy thresholds
- Modify mastery level criteria

---

## 🧪 Development

### Running Tests

```bash
# Install dev dependencies
uv sync --group dev

# Run all tests
pytest

# Run with coverage
pytest --cov=backend --cov-report=html
```

### Code Style

This project follows:
- **PEP8** for Python code
- **Black** for auto-formatting
- **Type hints** for all functions
- **Docstrings** in Google style

Format code:
```bash
black backend/ tests/
```

### Adding New Features

1. Check `TASK.md` and add task if not listed
2. Create feature branch
3. Write unit tests first (TDD)
4. Implement feature
5. Run tests and verify
6. Update documentation

---

## 📊 Database Schema

### Key Tables

- **users**: User accounts
- **user_competencies**: Topic-level performance tracking
- **question_attempts**: Every answer recorded for analytics
- **user_preferences**: Practice mode and UI settings
- **questions**: Question bank with explanations
- **badges**: Achievement definitions
- **user_badges**: Earned badges
- **progress**: Level completion tracking

Database is automatically created on first run in `data/circuit_lab.db`.

---

## 🤝 Contributing

This project is designed for a single user (6th-grade student) but can be extended for classroom use.

To contribute:
1. Follow the code style guidelines
2. Write comprehensive unit tests
3. Document all functions with docstrings
4. Never hardcode values (use configuration files)
5. Test on multiple browsers

---

## 📚 Resources

### Science Olympiad Official Resources
- [Circuit Lab Event Page](https://www.soinc.org/circuit-lab-b)
- [Division B Rules Manual 2026](https://www.soinc.org/sites/default/files/uploaded_files/Science_Olympiad_Div_B_Rules_2026_for_Web_Secured.pdf)
- [Scioly.org Wiki - Circuit Lab](https://scioly.org/wiki/Circuit_Lab)

### Learning Resources
- [Khan Academy - Electric Circuits](https://www.khanacademy.org/science/physics/circuits-topic)
- [PhET Interactive Simulations](https://phet.colorado.edu/en/simulations/filter?subjects=physics&type=html)

---

## 🐛 Troubleshooting

### Server won't start
- Check if port 8989 is already in use: `lsof -i :8989`
- Verify Python version: `python --version` (need 3.11+)
- Reinstall dependencies: `uv sync --reinstall`

### Database errors
- Delete `data/circuit_lab.db` and restart (will lose all progress)
- Check file permissions on `data/` directory

### Frontend not loading
- Check browser console for errors (F12)
- Verify API is running: `curl http://localhost:8989/health`
- Clear browser cache and reload

### API errors
- Check server logs in terminal
- Verify database connection in `.env`
- Ensure all dependencies installed

---

## 📝 License

Educational use only. Part of Science Olympiad preparation materials.

---

## 🎯 Version

**v0.1.0** - Phase 1 Complete (Core Infrastructure)

### What's Working:
- ✅ FastAPI backend on port 8989
- ✅ Database models with competency tracking
- ✅ Adaptive learning algorithm
- ✅ Basic frontend UI
- ✅ Configuration system

### Coming in Phase 2:
- 📝 Complete question bank (500+ questions)
- 📚 Lesson content for all 10 levels
- 🎨 Circuit simulator
- 🔐 User authentication

---

## 📞 Support

For questions or issues:
1. Check this README
2. Review `TASK.md` for development status
3. Examine server logs for errors
4. Check browser console for frontend issues

---

**Happy Learning! Master circuits and ace that Science Olympiad competition! ⚡🏆**
