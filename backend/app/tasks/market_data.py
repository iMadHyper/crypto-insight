from asgiref.sync import async_to_sync

from app.celery_app import celery

from app.services import crypto_service


@celery.task(name='tasks.update_market_data')
def update_market_data():
    print('🚀 Start updating market data')
    async_to_sync(crypto_service.process_market_data)()
    print('✅ Finished market data update')