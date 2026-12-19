from celery.schedules import crontab

beat_schedule = {
    'send_quiz_reminders_daily': {
        'task': 'tasks.send_daily_quiz_reminders',
        'schedule': crontab(hour=19, minute=0),   # 7pm IST every day
    },
    'send_monthly_reports': {
        'task': 'tasks.send_monthly_reports',
        'schedule': crontab(day_of_month=1, hour=8, minute=0),
    },
}
