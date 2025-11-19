from celery import Celery
from celery.schedules import crontab


celery = Celery(
    'crypto_tasks',
    broker='redis://redis:6379/0',
    backend='redis://redis:6379/1',
    include=[
        'app.tasks.crypto_info',
        'app.tasks.historical_chart',
        'app.tasks.market_data'
    ]
)

celery.conf.beat_schedule = {
    'update_historical_charts_daily': {
        'task': 'tasks.update_historical_charts',
        'schedule': crontab(hour=20, minute=0),  # every 20:00
        'options': {'queue': 'historical_chart'}
    },
    'update_historical_charts_backup': {
        'task': 'tasks.update_historical_charts',
        'schedule': crontab(hour=12, minute=0),  # every 12:00
        'options': {'queue': 'historical_chart'}
    },
    'update_market_data_every_10m': {
        'task': 'tasks.update_market_data',
        'schedule': crontab(minute='*/10'),  # every 10m
        'options': {'queue': 'market_data'}
    },
    'update_cryptos_every_week': {
        'task': 'tasks.update_cryptos',
        'schedule': crontab(day_of_week='mon', hour=16, minute=5),  # every week
        'options': {'queue': 'crypto_data'}
    }
}

celery.conf.timezone = 'UTC'