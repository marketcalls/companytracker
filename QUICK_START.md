# CompanyTracker - Quick Start Guide

## 🚀 How to Run

```bash
# Clone the repository
git clone https://github.com/marketcalls/companytracker.git
cd companytracker

# Install dependencies
pip install -r requirements.txt

# Run the app (recommended)
uvicorn main:app --host 127.0.0.1 --port 8000 --reload

# Or use python directly
python main.py

# Or use the batch file (Windows)
run.bat
```

Then open: **http://127.0.0.1:8000**

---

## 🔍 How to Search

The app has **smart mappings** for popular companies. Just type the name!

### ✅ Examples That Work

**Popular Companies (case-insensitive, with multiple aliases):**
- `reliance`, `ril` → Reliance Industries
- `tcs` → TCS Ltd
- `infosys`, `infy` → Infosys Ltd
- `hdfc bank`, `hdfcbank`, `hdfc` → HDFC Bank
- `icici bank`, `icicibank`, `icici` → ICICI Bank
- `wipro` → Wipro Ltd
- `itc` → ITC Ltd
- `sbi`, `state bank` → State Bank of India
- `airtel`, `bharti airtel` → Bharti Airtel
- `l&t`, `larsen` → Larsen & Toubro
- `asian paints` → Asian Paints
- `maruti`, `maruti suzuki` → Maruti Suzuki
- `titan` → Titan Company
- `hul`, `hindustan unilever` → Hindustan Unilever
- `axis bank`, `axis` → Axis Bank
- `kotak bank`, `kotak` → Kotak Mahindra Bank
- `sun pharma`, `sunpharma` → Sun Pharmaceutical
- `ongc` → Oil & Natural Gas Corporation

**BSE Scrip Codes (always accurate):**
- `500325` → Reliance
- `532540` → TCS
- `500209` → Infosys
- `500180` → HDFC Bank
- `507685` → Wipro
- `500875` → ITC
- `500112` → SBI

---

## 📊 Features

1. **Company Dashboard** - 4 tabs with comprehensive data
   - Overview: OHLC, 52W High/Low
   - Result Calendar: Upcoming earnings
   - Corporate Actions: Dividends, splits, bonuses
   - Announcements: Last 30 days

2. **Market Movers**
   - Top Gainers (Top 50)
   - Top Losers (Top 50)

3. **Real-time BSE Data**
   - Live quotes
   - Volume data
   - Price movements

---

## 💡 Tips

- **Can't find a company?** Use the BSE scrip code (6 digits)
- **Search is case-insensitive** - "RELIANCE", "reliance", "Reliance" all work
- **Check Top Gainers/Losers** from the navigation menu for market overview
- **Each company page shows** Symbol, BSE Code, and ISIN for reference

---

## 🎯 Navigation

- **Home** - Search page
- **Top Gainers** - Market gainers
- **Top Losers** - Market losers
- **Company Page** - Full company analysis

Enjoy tracking! 📈
