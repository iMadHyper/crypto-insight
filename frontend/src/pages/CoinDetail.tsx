import { useState, useEffect } from 'react'
import { useParams } from "react-router-dom";
import type { CryptoWithMarketData, CryptoHistoricalChart } from '../types/cryptos';
import { cryptoApi } from '../api/cryptoApi';
import { formatCurrency } from '../utils/formatCurrency';
import { HistoricalChart } from '../components/HistoricalChart';


function CryptoDetail() {
    const { id } = useParams<{ id: string }>();
    const [cryptoMarketData, setCryptoMarketData] = useState<CryptoWithMarketData>();
    const [cryptoHistoricalChart, setCryptoHistoricalChart] = useState<CryptoHistoricalChart[]>([]);

    useEffect(() => {
        if (!id) return;
        cryptoApi.getCryptoWithMarketData(id).then(setCryptoMarketData);
        cryptoApi.getCryptoHistoricalChartData(id).then(setCryptoHistoricalChart);
    }, [id]);

    return (
        <>
            <div className='container py-5'>
                <div className='container-fluid row'>
                    <div className='col-4'>
                        {cryptoMarketData ? (
                            <>
                                <p className='p-0 mb-2 fs-3'>
                                    <img src={cryptoMarketData.image} height='30' className='me-2'/>
                                    <span className='fw-bold me-2'>{cryptoMarketData.name}</span>
                                    <span className='text-secondary me-2'>{cryptoMarketData.symbol}</span>
                                    <span className='text-secondary'>{cryptoMarketData.market_cap_rank ? `#${cryptoMarketData.market_cap_rank}` : '-'}</span>
                                </p>
                                <p className='p-0 mb-2 fs-2'>
                                    <span className='fs-bold me-2'>{formatCurrency(cryptoMarketData.current_price)}</span>
                                    {cryptoMarketData.price_change_percentage_24h == 0 ? 
                                        <span className='text-secondary'>{cryptoMarketData.price_change_percentage_24h}%</span> :
                                     cryptoMarketData.price_change_percentage_24h > 0 ? (
                                        <span className='text-success'>+{cryptoMarketData.price_change_percentage_24h}%</span>
                                    ) : (
                                        <span className='text-danger'>{cryptoMarketData.price_change_percentage_24h}%</span>
                                    )}
                                </p>
                                <table className="table table-hover">
                                    <tbody>
                                        <tr className='text-start'>
                                            <td>
                                                Genesis Date
                                            </td>
                                            <td className='text-end'>{cryptoMarketData.genesis_date ? cryptoMarketData.genesis_date : '-'}</td>
                                        </tr>
                                        <tr className='text-start'>
                                            <td>
                                                Hashing Algorithm
                                            </td>
                                            <td className='text-end'>{cryptoMarketData.hashing_algorithm ? cryptoMarketData.hashing_algorithm : '-'}</td>
                                        </tr>
                                        <tr className='text-start'>
                                            <td>
                                                Market Cap
                                            </td>
                                            <td className='text-end'>{formatCurrency(cryptoMarketData.market_cap)}</td>
                                        </tr>
                                        <tr className='text-start'>
                                            <td>
                                                Circulating Supply
                                            </td>
                                            <td className='text-end'>{formatCurrency(cryptoMarketData.circulating_supply)}</td>
                                        </tr>
                                        <tr className='text-start'>
                                            <td>
                                                Total Supply
                                            </td>
                                            <td className='text-end'>{cryptoMarketData.total_supply ? formatCurrency(cryptoMarketData.total_supply) : '-'}</td>
                                        </tr>
                                        <tr className='text-start'>
                                            <td>
                                                Max Supply
                                            </td>
                                            <td className='text-end'>{cryptoMarketData.max_supply ? formatCurrency(cryptoMarketData.max_supply) : '-'}</td>
                                        </tr>
                                    </tbody>
                                </table>
                            </>
                        ) : (
                            <div>Loading ...</div>
                        )}
                    </div>

                    <div className='col-8'>
                        <h2>Historical Chart Data</h2>
                        <HistoricalChart data={cryptoHistoricalChart}/>
                    </div>
                </div>
            </div>
        </>
    );
}


export default CryptoDetail;