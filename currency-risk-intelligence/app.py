"""
FastAPI Web Server for Currency Risk Intelligence

Provides a REST API and serves the HTML web interface for the 3-agent
currency analysis system.
"""

import asyncio
import os
import json
from datetime import datetime, timedelta
from typing import Dict, Any

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel
from dotenv import load_dotenv

from exchange_api import ExchangeRateAPI
from agents import run_currency_agents
from report_writer import save_report, format_timestamp


# Load environment
load_dotenv()
api_key = os.getenv("EXCHANGERATE_API_KEY")

if not api_key:
    print("⚠️  WARNING: EXCHANGERATE_API_KEY not found in .env")
    print("The web interface will start, but API calls will fail.")
    print("Add your API key to .env file to enable full functionality.")

# Create FastAPI app
app = FastAPI(
    title="Currency Risk Intelligence",
    description="3-Agent Exchange Rate Analysis System",
    version="1.0.0"
)

# Request/Response Models
class AnalysisRequest(BaseModel):
    """Request model for currency analysis."""
    base_currency: str = "USD"
    target_currencies: list[str] = ["EUR", "GBP", "GHS", "JPY", "NGN"]
    amount: float = 1000.0
    start_date: str = None
    end_date: str = None

    class Config:
        json_schema_extra = {
            "example": {
                "base_currency": "USD",
                "target_currencies": ["EUR", "GBP", "JPY"],
                "amount": 5000.0,
                "start_date": "2026-05-05",
                "end_date": "2026-05-12"
            }
        }


class AnalysisResponse(BaseModel):
    """Response model for analysis results."""
    status: str
    report: str
    timestamp: str
    data_summary: Dict[str, Any]


# Routes

@app.get("/")
async def serve_index() -> FileResponse:
    """Serve the main HTML interface."""
    return FileResponse("static/index.html")


@app.get("/health")
async def health_check() -> JSONResponse:
    """Check if the server and API integration are ready."""
    return JSONResponse({
        "status": "online",
        "api_configured": bool(api_key),
        "timestamp": datetime.now().isoformat()
    })


@app.post("/api/analyze")
async def analyze_currency(request: AnalysisRequest) -> AnalysisResponse:
    """
    Execute full currency analysis workflow.

    Performs:
    1. Data collection from exchangerate.host
    2. Evidence packaging
    3. 3-agent analysis (Researcher -> Analyst -> Writer)
    4. Report generation and saving

    Args:
        request: AnalysisRequest with currencies, amounts, and dates

    Returns:
        AnalysisResponse with full report and summary

    Raises:
        HTTPException: If API key is missing or API calls fail
    """
    if not api_key:
        raise HTTPException(
            status_code=400,
            detail="API key not configured. Add EXCHANGERATE_API_KEY to .env file."
        )

    try:
        # Initialize API client
        api = ExchangeRateAPI(api_key)

        # Set default dates if not provided
        end_date = request.end_date or datetime.now().strftime("%Y-%m-%d")
        start_date = request.start_date or (
            datetime.now() - timedelta(days=7)
        ).strftime("%Y-%m-%d")

        # Fetch data
        live_rates = api.live(request.base_currency, ",".join(request.target_currencies))
        conversions = {}
        for target in request.target_currencies:
            try:
                conversions[target] = api.convert(
                    request.base_currency, target, request.amount
                )
            except Exception as e:
                conversions[target] = {"error": str(e)}

        changes = api.change(
            request.base_currency,
            ",".join(request.target_currencies),
            start_date,
            end_date
        )
        timeframe = api.timeframe(
            request.base_currency,
            ",".join(request.target_currencies),
            start_date,
            end_date
        )

        # Build evidence package
        evidence = {
            "metadata": {
                "base_currency": request.base_currency,
                "target_currencies": request.target_currencies,
                "conversion_amount": request.amount,
                "analysis_period": {"start": start_date, "end": end_date},
                "timestamp": datetime.now().isoformat(),
            },
            "live_rates": live_rates,
            "conversions": conversions,
            "changes": changes,
            "timeframe": timeframe,
        }

        # Run agent workflow
        report = await run_currency_agents(evidence)

        # Save report
        filepath = save_report(report)

        return AnalysisResponse(
            status="success",
            report=report,
            timestamp=datetime.now().isoformat(),
            data_summary={
                "base_currency": request.base_currency,
                "target_currencies": request.target_currencies,
                "conversion_amount": request.amount,
                "analysis_dates": f"{start_date} to {end_date}",
                "report_saved": filepath
            }
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except ConnectionError as e:
        raise HTTPException(status_code=503, detail=f"API unavailable: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@app.get("/api/defaults")
async def get_defaults() -> JSONResponse:
    """Get default analysis parameters."""
    end_date = datetime.now().strftime("%Y-%m-%d")
    start_date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")

    return JSONResponse({
        "base_currency": "USD",
        "target_currencies": ["EUR", "GBP", "GHS", "JPY", "NGN"],
        "amount": 1000.0,
        "start_date": start_date,
        "end_date": end_date
    })


# Mount static files
try:
    app.mount("/static", StaticFiles(directory="static"), name="static")
except Exception as e:
    print(f"⚠️  Warning: Could not mount static files: {e}")


if __name__ == "__main__":
    import uvicorn

    print("\n" + "="*80)
    print("Currency Risk Intelligence: Web Interface")
    print("="*80)
    print("\n🌐 Server starting at http://localhost:8000")
    print("📖 Open your browser and navigate to: http://localhost:8000")
    print("\nPress Ctrl+C to stop the server\n")

    uvicorn.run(app, host="0.0.0.0", port=8000)
