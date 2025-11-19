from asgiref.sync import async_to_sync

from app.celery_app import celery

from app.services import historical_chart_service


@celery.task(name='tasks.update_historical_charts')
def update_historical_charts():
    print('🚀 Start updating historical charts')
    async_to_sync(historical_chart_service.process_historical_charts)()
    print('✅ Finished historical chart update')