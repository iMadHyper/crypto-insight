import axiosClient from "./axiosClient";
import type { Crypto, CryptoHistoricalChart, CryptoWithMarketData } from "../types/cryptos";


export const cryptoApi = {
    async getCrypto(id: string): Promise<Crypto> {
        const respone = await axiosClient.get(`/cryptos/${id}`);
        return respone.data;
    },

    async getCryptoWithMarketData(id: string): Promise<CryptoWithMarketData> {
        const respone = await axiosClient.get(`/cryptos/${id}/markets`);
        return respone.data;
    },

    async getCryptos(): Promise<Crypto[]> {
        const response = await axiosClient.get('/cryptos/');
        return response.data;
    },

    async getCryptosWithMarketData(): Promise<CryptoWithMarketData[]> {
        const response = await axiosClient.get('/cryptos/markets');
        return response.data;
    },

    async getCryptoHistoricalChartData(id: string): Promise<CryptoHistoricalChart[]> {
        const response = await axiosClient.get(`/cryptos/${id}/historical_chart`)
        return response.data;
    }
}