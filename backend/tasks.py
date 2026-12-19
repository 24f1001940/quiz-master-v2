from celery_worker import celery
from models import db, User, Quiz, Score
from flask_mail import Message
from app import mail
import pandas as pd
import os, pytz
from datetime import datetime
from jinja2 import Template

IST = pytz.timezone("Asia/Kolkata")

@celery.task
def send_daily_quiz_reminders():
    now_ist = datetime.now(IST)
    today_ist = now_ist.date()
    quizzes = Quiz.query.filter(Quiz.date_of_quiz >= datetime.utcnow()).all()
    for user in User.query.all():
        user_quizzes = [
            q for q in quizzes if not Score.query.filter_by(user_id=user.id, quiz_id=q.id).first()
        ]
        if user_quizzes:
            for quiz in user_quizzes:
                quiz_time = quiz.date_of_quiz.astimezone(IST).strftime("%d %b %Y, %H:%M IST")
                msg_text = f"Hi {user.full_name}, you have an upcoming quiz '{quiz.title}' on {quiz_time}! Don't forget to attempt it."
                msg = Message(
                    subject=f"Quiz Reminder: {quiz.title}",
                    recipients=[user.username],
                    body=msg_text
                )
                with mail.connect() as conn:
                    conn.send(msg)
            # For Google Chat: use requests.post(webhook_url, json={"text": msg_text})

@celery.task
def send_monthly_reports():
    now = datetime.now(IST)
    last_month = now.month - 1 or 12
    year = now.year if now.month != 1 else now.year - 1
    for user in User.query.all():
        scores = Score.query.filter(
            db.extract('year', Score.submitted_at) == year,
            db.extract('month', Score.submitted_at) == last_month,
            Score.user_id == user.id
        ).all()
        total_quiz = len(scores)
        if total_quiz == 0:
            continue
        avg_score = sum(s.score for s in scores) / total_quiz
        all_scores = Score.query.filter(
            db.extract('year', Score.submitted_at) == year,
            db.extract('month', Score.submitted_at) == last_month
        ).all()
        user_total = sum(s.score for s in scores)
        ranks = sorted(
            {s.user_id: sum(ss.score for ss in all_scores if ss.user_id == s.user_id) for s in all_scores}.items(),
            key=lambda tup: -tup[1])
        rank = [uid for uid, tscore in ranks].index(user.id) + 1
        body = Template("""
            <h2>Hi {{user}}, here is your {{month}} activity report</h2>
            <p>You attempted {{total_quiz}} quiz(zes) last month.</p>
            <ul>
              {% for s in scores %}
                <li>
                  <b>{{s.quiz.title}}</b> — {{s.score}} / {{s.total_scored}} ({{s.submitted_at.strftime('%d-%b')}})
                </li>
              {% endfor %}
            </ul>
            <b>Average score:</b> {{avg_score}}<br>
            <b>Your rank:</b> {{rank}} <br>
        """).render(
            user=user.full_name,
            scores=scores,
            total_quiz=total_quiz,
            avg_score=round(avg_score, 2),
            rank=rank,
            month=datetime(year, last_month, 1).strftime('%B')
        )
        msg = Message(
            subject=f"Your {datetime(year, last_month, 1).strftime('%B')} Quiz Activity Report",
            recipients=[user.username],
            html=body
        )
        with mail.connect() as conn:
            conn.send(msg)

@celery.task
def export_user_history_csv(user_id):
    scores = Score.query.filter_by(user_id=user_id).all()
    rows = []
    for s in scores:
        rows.append(dict(
            quiz_id=s.quiz_id,
            quiz_title=s.quiz.title,
            chapter_id=s.quiz.chapter_id,
            date_of_quiz=s.quiz.date_of_quiz.strftime("%Y-%m-%d %H:%M"),
            score=s.score,
            total=s.total_scored,
            remarks=getattr(s, "remarks", ""),
            submitted_at=s.submitted_at.strftime("%Y-%m-%d %H:%M"),
        ))
    df = pd.DataFrame(rows)
    filename = f"user_{user_id}_history_{datetime.utcnow().strftime('%Y%m%d%H%M%S')}.csv"
    os.makedirs("exports", exist_ok=True)
    path = os.path.join("exports", filename)
    df.to_csv(path, index=False)
    user = User.query.get(user_id)
    msg = Message(
        subject="Your Quiz History Export",
        recipients=[user.username],
        body="Here is your quiz history as requested."
    )
    with open(path, "rb") as fp:
        msg.attach(filename, "text/csv", fp.read())
    with mail.connect() as conn:
        conn.send(msg)

@celery.task
def export_all_user_stats_csv(admin_email):
    users = User.query.all()
    rows = []
    for u in users:
        scores = Score.query.filter_by(user_id=u.id).all()
        total_taken = len(scores)
        avg_score = round(sum(s.score for s in scores)/total_taken, 2) if total_taken else 0
        rows.append(dict(
            user_id=u.id,
            user_name=u.full_name,
            user_email=u.username,
            quizzes_taken=total_taken,
            avg_score=avg_score,
            latest_score=scores[0].score if scores else "",
        ))
    df = pd.DataFrame(rows)
    filename = f"all_user_stats_{datetime.utcnow().strftime('%Y%m%d%H%M%S')}.csv"
    os.makedirs("exports", exist_ok=True)
    path = os.path.join("exports", filename)
    df.to_csv(path, index=False)
    msg = Message(
        subject="All User Performance Export",
        recipients=[admin_email],
        body="All user quiz stats as requested."
    )
    with open(path, "rb") as fp:
        msg.attach(filename, "text/csv", fp.read())
    with mail.connect() as conn:
        conn.send(msg)
