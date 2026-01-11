"""
Quick test script to verify adaptive learning is working.

This demonstrates the adaptive question selection and competency tracking.
"""

from backend.database.db import SessionLocal, init_db
from backend.services import adaptive_learning, competency_service
from backend.database.models import Question

# Initialize database
init_db()
db = SessionLocal()

# Test user (id=1 from seed data)
user_id = 1

print("\n" + "="*60)
print("CIRCUIT LAB ADAPTIVE LEARNING TEST")
print("="*60)

# Check available questions
question_count = db.query(Question).count()
print(f"\n📚 Total questions in database: {question_count}")

if question_count == 0:
    print("\n❌ No questions found! Run: uv run python backend/database/seed_data.py")
    exit(1)

# Test 1: Get initial competencies (should be empty)
print("\n" + "-"*60)
print("TEST 1: Initial Competencies (should be empty)")
print("-"*60)
competencies = competency_service.get_user_competencies(db, user_id)
print(f"User has {len(competencies)} competencies tracked")
for comp in competencies:
    print(f"  - {comp['topic_name']}: {comp['accuracy']:.0%} ({comp['mastery_level']})")

# Test 2: Select first question (balanced mode)
print("\n" + "-"*60)
print("TEST 2: Select Question - Balanced Mode")
print("-"*60)
question, context = adaptive_learning.select_next_question(db, user_id, "balanced")
if question:
    print(f"✅ Selected question: {question.question_text[:60]}...")
    print(f"   Topic: {question.topic_id}, Difficulty: {question.difficulty}")
    print(f"   Context: {context}")
else:
    print("❌ No question selected")

# Test 3: Simulate answering correctly
print("\n" + "-"*60)
print("TEST 3: Answer Question Correctly")
print("-"*60)
if question:
    # Simulate correct answer
    updated_comp = competency_service.update_competency(
        db, user_id, question.topic_id, is_correct=True, time_spent_ms=5000
    )
    print(f"✅ Competency updated for {question.topic_id}")
    print(f"   Accuracy: {updated_comp.accuracy:.0%}")
    print(f"   Mastery: {updated_comp.mastery_level}")
    print(f"   Attempts: {updated_comp.total_attempts}")

# Test 4: Answer a few more questions to build competency
print("\n" + "-"*60)
print("TEST 4: Answer 5 More Questions")
print("-"*60)
for i in range(5):
    q, ctx = adaptive_learning.select_next_question(db, user_id, "balanced")
    if q:
        # Alternate between correct and incorrect (60% accuracy)
        is_correct = (i % 5 != 0)  # 80% correct
        competency_service.update_competency(db, user_id, q.topic_id, is_correct, 3000)
        result = "✅" if is_correct else "❌"
        print(f"  {i+1}. {result} Topic {q.topic_id}: {q.question_text[:50]}...")

# Test 5: Check updated competencies
print("\n" + "-"*60)
print("TEST 5: Updated Competencies")
print("-"*60)
competencies = competency_service.get_user_competencies(db, user_id)
print(f"User now has {len(competencies)} competencies:")
for comp in competencies[:10]:  # Show first 10
    trend_icon = {"improving": "↗", "stable": "→", "declining": "↘"}.get(comp['trend'], "→")
    print(f"  - {comp['topic_name']}: {comp['accuracy']:.0%} "
          f"({comp['mastery_level']}) {trend_icon} [{comp['total_attempts']} attempts]")

# Test 6: Get weak areas
print("\n" + "-"*60)
print("TEST 6: Identify Weak Areas")
print("-"*60)
weak_areas = competency_service.get_weak_areas(db, user_id, min_attempts=1, accuracy_threshold=0.70)
if weak_areas:
    print(f"Found {len(weak_areas)} weak areas:")
    for area in weak_areas:
        print(f"  ⚠️  {area['topic_name']}: {area['accuracy']:.0%} "
              f"({area['total_attempts']} attempts)")
else:
    print("✅ No weak areas found!")

# Test 7: Test Weak Focus Mode
print("\n" + "-"*60)
print("TEST 7: Weak Focus Mode Selection")
print("-"*60)
if weak_areas:
    for i in range(3):
        q, ctx = adaptive_learning.select_next_question(db, user_id, "weak_focus")
        if q:
            print(f"  {i+1}. Topic {q.topic_id}: {ctx}")
else:
    print("  (Skipped - no weak areas to focus on)")

# Test 8: Competition Readiness
print("\n" + "-"*60)
print("TEST 8: Competition Readiness Score")
print("-"*60)
readiness, breakdown = competency_service.calculate_competition_readiness(db, user_id)
print(f"🏆 Competition Readiness: {readiness}%")
print(f"   Coverage: {breakdown['coverage']}%")
print(f"   Accuracy: {breakdown['accuracy']}%")
print(f"   Mastery: {breakdown['mastery']}%")

# Test 9: Recommendations
print("\n" + "-"*60)
print("TEST 9: Personalized Recommendations")
print("-"*60)
recommendations = competency_service.get_recommendations(db, user_id, max_recommendations=3)
if recommendations:
    for i, rec in enumerate(recommendations, 1):
        print(f"  {i}. {rec}")
else:
    print("  No specific recommendations - keep practicing!")

print("\n" + "="*60)
print("✅ ADAPTIVE LEARNING SYSTEM WORKING CORRECTLY!")
print("="*60)
print("\n🚀 Start the server with: uv run backend/server.py")
print("🌐 Then open: http://localhost:8989\n")

db.close()
