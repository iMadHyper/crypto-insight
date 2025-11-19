import { useState, useEffect } from 'react'
import type { Crypto } from '../types/cryptos';
import { cryptoApi } from '../api/cryptoApi';
import { Link } from 'react-router-dom';


function CoinsList() {
    const [cryptos, setCryptos] = useState<Crypto[]>([]);

    useEffect(() => {
        cryptoApi.getCryptos().then(setCryptos);
    }, []);

    return (
        <div className='p-5 container'>
            <h1 className='mb-5 text-start'>Coins List</h1>
            <table className="table table-hover">
                <thead className='thead-light'>
                    <tr className='text-start'>
                        <th scope="col">#</th>
                        <th scope="col">Name</th>
                        <th scope="col">Genesis date</th>
                        <th scope="col">Hashing Algorithm</th>
                        <th scope="col" className='text-end'>Max Supply</th>
                    </tr>
                </thead>
                <tbody>
                    {cryptos.map((c) => (
                        <tr className='text-start'>
                            <th scope="row">{c.is_top_100 ? c.market_cap_rank : '-'}</th>
                            <td>
                                <Link to={`/cryptos/${c.id}`}>
                                    <p className='m-0 p-0'>
                                        <img src={c.image} className='list-image me-2'/>
                                        <span>{c.name}</span>
                                    </p>
                                </Link>
                            </td>
                            <td>{c.genesis_date ? c.genesis_date : '-'}</td>
                            <td>{c.hashing_algorithm ? c.hashing_algorithm : '-'}</td>
                            <td className='text-end'>{c.max_supply ? c.max_supply : '-'}</td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
}


export default CoinsList;