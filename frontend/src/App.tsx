import './App.css';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import CoinsList from './pages/CoinsList';
import CoinsListWithMarketData from './pages/CoinsListWithMarketData';
import Navbar from './components/Navbar';
import CoinDetail from './pages/CoinDetail';

function App() {
    return (
        <BrowserRouter>
            <Navbar />

            <Routes>
                <Route path="/cryptos" element={<CoinsList />} />
                <Route path="/cryptos/:id" element={<CoinDetail />} />
                <Route path="/cryptos/markets" element={<CoinsListWithMarketData />} />
            </Routes>
        </BrowserRouter>
    )
}

export default App
