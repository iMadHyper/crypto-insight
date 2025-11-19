export interface Price {
    last_updated: string
    current_price: number

    price_change_24h: number
    price_change_percentage_24h: number

    total_volume: number

    market_cap: number
    market_cap_change_24h: number
    market_cap_change_percentage_24h: number

    ath: number
    ath_change_percentage: number
    ath_date: string

    atl: number
    atl_change_percentage: number
    atl_date: string

    low_24h: number
    high_24h: number

    circulating_supply: number;
    total_supply: number | null;
}