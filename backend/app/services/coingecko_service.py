import aiohttp
import os

from datetime import datetime, timezone

from app.schemas.coingecko import CoinGeckoMarketData, CoinGeckoCryptoData, CoinGeckoCryptoHistoricalChartData


API_KEY = os.getenv("COINGECKO_API_KEY")
VS_CURRENCY = 'usd'


async def fetch_market_data() -> list[CoinGeckoMarketData]:
    '''
    Returns top 100 cryptos (by capitalization) validated market data from CoinGecko
    '''
    API_URL = 'https://api.coingecko.com/api/v3/coins/markets'
    params = {'vs_currency': VS_CURRENCY}
    headers = {'x-cg-pro-api-key': API_KEY}
    
    async with aiohttp.ClientSession() as session:
        async with session.get(API_URL, params=params, headers=headers) as response:
            if response.status != 200:
                text = await response.text()
                raise Exception(f'CoinGecko API error: {response.status} - {text}')
            
            data = await response.json()
            validated: list[CoinGeckoMarketData] = []

            for item in data:
                try:
                    item['ath_date'] = datetime.fromisoformat(item['ath_date'])
                    item['atl_date'] = datetime.fromisoformat(item['atl_date'])
                    validated.append(CoinGeckoMarketData(**item))
                except Exception as e:
                    print(f'Error validating data {item.get('id')}: {e}')

            return validated
        

async def fetch_crypto_data(crypto_id: str) -> CoinGeckoCryptoData:
    '''
    Returns validated crypto data
    '''
    API_URL = f'https://api.coingecko.com/api/v3/coins/{crypto_id}/'
    headers = {'x-cg-pro-api-key': API_KEY}

    async with aiohttp.ClientSession() as session:
        async with session.get(API_URL, headers=headers) as response:
            if response.status != 200:
                text = await response.text()
                raise Exception(f'CoinGecko API error: {response.status} - {text}')

            data = await response.json()
            data['image'] = data['image']['large']

            validated = CoinGeckoCryptoData(**data, max_supply=data['market_data']['max_supply'])

            return validated
        

async def fetch_historical_chart_data(crypto_id: str) -> list[CoinGeckoCryptoHistoricalChartData]:
    '''
    Returns validated crypto historical chart data for 1 day from current time
    '''
    API_URL = f'https://api.coingecko.com/api/v3/coins/{crypto_id}/market_chart'
    headers = {'x-cg-pro-api-key' : API_KEY}
    params = {'vs_currency': VS_CURRENCY, 'days': 1}

    async with aiohttp.ClientSession() as session:
        async with session.get(API_URL, params=params, headers=headers) as response:
            if response.status != 200:
                text = await response.text()
                raise Exception(f'CoinGecko API error: {response.status} - {text}')
            
            data = await response.json()

            validated: list[CoinGeckoCryptoHistoricalChartData] = []

            for i in range(len(data['prices'])):
                timestamp_ms = data['prices'][i][0]
                dt = datetime.fromtimestamp(timestamp_ms / 1000, tz=timezone.utc)

                item = CoinGeckoCryptoHistoricalChartData(
                    crypto_id=crypto_id, 
                    timestamp=dt, 
                    price=data['prices'][i][1], 
                    market_cap=data['market_caps'][i][1], 
                    total_volume=data['total_volumes'][i][1]
                )
                validated.append(item)

            return validated