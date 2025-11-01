"""
CompanyTracker - FastAPI Application
Stock analysis tool using BSE data
"""
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from datetime import datetime
import os
from dotenv import load_dotenv
from bse_service import BSEService, search_companies

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title=os.getenv("APP_NAME", "CompanyTracker"),
    version=os.getenv("APP_VERSION", "1.0.0")
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Setup Jinja2 templates
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Homepage with company search"""
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "app_name": os.getenv("APP_NAME", "CompanyTracker")
        }
    )


@app.post("/search")
async def search(company: str = Form(...)):
    """Handle company search form submission"""
    return RedirectResponse(url=f"/company/{company}", status_code=303)


@app.get("/company/{company_name}", response_class=HTMLResponse)
async def company_dashboard(request: Request, company_name: str):
    """Company dashboard with all information"""

    with BSEService() as bse_service:
        company_data = bse_service.get_company_data(company_name)

    # DEBUG: Log what data we have
    print("\n" + "="*60)
    print(f"DEBUG: Company Dashboard for '{company_name}'")
    print("="*60)
    print(f"Scrip Code: {company_data.get('scrip_code')}")
    print(f"Symbol: {company_data.get('symbol')}")
    print(f"Corporate Actions: {len(company_data.get('corporate_actions', []))} items")
    print(f"Announcements: {len(company_data.get('announcements', []))} items")
    print(f"Upcoming Results: {len(company_data.get('upcoming_results', []))} items")
    print(f"Quote Data: {bool(company_data.get('quote'))}")

    if company_data.get('corporate_actions'):
        print(f"First Corporate Action: {company_data['corporate_actions'][0]}")

    if company_data.get('announcements'):
        print(f"First Announcement: {company_data['announcements'][0]}")

    print("="*60 + "\n")

    # Add current date for display
    company_data["current_date"] = datetime.now().strftime("%d %b %Y")

    return templates.TemplateResponse(
        "company.html",
        {
            "request": request,
            "data": company_data,
            "company_name": company_name
        }
    )


@app.get("/gainers", response_class=HTMLResponse)
async def top_gainers(request: Request):
    """Top gainers page"""
    with BSEService() as bse_service:
        gainers = bse_service.get_top_gainers(by='all')

    return templates.TemplateResponse(
        "market.html",
        {
            "request": request,
            "data": gainers[:50],  # Top 50
            "title": "Top Gainers",
            "type": "gainers"
        }
    )


@app.get("/losers", response_class=HTMLResponse)
async def top_losers(request: Request):
    """Top losers page"""
    with BSEService() as bse_service:
        losers = bse_service.get_top_losers(by='all')

    return templates.TemplateResponse(
        "market.html",
        {
            "request": request,
            "data": losers[:50],  # Top 50
            "title": "Top Losers",
            "type": "losers"
        }
    )


@app.get("/result-calendar", response_class=HTMLResponse)
async def result_calendar(request: Request, from_date: str = None, to_date: str = None):
    """Result calendar page with date filtering"""
    from datetime import timedelta

    # Default date range: today to next 30 days
    if not from_date:
        from_date = datetime.now().strftime("%Y-%m-%d")
    if not to_date:
        to_date = (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")

    # Parse dates
    from_date_obj = datetime.strptime(from_date, "%Y-%m-%d")
    to_date_obj = datetime.strptime(to_date, "%Y-%m-%d")

    # Get result calendar from BSE
    with BSEService() as bse_service:
        results = bse_service.get_result_calendar(from_date=from_date_obj, to_date=to_date_obj)

    # Calculate quick filter dates
    today = datetime.now().strftime("%Y-%m-%d")
    next_7_days = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")
    next_30_days = (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")
    next_60_days = (datetime.now() + timedelta(days=60)).strftime("%Y-%m-%d")

    return templates.TemplateResponse(
        "result_calendar.html",
        {
            "request": request,
            "results": results,
            "from_date": from_date,
            "to_date": to_date,
            "today": today,
            "next_7_days": next_7_days,
            "next_30_days": next_30_days,
            "next_60_days": next_60_days
        }
    )


@app.get("/corporate-actions", response_class=HTMLResponse)
async def corporate_actions(request: Request, from_date: str = None, to_date: str = None):
    """Corporate actions page with date filtering"""
    from datetime import timedelta

    # Default date range: last 30 days to next 60 days
    if not from_date:
        from_date = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
    if not to_date:
        to_date = (datetime.now() + timedelta(days=60)).strftime("%Y-%m-%d")

    # Parse dates
    from_date_obj = datetime.strptime(from_date, "%Y-%m-%d")
    to_date_obj = datetime.strptime(to_date, "%Y-%m-%d")

    # Get corporate actions from BSE
    with BSEService() as bse_service:
        all_actions = bse_service.get_corporate_actions(scripcode=None, from_date=from_date_obj, to_date=to_date_obj)

    # Filter actions by Ex-Date (BSE API doesn't filter properly, so we do it here)
    filtered_actions = []
    for action in all_actions:
        try:
            # Parse Ex_date (format: "31 Oct 2025")
            ex_date_str = action.get('Ex_date', '')
            if ex_date_str:
                ex_date_obj = datetime.strptime(ex_date_str, "%d %b %Y")
                # Check if Ex-Date is within the requested range
                if from_date_obj <= ex_date_obj <= to_date_obj:
                    filtered_actions.append(action)
        except Exception as e:
            # If parsing fails, skip this action
            print(f"Error parsing Ex_date '{ex_date_str}': {e}")
            continue

    # Calculate quick filter dates
    today = datetime.now().strftime("%Y-%m-%d")
    last_30_days = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
    last_90_days = (datetime.now() - timedelta(days=90)).strftime("%Y-%m-%d")
    next_60_days = (datetime.now() + timedelta(days=60)).strftime("%Y-%m-%d")

    return templates.TemplateResponse(
        "corporate_actions.html",
        {
            "request": request,
            "actions": filtered_actions,
            "from_date": from_date,
            "to_date": to_date,
            "today": today,
            "last_30_days": last_30_days,
            "last_90_days": last_90_days,
            "next_60_days": next_60_days
        }
    )


@app.get("/api/search")
async def api_search(q: str = ""):
    """API endpoint for company search autocomplete"""
    results = search_companies(q)
    return {"suggestions": results}


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "app": os.getenv("APP_NAME", "CompanyTracker"),
        "version": os.getenv("APP_VERSION", "1.0.0")
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
