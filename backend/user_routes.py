from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, User, Subject, Chapter, Quiz, Question, Score
from datetime import datetime, timedelta
import pytz
from flask_caching import Cache


user_bp = Blueprint('user', __name__, url_prefix='/user')

IST = pytz.timezone("Asia/Kolkata")  # For display if needed, but BE logic stays UTC

# User profile info (for dashboard header)
@user_bp.route('/me', methods=['GET'])
@jwt_required()
def get_me():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'Not found'}), 404
    return jsonify({
        'id': user.id,
        'full_name': user.full_name,
        'username': user.username,
        'qualification': user.qualification,
        'dob': user.dob.strftime('%Y-%m-%d'),
        'role': user.role
    })

# View all subjects (and their chapters for fast dashboard UI)
@user_bp.route('/subjects', methods=['GET'])
@jwt_required()
def get_subjects():
    subjects = Subject.query.all()
    return jsonify([{
        'id': s.id,
        'name': s.name,
        'description': s.description,
        'chapters': [
            {'id': c.id, 'name': c.name, 'description': c.description}
            for c in s.chapters]
    } for s in subjects])
# from flask import current_app

# @user_bp.route('/subjects', methods=['GET'])
# @jwt_required()
# def get_subjects():
#     cache = current_app.cache  # Flask-Caching instance
#     cache_key = "subjects_list"
#     subjects = cache.get(cache_key)
#     if not subjects:
#         subjects = Subject.query.all()
#         data = [{
#             'id': s.id,
#             'name': s.name,
#             'description': s.description,
#             'chapters': [{'id': c.id, 'name': c.name, 'description': c.description} for c in s.chapters]
#         } for s in subjects]
#         cache.set(cache_key, data, timeout=600)
#     else:
#         data = subjects
#     return jsonify(data)

# View all chapters under a subject
@user_bp.route('/chapters/<int:subject_id>', methods=['GET'])
@jwt_required()
def get_chapters(subject_id):
    chapters = Chapter.query.filter_by(subject_id=subject_id).all()
    return jsonify([{'id': c.id, 'name': c.name, 'description': c.description} for c in chapters])

# View quizzes under a chapter (including quiz title, date, duration)
@user_bp.route('/quizzes/<int:chapter_id>', methods=['GET'])
@jwt_required()
def get_quizzes(chapter_id):
    quizzes = Quiz.query.filter_by(chapter_id=chapter_id).all()
    return jsonify([{
        'id': q.id,
        'title': q.title,
        'date_of_quiz': q.date_of_quiz.isoformat(),  # Always UTC ISO format
        'time_duration': q.time_duration,
        'remarks': getattr(q, 'remarks', None)
    } for q in quizzes])

# View questions for a quiz (enforce start/end time strictly UTC)
@user_bp.route('/questions/<int:quiz_id>', methods=['GET'])
@jwt_required()
def get_questions(quiz_id):
    quiz = Quiz.query.get(quiz_id)
    if not quiz:
        return jsonify({'error': 'Quiz not found'}), 404

    IST = pytz.timezone("Asia/Kolkata")

    # Convert stored datetime (assumed IST) to UTC for safe comparison
    local_start = IST.localize(quiz.date_of_quiz) if quiz.date_of_quiz.tzinfo is None else quiz.date_of_quiz.astimezone(IST)
    start_utc = local_start.astimezone(pytz.utc)

    now_utc = datetime.utcnow().replace(tzinfo=pytz.utc)
    end_utc = start_utc + timedelta(minutes=quiz.time_duration)

    if now_utc < start_utc:
        return jsonify({"error": "Quiz not started yet"}), 403
    if now_utc > end_utc:
        return jsonify({"error": "Quiz expired"}), 403

    questions = Question.query.filter_by(quiz_id=quiz_id).all()
    return jsonify([{
        'id': q.id,
        'question_statement': q.text,
        'options': [q.option_a, q.option_b, q.option_c, q.option_d],
        'correct_option': q.correct_option
    } for q in questions])
@user_bp.route('/submit_quiz/<int:quiz_id>', methods=['POST'])
@jwt_required()
def submit_quiz(quiz_id):
    quiz = Quiz.query.get(quiz_id)
    if not quiz:
        return jsonify({'error': 'Quiz not found'}), 404

    IST = pytz.timezone("Asia/Kolkata")

    # Convert stored datetime (assumed IST) to UTC
    # local_start = IST.localize(quiz.date_of_quiz) if quiz.date_of_quiz.tzinfo is None else quiz.date_of_quiz.astimezone(IST)
    # start_utc = local_start.astimezone(pytz.utc)

    # now_utc = datetime.utcnow().replace(tzinfo=pytz.utc)
    # end_utc = start_utc + timedelta(minutes=quiz.time_duration)
    now_utc = datetime.utcnow().replace(tzinfo=pytz.utc)
    start_utc = quiz.date_of_quiz
    if start_utc.tzinfo is None:
        start_utc = start_utc.replace(tzinfo=pytz.utc)
    end_utc = start_utc + timedelta(minutes=quiz.time_duration)


    # if now_utc < start_utc:
    #     return jsonify({"error": "Quiz not started yet"}), 403
    # if now_utc > end_utc:
    #     return jsonify({"error": "Quiz expired"}), 403

    print(f"Current UTC: {now_utc}, Start: {start_utc}, End: {end_utc}")

    if now_utc < start_utc:
        return jsonify({"error": "Quiz not started yet"}), 403
    if now_utc > end_utc:
        return jsonify({"error": "Quiz expired"}), 403

    user_id = get_jwt_identity()
    answers = request.json.get('answers', {})  # {question_id: selected_option}
    total_score = 0
    total_questions = 0

    for question_id, selected_option in answers.items():
        question = Question.query.get(question_id)
        if question:
            total_questions += 1
            if question.correct_option == selected_option:
                total_score += 1

    new_score = Score(
        quiz_id=quiz_id,
        user_id=user_id,
        submitted_at=now_utc,
        score=total_score,
        total_scored=total_questions
    )
    db.session.add(new_score)
    db.session.commit()

    return jsonify({"message": "Quiz submitted", "score": total_score, "total": total_questions})


# View user's quiz scores (history)
@user_bp.route('/my_scores', methods=['GET'])
@jwt_required()
def get_my_scores():
    user_id = get_jwt_identity()
    scores = (db.session.query(Score, Quiz)
              .join(Quiz, Quiz.id == Score.quiz_id)
              .filter(Score.user_id == user_id)
              .order_by(Score.submitted_at.desc())
              .all())
    result = []
    for sc, quiz in scores:
        result.append({
            'id': sc.id,
            'quiz_id': sc.quiz_id,
            'quizTitle': quiz.title,
            'score': sc.score,
            'timestamp': sc.submitted_at.strftime('%Y-%m-%d %H:%M:%S'),
            'total': len(quiz.questions)
        })
    return jsonify(result)

# Dashboard stats (for summary charts)
@user_bp.route('/stats', methods=['GET'])
@jwt_required()
def get_stats():
    user_id = get_jwt_identity()
    scores = Score.query.filter_by(user_id=user_id).all()
    return jsonify({
        "quizzes_attempted": len(scores),
        "total_score": sum([s.score for s in scores]),
        "avg_score": round(sum([s.score for s in scores])/len(scores), 2) if scores else 0
    })


# @user_bp.route('/export_history', methods=['POST'])
# @jwt_required()
# def export_my_history():
#     from tasks import export_user_history_csv
#     user_id = get_jwt_identity()
#     export_user_history_csv.delay(user_id)
#     return jsonify({"message": "Export started. You will receive an email soon!"})


from flask_jwt_extended import jwt_required, get_jwt_identity
from flask_mail import Message
import io
import csv

from app import db, mail  # Replace with actual imports if needed
from models import User, Score  # Adjust import path as needed


@user_bp.route('/export_history', methods=['POST'])
@jwt_required()
def export_quiz_history():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)

    if not user:
        return jsonify({"error": "User not found."}), 404

    scores = Score.query.filter_by(user_id=user_id).all()

    # Create CSV in-memory
    si = io.StringIO()
    writer = csv.writer(si)
    writer.writerow(['Quiz Title', 'Score', 'Total', 'Submitted At'])

    for s in scores:
        quiz_title = s.quiz.title if s.quiz else "Unknown Quiz"
        writer.writerow([quiz_title, s.score, s.total_scored, s.submitted_at.strftime("%Y-%m-%d %H:%M")])

    # Compose and send email
    msg = Message(
        subject="Your QuizMaster History Export",
        recipients=[user.username],  # assuming username = email
        body=f"Dear {user.full_name},\n\nAttached is your quiz history from QuizMaster.\n\nRegards,\nQuizMaster Team"
    )
    msg.attach("quiz_history.csv", "text/csv", si.getvalue())

    try:
        mail.send(msg)
        return jsonify({"message": "History export sent to your email!"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500





