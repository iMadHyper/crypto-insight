import type { Price } from "./price";

export interface Crypto {
    id: string;
    genesis_date: string | null;
    hashing_algorithm: string | null;
    symbol: string;
    name: string;
    image: string;
    market_cap_rank: number;
    max_supply: number | null;
    is_top_100: boolean;
}

export interface CryptoHistoricalChart {
    timestamp: string;
    price: number;
    market_cap: number;
    total_volume: number;
}

export interface CryptoWithMarketData extends Crypto, Price {}