"""
BSE Service - Wrapper for BSE API calls
Updated to use getScripCode() instead of lookup() for better compatibility
"""
from typing import Optional, Dict, Any, List
from datetime import datetime, timedelta
from bse import BSE


class BSEService:
    """Service class to interact with BSE API"""

    def __init__(self):
        self.bse = None
        self.download_folder = './'
        self._securities_cache = None

    def __enter__(self):
        self.bse = BSE(download_folder=self.download_folder).__enter__()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.bse:
            self.bse.__exit__(exc_type, exc_val, exc_tb)

    def _get_securities_list(self):
        """Get cached securities list with ISIN data"""
        if self._securities_cache is None:
            try:
                self._securities_cache = self.bse.listSecurities()
            except Exception as e:
                print(f"Error loading securities list: {e}")
                self._securities_cache = []
        return self._securities_cache

    def get_isin(self, scrip_code: str) -> Optional[str]:
        """Get ISIN number for a scrip code"""
        try:
            securities = self._get_securities_list()
            for sec in securities:
                if str(sec.get('SCRIP_CD', '')) == str(scrip_code):
                    return sec.get('ISIN_NUMBER', 'N/A')
            return 'N/A'
        except Exception as e:
            print(f"Error getting ISIN: {e}")
            return 'N/A'

    def get_scrip_code(self, company_name: str) -> Optional[str]:
        """Get BSE scrip code for a company using getScripCode()"""
        try:
            return self.bse.getScripCode(company_name)
        except Exception as e:
            print(f"Error getting scrip code: {e}")
            return None

    def get_scrip_name(self, scrip_code: str) -> Optional[str]:
        """Get stock symbol name for BSE scrip code"""
        try:
            return self.bse.getScripName(scrip_code)
        except Exception as e:
            print(f"Error getting scrip name: {e}")
            return None

    def get_quote(self, scrip_code: str) -> Dict[str, Any]:
        """Get OHLC quote data for a company"""
        try:
            quote = self.bse.quote(scrip_code)

            # Get 52-week high/low data
            weekly_data = {}
            try:
                weekly_data = self.bse.quoteWeeklyHL(scrip_code)
            except Exception as e:
                print(f"Error getting weekly data: {e}")

            # Map BSE API keys to our template keys
            if quote:
                return {
                    'currentValue': quote.get('LTP'),
                    'openValue': quote.get('Open'),
                    'dayHigh': quote.get('High'),
                    'dayLow': quote.get('Low'),
                    'previousClose': quote.get('PrevClose'),
                    'wkhi52': weekly_data.get('fifty2WeekHigh', 'N/A'),
                    'wklo52': weekly_data.get('fifty2WeekLow', 'N/A')
                }
            return {}
        except Exception as e:
            print(f"Error getting quote: {e}")
            return {}

    def get_corporate_actions(self, scripcode: Optional[str] = None, from_date: Optional[datetime] = None,
                             to_date: Optional[datetime] = None) -> List[Dict[str, Any]]:
        """Get corporate actions for a company or all companies"""
        try:
            if scripcode:
                # Get actions for specific company
                if from_date and to_date:
                    return self.bse.actions(scripcode=scripcode, from_date=from_date, to_date=to_date)
                return self.bse.actions(scripcode=scripcode)
            else:
                # Get all corporate actions (no scripcode specified)
                if from_date and to_date:
                    return self.bse.actions(from_date=from_date, to_date=to_date)
                return self.bse.actions()
        except Exception as e:
            print(f"Error getting corporate actions: {e}")
            return []

    def get_announcements(self, scripcode: Optional[str] = None, page_no: int = 1,
                         from_date: Optional[datetime] = None,
                         to_date: Optional[datetime] = None) -> Dict[str, Any]:
        """Get company announcements"""
        try:
            if scripcode:
                return self.bse.announcements(scripcode=scripcode, page_no=page_no,
                                            from_date=from_date, to_date=to_date)
            return self.bse.announcements(page_no=page_no, from_date=from_date, to_date=to_date)
        except Exception as e:
            print(f"Error getting announcements: {e}")
            return {"Table": [], "Table1": [{"ROWCNT": 0}]}

    def get_result_calendar(self, from_date: Optional[datetime] = None,
                          to_date: Optional[datetime] = None,
                          scripcode: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get result calendar"""
        try:
            if scripcode:
                return self.bse.resultCalendar(scripcode=scripcode, from_date=from_date, to_date=to_date)
            if from_date and to_date:
                return self.bse.resultCalendar(from_date=from_date, to_date=to_date)
            return self.bse.resultCalendar()
        except Exception as e:
            print(f"Error getting result calendar: {e}")
            return []

    def get_top_gainers(self, by: str = 'all') -> List[Dict[str, Any]]:
        """Get top gainers"""
        try:
            return self.bse.gainers(by=by)
        except Exception as e:
            print(f"Error getting gainers: {e}")
            return []

    def get_top_losers(self, by: str = 'all') -> List[Dict[str, Any]]:
        """Get top losers"""
        try:
            return self.bse.losers(by=by)
        except Exception as e:
            print(f"Error getting losers: {e}")
            return []

    def get_company_data(self, search_text: str) -> Dict[str, Any]:
        """Get comprehensive company data using getScripCode"""

        # Common company name to BSE code mapping (fallback)
        common_mappings = {
            # Reliance
            'reliance': 'RELIANCE',
            'reliance industries': 'RELIANCE',
            'ril': 'RELIANCE',

            # TCS
            'tcs': 'TCS',
            'tata consultancy': 'TCS',

            # Infosys
            'infosys': 'INFY',
            'infy': 'INFY',

            # HDFC Bank
            'hdfc bank': 'HDFCBANK',
            'hdfcbank': 'HDFCBANK',
            'hdfc': 'HDFCBANK',

            # ICICI Bank
            'icici bank': 'ICICIBANK',
            'icicibank': 'ICICIBANK',
            'icici': 'ICICIBANK',

            # Wipro
            'wipro': 'WIPRO',

            # Bharti Airtel
            'bharti airtel': 'BHARTIARTL',
            'airtel': 'BHARTIARTL',
            'bharti': 'BHARTIARTL',

            # ITC
            'itc': 'ITC',

            # SBI
            'sbi': 'SBIN',
            'state bank': 'SBIN',
            'state bank of india': 'SBIN',

            # L&T
            'larsen': 'LT',
            'l&t': 'LT',
            'larsen toubro': 'LT',

            # Asian Paints
            'asian paints': 'ASIANPAINT',

            # Maruti
            'maruti': 'MARUTI',
            'maruti suzuki': 'MARUTI',

            # Titan
            'titan': 'TITAN',

            # Bajaj Finance
            'bajaj finance': 'BAJFINANCE',

            # HUL
            'hul': 'HINDUNILVR',
            'hindustan unilever': 'HINDUNILVR',

            # Axis Bank
            'axis bank': 'AXISBANK',
            'axis': 'AXISBANK',

            # Kotak Bank
            'kotak bank': 'KOTAKBANK',
            'kotak': 'KOTAKBANK',

            # Sun Pharma
            'sun pharma': 'SUNPHARMA',
            'sunpharma': 'SUNPHARMA',

            # ONGC
            'ongc': 'ONGC',
        }

        # Get the search term to use
        search_lower = search_text.lower().strip()
        search_term = common_mappings.get(search_lower, search_text)

        # Try to get scrip code
        scrip_code = self.get_scrip_code(search_term)

        if not scrip_code:
            # If still not found, try with the original search text
            scrip_code = self.get_scrip_code(search_text)

        if not scrip_code:
            return {
                "error": f"Company '{search_text}' not found. Try: 'TCS', 'RELIANCE', 'INFY', 'HDFCBANK' or BSE code like '532540'",
                "scrip_code": None,
                "symbol": None
            }

        # Get company name from scrip code
        symbol = self.get_scrip_name(scrip_code)
        company_name = symbol if symbol else search_text

        # Get all data
        quote_data = self.get_quote(scrip_code)

        # Get ISIN from securities list
        isin = self.get_isin(scrip_code)

        # Get corporate actions - try upcoming first, then last 6 months if none found
        from_date = datetime.now()
        to_date = from_date + timedelta(days=60)
        actions_data = self.get_corporate_actions(scrip_code, from_date, to_date)

        # If no upcoming actions, get last 6 months
        if not actions_data:
            from_date_past = datetime.now() - timedelta(days=180)
            to_date_past = datetime.now()
            actions_data = self.get_corporate_actions(scrip_code, from_date_past, to_date_past)

        # Get result calendar for next 60 days
        result_calendar = self.get_result_calendar(from_date, to_date, scripcode=scrip_code)

        # Get announcements for this company (last 30 days)
        ann_from_date = datetime.now() - timedelta(days=30)
        ann_to_date = datetime.now()
        announcements_data = self.get_announcements(scripcode=scrip_code,
                                                    from_date=ann_from_date,
                                                    to_date=ann_to_date)

        return {
            "company_name": company_name,
            "scrip_code": scrip_code,
            "symbol": symbol,
            "isin": isin,  # Fetched from listSecurities()
            "quote": quote_data,
            "corporate_actions": actions_data,
            "upcoming_results": result_calendar,
            "announcements": announcements_data.get("Table", [])[:10],
            "total_announcements": announcements_data.get("Table1", [{}])[0].get("ROWCNT", 0),
            "error": None
        }


def search_companies(query: str) -> List[Dict[str, str]]:
    """
    Search for companies
    Returns list of suggestions with name and symbol
    """
    # Popular companies for autocomplete
    popular = [
        {"name": "Reliance Industries", "symbol": "RELIANCE"},
        {"name": "TCS Ltd", "symbol": "TCS"},
        {"name": "Infosys Ltd", "symbol": "INFY"},
        {"name": "HDFC Bank", "symbol": "HDFCBANK"},
        {"name": "ICICI Bank", "symbol": "ICICIBANK"},
        {"name": "Wipro Ltd", "symbol": "WIPRO"},
        {"name": "ITC Ltd", "symbol": "ITC"},
        {"name": "State Bank of India", "symbol": "SBIN"},
        {"name": "Bharti Airtel", "symbol": "BHARTIARTL"},
        {"name": "HCL Technologies", "symbol": "HCLTECH"}
    ]

    if not query or len(query) < 2:
        return popular

    # Filter by query
    query_lower = query.lower()
    matches = [c for c in popular if query_lower in c["name"].lower() or query_lower in c["symbol"].lower()]

    return matches if matches else popular[:5]
