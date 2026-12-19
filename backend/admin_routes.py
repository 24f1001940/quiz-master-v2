from a import mail  # Adjust as per your structure
from flask import Blueprint, request, jsonify
from models import db, Admin, Subject, Chapter, Quiz, Question, User, Score
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta
import pytz
from flask_jwt_extended import jwt_required, get_jwt_identity
from flask_mail import Message
import io
import csv




admin_bp = Blueprint('admin', __name__, url_prefix='/api/admin')
IST = pytz.timezone("Asia/Kolkata")

# --- Create default admin, if none exists ---
def create_admin():
    if not Admin.query.first():
        new_admin = Admin(
            username="admin@123.com",
            password=generate_password_hash("admin123"),
        )
        db.session.add(new_admin)
        db.session.commit()

# ----------------------------------------
#   SUBJECT ROUTES
# ----------------------------------------
@admin_bp.route('/subjects', methods=['GET'])
def get_subjects():
    subjects = Subject.query.all()
    return jsonify([{
        'id': s.id,
        'name': s.name,
        'description': s.description
    } for s in subjects])

@admin_bp.route('/subjects', methods=['POST'])
def create_subject():
    data = request.get_json()
    if not data or 'name' not in data:
        return jsonify({'error': 'Missing subject name'}), 400

    subject = Subject(
        name=data['name'],
        description=data.get('description', "")
    )
    db.session.add(subject)
    db.session.commit()
    return jsonify({'message': 'Subject created successfully'}), 201

@admin_bp.route('/subjects/<int:id>', methods=['PUT'])
def update_subject(id):
    data = request.get_json()
    subject = Subject.query.get_or_404(id)
    subject.name = data['name']
    subject.description = data.get('description', "")
    db.session.commit()
    return jsonify({'message': 'Subject updated'})

@admin_bp.route('/subjects/<int:id>', methods=['DELETE'])
def delete_subject(id):
    subject = Subject.query.get_or_404(id)
    db.session.delete(subject)
    db.session.commit()
    return jsonify({'message': 'Subject deleted'})

@admin_bp.route('/subjects/with-chapters', methods=['GET'])
def get_subjects_with_chapters():
    try:
        subjects = Subject.query.all()
        data = []
        for subject in subjects:
            subject_data = {
                'id': subject.id,
                'name': subject.name,
                'description': subject.description,
                'chapters': []
            }
            for chapter in subject.chapters:
                chapter_data = {
                    'id': chapter.id,
                    'name': chapter.name,
                    'description': chapter.description,
                    'subject_id': chapter.subject_id,
                    'question_count': chapter.questions.count(),
                    'quizzes': []
                }
                for quiz in chapter.quizzes:
                    chapter_data['quizzes'].append({
                        'id': quiz.id,
                        'title': quiz.title,
                        'date_of_quiz': quiz.date_of_quiz.strftime('%Y-%m-%dT%H:%M:%S%z'),
                        'time_duration': quiz.time_duration,
                    })
                subject_data['chapters'].append(chapter_data)
            data.append(subject_data)
        return jsonify({'subjects': data}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ----------------------------------------
#   CHAPTER ROUTES
# ----------------------------------------
@admin_bp.route('/chapters', methods=['POST'])
def create_chapter():
    data = request.get_json()
    if not data or 'name' not in data or 'subject_id' not in data:
        return jsonify({'error': 'Missing required data'}), 400
    chapter = Chapter(
        name=data['name'],
        subject_id=data['subject_id'],
        description=data.get('description', '')
    )
    db.session.add(chapter)
    db.session.commit()
    return jsonify({'message': 'Chapter added successfully'}), 201

@admin_bp.route('/chapters/<int:id>', methods=['PUT'])
def update_chapter(id):
    data = request.get_json()
    chapter = Chapter.query.get_or_404(id)
    chapter.name = data.get('name', chapter.name)
    chapter.description = data.get('description', chapter.description)
    chapter.subject_id = data.get('subject_id', chapter.subject_id)
    db.session.commit()
    return jsonify({'message': 'Chapter updated successfully'})

@admin_bp.route('/chapters/<int:id>', methods=['DELETE'])
def delete_chapter(id):
    chapter = Chapter.query.get_or_404(id)
    db.session.delete(chapter)
    db.session.commit()
    return jsonify({'message': 'Chapter deleted'})

# ----------------------------------------
#   QUIZ ROUTES (Scheduling support, IST <-> UTC robust)
# ----------------------------------------
# def serialize_quiz(quiz):
#     end_dt = quiz.date_of_quiz + timedelta(minutes=quiz.time_duration)
#     return {
#         'id': quiz.id,
#         'title': quiz.title,
#         'chapter_id': quiz.chapter_id,
#         'date_of_quiz': quiz.date_of_quiz.astimezone(IST).isoformat(),
#         'end_time': end_dt.astimezone(IST).isoformat(),
#         'time_duration': quiz.time_duration
#     }

# @admin_bp.route('/quizzes/<int:id>', methods=['GET'])
# def get_quiz(id):
#     quiz = Quiz.query.get_or_404(id)
#     return jsonify(serialize_quiz(quiz))

@admin_bp.route('/quizzes', methods=['POST'])
def create_quiz():
    data = request.get_json()
    # Expecting date_of_quiz as "YYYY-MM-DDTHH:MM" in IST (from HTML input)
    try:
        local_str = data['date_of_quiz']
        local_dt = IST.localize(datetime.strptime(data['date_of_quiz'], "%Y-%m-%dT%H:%M") )  # Naive -> IST
        utc_dt = local_dt.astimezone(pytz.utc)
    except Exception as e:
        return jsonify({'error':'Invalid datetime format for quiz start','details':str(e)}),400
    quiz = Quiz(
        title=data['title'],
        chapter_id=int(data['chapter_id']),
        date_of_quiz=utc_dt,
        time_duration=int(data['time_duration']),
    )
    db.session.add(quiz)
    db.session.commit()
    return jsonify({'message': 'Quiz created'})

@admin_bp.route('/quizzes/<int:id>', methods=['PUT'])
def update_quiz(id):
    data = request.get_json()
    quiz = Quiz.query.get_or_404(id)
    try:
        local_dt = IST.localize(datetime.strptime(data['date_of_quiz'], '%Y-%m-%dT%H:%M'))
        utc_dt = local_dt.astimezone(pytz.utc)
    except Exception as e:
        return jsonify({'error':'Invalid datetime for update','details':str(e)}),400
    quiz.date_of_quiz = utc_dt
    quiz.title = data['title']
    quiz.chapter_id = data['chapter_id']
    quiz.time_duration = data['time_duration']
    db.session.commit()
    return jsonify({'message': 'Quiz updated'})

@admin_bp.route('/quizzes/<int:id>', methods=['DELETE'])
def delete_quiz(id):
    quiz = Quiz.query.get_or_404(id)
    db.session.delete(quiz)
    db.session.commit()
    return jsonify({'message': 'Quiz deleted'})

@admin_bp.route('/quiz/<int:quiz_id>/questions', methods=['GET'])
def get_questions_for_quiz(quiz_id):
    quiz = Quiz.query.get_or_404(quiz_id)
    questions = Question.query.filter_by(quiz_id=quiz.id).all()
    return jsonify([
        {
            'id': q.id,
            'text': q.text,
            'option_a': q.option_a,
            'option_b': q.option_b,
            'option_c': q.option_c,
            'option_d': q.option_d,
            'correct_option': q.correct_option
        } for q in questions
    ])

# ----------------------------------------
#  QUESTION ROUTES
# ----------------------------------------
@admin_bp.route('/questions', methods=['POST'])
def create_question():
    data = request.get_json()
    question = Question(
        text=data['text'],
        quiz_id=data['quiz_id'],
        option_a=data['option_a'],
        option_b=data['option_b'],
        option_c=data['option_c'],
        option_d=data['option_d'],
        correct_option=data['correct_option'],
        chapter_id=data.get('chapter_id')
    )
    db.session.add(question)
    db.session.commit()
    return jsonify({'message': 'Question created successfully'})

@admin_bp.route('/questions/<int:id>', methods=['PUT'])
def update_question(id):
    data = request.get_json()
    question = Question.query.get_or_404(id)
    question.text = data['text']
    question.option_a = data['option_a']
    question.option_b = data['option_b']
    question.option_c = data['option_c']
    question.option_d = data['option_d']
    question.correct_option = data['correct_option']
    db.session.commit()
    return jsonify({'message': 'Question updated'})

@admin_bp.route('/questions/<int:id>', methods=['DELETE'])
def delete_question(id):
    question = Question.query.get_or_404(id)
    db.session.delete(question)
    db.session.commit()
    return jsonify({'message': 'Question deleted'})

# ----------------------------------------
#   USER ROUTES
# ----------------------------------------
@admin_bp.route('/users', methods=['GET'])
def list_users():
    users = User.query.all()
    return jsonify([{
        'id': u.id,
        'username': u.username,
        'full_name': u.full_name,
        'qualification': u.qualification,
        'dob': u.dob.strftime('%Y-%m-%d'),
        'role': u.role
    } for u in users])

# ----------------------------------------
#   SEARCH
# ----------------------------------------
@admin_bp.route('/search', methods=['GET'])
def search():
    query = request.args.get('q', '').lower()
    users = User.query.filter(User.username.ilike(f'%{query}%')).all()
    subjects = Subject.query.filter(Subject.name.ilike(f'%{query}%')).all()
    quizzes = Quiz.query.filter(Quiz.title.ilike(f'%{query}%')).all()
    return jsonify({
        'users': [{'id': u.id, 'username': u.username} for u in users],
        'subjects': [{'id': s.id, 'name': s.name} for s in subjects],
        'quizzes': [{'id': q.id, 'title': q.title} for q in quizzes]
    })

# ----------------------------------------
#   DASHBOARD SUMMARY
# ----------------------------------------
@admin_bp.route("/summary", methods=["GET"])
def get_summary():
    total_users = User.query.count()
    total_subjects = Subject.query.count()
    total_quizzes = Quiz.query.count()
    total_attempts = Score.query.count()
    return jsonify({
        "total_users": total_users,
        "total_subjects": total_subjects,
        "total_quizzes": total_quizzes,
        "total_attempts": total_attempts
    }), 200




# @admin_bp.route('/export_user_stats', methods=['POST'])
# @jwt_required()
# def export_stats():
#     from tasks import export_all_user_stats_csv
#     admin_email = "pluakalu@gmail.com"
#     export_all_user_stats_csv.delay(admin_email)
#     return jsonify({"message": "Started!"})


@admin_bp.route('/export_user_stats', methods=['POST'])
@jwt_required()
def admin_export_all_users():
    curr_user = User.query.get(get_jwt_identity())


    #   Fetch all scores
    all_scores = Score.query.all()

    #   Create CSV
    si = io.StringIO()
    writer = csv.writer(si)
    writer.writerow(['User Name', 'Email', 'Quiz Title', 'Score', 'Total Score', 'Submitted At'])

    for s in all_scores:
        username = s.user.full_name if s.user else "Unknown User"
        email = s.user.username if s.user else "No Email"
        quiz_title = s.quiz.title if s.quiz else "Unknown Quiz"
        writer.writerow([
            username,
            email,
            quiz_title,
            s.score,
            s.total_scored,
            s.submitted_at.strftime("%Y-%m-%d %H:%M")
        ])

    #   Prepare email
    msg = Message(
        subject="All QuizMaster User Stats Export",
        recipients=["pluakalu@gmail.com"],  # 
        body="Dear Admin,\n\nAttached is the full export of all user quiz statistics.\n\nRegards,\nQuizMaster System"
    )
    msg.attach("all_user_stats.csv", "text/csv", si.getvalue())

    #  Send email
    try:
        mail.send(msg)
        return jsonify({"message": "User stats export emailed to admin!"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
