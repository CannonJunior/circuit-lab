# ⚡ Circuit Cadet Academy - Quick Start Guide

## 🚀 Getting Started in 3 Steps

### 1. Install Dependencies (First Time Only)
```bash
cd /home/junior/src/circuit-lab
uv sync
```

### 2. Start the Application
```bash
./start.sh
```

### 3. Open Your Browser
```
http://localhost:8989
```

That's it! You're ready to start learning! 🎓

---

## 🎮 How to Use

### Dashboard
- **View your competency scores** across all circuit topics
- **Check your competition readiness** (0-100%)
- **See personalized recommendations** for what to practice

### Practice Modes

Click one of the 4 practice mode buttons:

1. **🎯 Balanced Practice** (Recommended for beginners)
   - Mix of new content, review, and weak areas
   - 50% current topics, 30% review, 20% struggling areas

2. **⚠️ Weak Area Focus** (When you see weak areas)
   - 70% questions on your struggling topics
   - Automatically identifies topics with <70% accuracy
   - Best for targeted improvement

3. **🔄 Review Mode** (Maintenance practice)
   - Focuses on topics you haven't practiced recently
   - Uses spaced repetition algorithm
   - Keeps skills sharp

4. **🏆 Competition Simulation** (Test readiness)
   - Realistic question distribution
   - Matches actual competition format
   - Use this when preparing for the event

### Answering Questions

1. **Read the question carefully**
2. **Select your answer** (click on one of the options)
3. **Click "Submit Answer"**
4. **Read the explanation!** ← This is where learning happens!
   - ✅ See why the correct answer is right
   - ❌ See why your answer was wrong (if incorrect)
   - 📚 View step-by-step solution
   - 💡 Learn the teaching point
5. **Click "Next Question →"** to continue

### Understanding Your Progress

After answering questions, go back to the **Dashboard** to see:

- **Accuracy per topic** (e.g., "Ohm's Law: 85%")
- **Mastery levels:**
  - Novice (just starting)
  - Developing (building skills)
  - Proficient (competition ready - 75%+)
  - Expert (excellent mastery - 90%+)
  - Master (complete mastery - 95%+)
- **Performance trends:**
  - ↗ Improving
  - → Stable
  - ↘ Declining
- **Competition readiness score** (aim for 80%+)

---

## 🛠️ Managing the Application

### Start
```bash
./start.sh
```
- Automatically handles port conflicts
- Seeds database if first run
- Starts the server

### Stop
```bash
./stop.sh
```
- Gracefully stops the server
- Frees port 8989

### Restart
```bash
./restart.sh
```
- Stops and starts in one command
- Useful after making changes

---

## 📚 Sample Questions

The app currently has **10 sample questions** covering:

- ✅ Ohm's Law (V = I × R)
- ✅ Series circuits (resistances add)
- ✅ Parallel circuits (reciprocal formula)
- ✅ Resistor color codes
- ✅ Power calculations (P = I²R)
- ✅ Unit conversions (mA to A)
- ✅ Circuit symbols

Each question has **detailed explanations** for both correct and incorrect answers!

---

## 🎯 Learning Strategy

### For Beginners (New to Circuits)
1. Start with **Balanced Practice** 🎯
2. Answer 5-10 questions per session
3. **Always read the explanations** - even when correct!
4. Take breaks between sessions
5. Aim for understanding, not speed

### For Intermediate (Some Experience)
1. Check your **Dashboard** for weak areas
2. Use **Weak Area Focus** ⚠️ mode
3. Practice 10-15 questions per session
4. Review step-by-step solutions carefully
5. Aim for 80%+ accuracy per topic

### For Advanced (Competition Prep)
1. Use **Competition Simulation** 🏆 mode
2. Practice full 50-minute sessions
3. Work on speed (90 seconds per question)
4. Target 90%+ overall accuracy
5. Get competition readiness to 80%+

---

## ❓ Common Questions

### Q: How many questions should I answer per day?
**A:** Start with 10-15 questions (about 15-20 minutes). Quality > quantity!

### Q: What if I keep getting questions wrong?
**A:** That's normal! Read the explanations carefully. The app will automatically give you easier questions and repeat struggling topics.

### Q: When am I ready for competition?
**A:** Aim for:
- 80%+ competition readiness score
- 75%+ accuracy on most topics
- Proficient or higher mastery on core topics (Ohm's Law, Series/Parallel)

### Q: Can I review my past attempts?
**A:** Currently shows live stats on dashboard. Full history feature coming in Phase 2!

### Q: How do I reset my progress?
**A:** Delete `data/circuit_lab.db` and restart. The app will reseed with fresh data.

---

## 🐛 Troubleshooting

### Port 8989 already in use
```bash
./stop.sh  # This will kill whatever is on port 8989
./start.sh # Then start fresh
```

### Database error
```bash
rm -rf data/circuit_lab.db
./start.sh  # Will automatically reseed
```

### Server won't start
```bash
# Check if dependencies are installed
uv sync

# Try manual start to see errors
uv run backend/server.py
```

### Frontend not loading
1. Check server is running: `lsof -ti:8989`
2. Clear browser cache (Ctrl+Shift+R or Cmd+Shift+R)
3. Try incognito/private window
4. Check browser console for errors (F12)

---

## 🎓 Learning Tips

1. **Read explanations for wrong answers** - That's where the learning happens!
2. **Don't just memorize** - Understand the "why" behind each concept
3. **Use the water analogy** - Voltage=pressure, Current=flow, Resistance=pipe width
4. **Practice regularly** - 15 minutes daily > 2 hours once per week
5. **Check your dashboard often** - Track your progress and weak areas
6. **Don't rush** - Understanding > Speed (speed comes with practice)
7. **Learn from mistakes** - Each wrong answer is a learning opportunity!

---

## 📖 Next Steps

1. **Answer your first 10 questions** to establish baseline competencies
2. **Check the dashboard** to see your strengths and weaknesses
3. **Focus on weak areas** using Weak Area Focus mode
4. **Build up to competition readiness** (target 80%+)
5. **Practice with Competition Simulation** when ready

---

**Ready to become a Circuit Master?** 🏆

Start now:
```bash
./start.sh
```

Then open: **http://localhost:8989**

Happy Learning! ⚡
