# CompanyTracker

A modern, fast, and intuitive stock analysis tool for BSE (Bombay Stock Exchange) India. Built with FastAPI, Tailwind CSS, and DaisyUI.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-green.svg)

## Features

### Company Analysis
- 🔍 **Smart Search**: Company name, symbol, or BSE scrip code (40+ aliases built-in)
- 📊 **Live Stock Quotes**: Real-time OHLC data with 52-week high/low
- 🔖 **ISIN Lookup**: Complete company identification with ISIN numbers
- 📅 **Company Results**: View earnings schedules in company dashboard
- 🎯 **Corporate Actions History**: Last 6 months of dividends, splits, bonuses
- 📰 **Announcements**: Latest 30 days with PDF downloads
- 🔄 **Quick Search**: Sticky search bar on company pages

### Market Overview
- 📈 **Top Gainers**: Top 50 market gainers by percentage
- 📉 **Top Losers**: Top 50 market losers by percentage
- 📅 **Result Calendar**: Dedicated page with date range filtering for all earnings
- 🎯 **Corporate Actions Page**: Comprehensive view with action type filtering
  - Filter by: Dividends, Stock Splits, Bonus Issues, Other
  - Date range selection with quick filters
  - Direct links to company pages

### User Experience
- 🎨 **Modern UI**: Screener.in inspired design with Tailwind CSS + DaisyUI
- ⚡ **Fast**: Optimized with caching for ISIN data
- 📱 **Responsive**: Works on desktop, tablet, and mobile
- 🔗 **Deep Linking**: Share direct links to companies and filtered views

## Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: HTML, Tailwind CSS, DaisyUI, Alpine.js
- **Data Source**: BSE India API
- **Templates**: Jinja2

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/marketcalls/companytracker.git
cd companytracker
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the application
```bash
# Using uvicorn directly (recommended)
uvicorn main:app --host 127.0.0.1 --port 8000 --reload

# Or using the main.py file
python main.py
```

### 4. Open in browser
```
http://127.0.0.1:8000
```

## Usage

1. **Search for a company**: Enter company name, symbol, ISIN or BSE code
2. **View company data**: See live quotes, upcoming results, corporate actions, and announcements
3. **Navigate tabs**: Switch between Overview, Result Calendar, Corporate Actions, and Announcements
4. **Market overview**: Check Top Gainers and Top Losers from the navigation menu

### Search Examples

The app has built-in mappings for popular companies. Here are guaranteed working searches:

**✅ Easy Searches (with built-in mapping):**
- `reliance` or `Reliance`
- `tcs` or `TCS`
- `infosys` or `Infosys`
- `hdfc bank` or `HDFC Bank`
- `wipro` or `Wipro`
- `itc` or `ITC`
- `sbi` or `SBI`
- `l&t` or `Larsen`
- `asian paints`
- `maruti`
- `titan`
- `hul` or `Hindustan Unilever`

**✅ BSE Scrip Codes (always work):**
- `500325` - Reliance Industries
- `532540` - TCS
- `500209` - Infosys
- `500180` - HDFC Bank
- `507685` - Wipro
- `500875` - ITC
- `500112` - State Bank of India

**💡 Pro Tip:** When in doubt, use the BSE scrip code (6-digit number). You can find it on BSE India website.

## Project Structure

```
companytracker/
├── main.py                 # FastAPI application
├── bse_service.py         # BSE API wrapper
├── templates/             # Jinja2 HTML templates
│   ├── base.html
│   ├── index.html
│   └── company.html
├── static/                # Static files (CSS, JS, images)
├── requirements.txt       # Python dependencies
└── .env                  # Configuration
```

## API Endpoints

- `GET /` - Homepage with search
- `POST /search` - Handle search form submission
- `GET /company/{company_name}` - Company dashboard (accepts name, symbol, or scrip code)
- `GET /result-calendar` - Result calendar page with date filtering
- `GET /corporate-actions` - Corporate actions page with type and date filtering
- `GET /gainers` - Top 50 gainers page
- `GET /losers` - Top 50 losers page
- `GET /api/search?q={query}` - Search autocomplete API (JSON)
- `GET /health` - Health check endpoint

## Development

The application runs in development mode with auto-reload enabled.

```bash
uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

### Running Tests

Run test scripts to verify BSE API functionality:

```bash
python test_bse.py
python test_actions.py
python test_isin.py
```

## Data Sources

All data is sourced from **BSE India** via the `bse` Python library (v3.1.0):
- Live quotes and OHLC data
- 52-week high/low tracking
- Corporate actions (dividends, splits, bonuses)
- Company announcements and filings
- Result calendar (earnings schedule)
- Market movers (gainers/losers)
- ISIN and company details

## Disclaimer

This tool is for **educational and informational purposes only**. It is not financial advice. Always do your own research and consult with financial professionals before making investment decisions.

The data is sourced from BSE India and may be delayed or subject to errors. CompanyTracker is not affiliated with BSE India or any stock exchange.

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check [QUICK_START.md](QUICK_START.md) for usage guide
- Review [FEATURES.md](FEATURES.md) for feature documentation

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- BSE India for providing the data API
- FastAPI for the excellent web framework
- Tailwind CSS and DaisyUI for beautiful UI components
- The Python community

---

**Made with ❤️ for traders and investors**
