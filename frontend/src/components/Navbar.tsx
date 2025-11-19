import { Link } from 'react-router-dom';
import FastAPILogo from '/fastapi-logo.svg';


function Navbar() {
    return (
        <nav className='navbar bg-dark border-bottom border-body navbar-expand-lg' data-bs-theme='dark'>
            <div className='container fs-4'>
                <a className='navbar-brand' href='#'>
                    <img src={FastAPILogo} height='30'/>
                </a>
                <div className='collapse navbar-collapse' id='navbarSupportedContent'>
                    <ul className='navbar-nav me-auto mb-2 mb-lg-0'>
                        <li className='nav-item'>
                            <Link to='/cryptos' className='nav-link'>Cryptos List</Link>
                        </li>
                        <li className='nav-item'>
                            <Link to='/cryptos/markets' className='nav-link'>Cryptos List With Market Data</Link>
                        </li>
                    </ul>
                </div>
            </div>
        </nav>
    );
}


export default Navbar;