from asgiref.sync import async_to_sync

from app.celery_app import celery

from app.services import crypto_service


REQUESTS_DELAY = 60 # 1 minute


@celery.task(name='tasks.update_cryptos')
def update_cryptos():
    print('🚀 Start updating cryptos')
    async_to_sync(crypto_service.process_cryptos_data)()
    print('✅ Finished cryptos update')