import { useState, useEffect } from 'react'
import type { CryptoWithMarketData } from '../types/cryptos';
import { cryptoApi } from '../api/cryptoApi';


function CoinsListWithMarketData() {
    const [cryptos, setCryptos] = useState<CryptoWithMarketData[]>([]);

    useEffect(() => {
        cryptoApi.getCryptosWithMarketData().then(setCryptos);
    }, []);

    return (
        <>
            <div className='p-5 container'>
                <h1 className='mb-5 text-start'>Coins List With Market Data</h1>
                <table className="table table-hover">
                    <thead className='thead-light'>
                        <tr className='text-start'>
                            <th scope="col">#</th>
                            <th scope="col">Name</th>
                            <th scope="col">Price</th>
                            <th scope="col">Price Change % 24h</th>
                            <th scope="col">Total Volume</th>
                            <th scope="col" className='text-end'>Circulating Supply</th>
                        </tr>
                    </thead>
                    <tbody>
                        {cryptos.map((c) => (
                            <tr className='text-start'>
                                <th scope="row">{c.is_top_100 ? c.market_cap_rank : '-'}</th>
                                <td>
                                    <p className='m-0 p-0'>
                                        <img src={c.image} className='list-image me-2' />
                                        <span>{c.name}</span>
                                    </p>
                                </td>
                                <td>
                                    <div>
                                        <div>{c.last_updated}</div>
                                        <div>{c.current_price}</div>
                                    </div>
                                </td>
                                <td>{c.price_change_percentage_24h}</td>
                                <td>{c.total_volume}</td>
                                <td className='text-end'>{c.circulating_supply}</td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </>
    );
}


export default CoinsListWithMarketData