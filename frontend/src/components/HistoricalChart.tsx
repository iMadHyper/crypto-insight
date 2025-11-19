import { useState } from "react";
import { Line } from "react-chartjs-2";
import type { CryptoHistoricalChart } from "../types/cryptos";
import { formatDateTime } from "../utils/formatDate";
import {
    Chart as ChartJS,
    LineElement,
    PointElement,
    CategoryScale,
    LinearScale,
    Tooltip,
    Legend,
} from "chart.js";

ChartJS.register(LineElement, PointElement, CategoryScale, LinearScale, Tooltip, Legend);

interface Props {
    data: CryptoHistoricalChart[];
}

export function HistoricalChart({ data }: Props) {
    const [metric, setMetric] = useState<"price" | "market_cap">("price");

    //   const labels = data.map((d) => formatDateTime(d.timestamp));
    //   const values = data.map((d) => (metric === "price" ? formatCurrency(d.price) : formatCurrency(d.market_cap)));

    const labels = data.map((d) => formatDateTime(d.timestamp));
    const values = data.map((d) => (metric === "price" ? d.price : d.market_cap));

    const chartData = {
        labels,
        datasets: [
            {
                label: metric === "price" ? "Price (USD)" : "Market Cap (USD)",
                data: values,
                borderColor: "rgba(75, 192, 91, 1)",
                backgroundColor: "rgba(75, 192, 91, 0.2)",
                tension: 0.3,
            },
        ],
    };

    const options = {
        responsive: true,
        plugins: {
            legend: { display: true },
            tooltip: {
                callbacks: {
                    label: (context: any) => {
                        const val = context.parsed.y;
                        return val.toLocaleString("en-US", { maximumFractionDigits: 2 });
                    },
                },
            },
        },
        scales: {
            x: { reverse: true, title: { display: true, text: "Date" } },
            y: { title: { display: true, text: metric === "price" ? "Price" : "Market Cap" } },
        },
    };

    return (
        <div className="w-full">
            <div className="btn-group border" role="group">
                <button onClick={() => setMetric("price")} className="btn btn-light">
                    Price
                </button>
                <button onClick={() => setMetric("market_cap")} className="btn btn-light">
                    Market Cap
                </button>
            </div>
            <Line data={chartData} options={options} />
        </div>
    );
}