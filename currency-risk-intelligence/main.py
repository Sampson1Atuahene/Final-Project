"""
Currency Risk Intelligence: 3-Agent Exchange Rate API System

Main entry point for the multi-agent currency analysis system.

Workflow:
1. Collect user inputs (currencies, dates, amounts)
2. Fetch data from exchangerate.host API
3. Build evidence package
4. Run 3-agent analysis (Researcher -> Analyst -> Writer)
5. Display and save final report
"""

import asyncio
import os
import json
from datetime import datetime, timedelta
from typing import Tuple, List
from pathlib import Path

from dotenv import load_dotenv

from exchange_api import ExchangeRateAPI
from agents import run_currency_agents
from report_writer import save_report


def load_api_key() -> str:
    """
    Load the API key from environment variables.

    Returns:
        The API key string

    Raises:
        ValueError: If the API key is not found
    """
    load_dotenv()
    api_key = os.getenv("EXCHANGERATE_API_KEY")

    if not api_key:
        raise ValueError(
            "Error: EXCHANGERATE_API_KEY not found in environment variables.\n"
            "Please create a .env file with your API key:\n"
            "  EXCHANGERATE_API_KEY=your_api_key_here\n"
            "See .env.example for reference."
        )

    return api_key


def display_header() -> None:
    """Display the project title and welcome message."""
    print("\n" + "=" * 80)
    print("Currency Risk Intelligence: 3-Agent Exchange Rate API System")
    print("=" * 80)
    print("\nThis system analyzes exchange rates using three AI agents:")
    print("  1. Exchange Rate Researcher - Analyzes current rates")
    print("  2. Currency Risk Analyst - Identifies risks and trends")
    print("  3. Financial Report Writer - Synthesizes findings")
    print("\n" + "-" * 80 + "\n")


def get_user_inputs() -> Tuple[str, List[str], float, str, str]:
    """
    Collect user inputs for the analysis with sensible defaults.

    Returns:
        Tuple of (base_currency, target_currencies, amount, start_date, end_date)
    """
    # Base currency
    base = input("Base currency [USD]: ").strip().upper() or "USD"

    # Target currencies
    targets_input = input("Target currencies [EUR,GBP,GHS,JPY,NGN]: ").strip()
    if targets_input:
        targets = [c.strip().upper() for c in targets_input.split(",")]
    else:
        targets = ["EUR", "GBP", "GHS", "JPY", "NGN"]

    # Amount
    amount_input = input("Amount to convert [1000]: ").strip()
    try:
        amount = float(amount_input) if amount_input else 1000.0
    except ValueError:
        print("Invalid amount. Using default: 1000")
        amount = 1000.0

    # Date range
    end_date = datetime.now().strftime("%Y-%m-%d")
    default_start = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")

    start_input = input(f"Start date YYYY-MM-DD [{default_start}]: ").strip()
    start_date = start_input if start_input else default_start

    end_input = input(f"End date YYYY-MM-DD [{end_date}]: ").strip()
    end_date = end_input if end_input else end_date

    return base, targets, amount, start_date, end_date


def fetch_live_rates(
    api: ExchangeRateAPI, base: str, targets: List[str]
) -> dict:
    """
    Fetch live exchange rates.

    Args:
        api: ExchangeRateAPI client
        base: Base currency code
        targets: List of target currency codes

    Returns:
        Dictionary with live rates
    """
    print(f"\n📊 Fetching live rates for {base} to {', '.join(targets)}...")
    try:
        symbols = ",".join(targets)
        result = api.live(base, symbols)
        print("✓ Live rates fetched successfully")
        return result
    except Exception as e:
        print(f"✗ Error fetching live rates: {str(e)}")
        return {}


def fetch_conversions(
    api: ExchangeRateAPI, base: str, targets: List[str], amount: float
) -> dict:
    """
    Convert the amount to each target currency.

    Args:
        api: ExchangeRateAPI client
        base: Base currency code
        targets: List of target currency codes
        amount: Amount to convert

    Returns:
        Dictionary with conversion results
    """
    print(f"\n💱 Converting {amount} {base} to target currencies...")
    conversions = {}
    for target in targets:
        try:
            result = api.convert(base, target, amount)
            conversions[target] = result
        except Exception as e:
            print(f"  ✗ Error converting to {target}: {str(e)}")
            conversions[target] = {"result": "Unavailable", "error": str(e)}

    print(f"✓ Conversions completed ({len(conversions)} currencies)")
    return conversions


def fetch_changes(
    api: ExchangeRateAPI,
    base: str,
    targets: List[str],
    start_date: str,
    end_date: str,
) -> dict:
    """
    Fetch exchange rate changes over the date range.

    Args:
        api: ExchangeRateAPI client
        base: Base currency code
        targets: List of target currency codes
        start_date: Start date in YYYY-MM-DD format
        end_date: End date in YYYY-MM-DD format

    Returns:
        Dictionary with change data
    """
    print(f"\n📈 Fetching rate changes from {start_date} to {end_date}...")
    try:
        symbols = ",".join(targets)
        result = api.change(base, symbols, start_date, end_date)
        print("✓ Change data fetched successfully")
        return result
    except Exception as e:
        print(f"✗ Error fetching change data: {str(e)}")
        return {}


def fetch_timeframe(
    api: ExchangeRateAPI,
    base: str,
    targets: List[str],
    start_date: str,
    end_date: str,
) -> dict:
    """
    Fetch timeframe data (daily rates).

    Args:
        api: ExchangeRateAPI client
        base: Base currency code
        targets: List of target currency codes
        start_date: Start date in YYYY-MM-DD format
        end_date: End date in YYYY-MM-DD format

    Returns:
        Dictionary with timeframe data
    """
    print(f"\n📅 Fetching historical rates ({start_date} to {end_date})...")
    try:
        symbols = ",".join(targets)
        result = api.timeframe(base, symbols, start_date, end_date)
        print("✓ Historical rates fetched successfully")
        return result
    except Exception as e:
        print(f"✗ Error fetching timeframe data: {str(e)}")
        return {}


def build_evidence_package(
    base: str,
    targets: List[str],
    amount: float,
    start_date: str,
    end_date: str,
    live_rates: dict,
    conversions: dict,
    changes: dict,
    timeframe: dict,
) -> dict:
    """
    Build a structured evidence package for the agents.

    Args:
        base: Base currency
        targets: Target currencies
        amount: Conversion amount
        start_date: Analysis start date
        end_date: Analysis end date
        live_rates: Live rate data
        conversions: Conversion results
        changes: Change metrics
        timeframe: Historical rates

    Returns:
        Dictionary containing all evidence in structured format
    """
    return {
        "metadata": {
            "base_currency": base,
            "target_currencies": targets,
            "conversion_amount": amount,
            "analysis_period": {"start": start_date, "end": end_date},
            "timestamp": datetime.now().isoformat(),
        },
        "live_rates": live_rates,
        "conversions": conversions,
        "changes": changes,
        "timeframe": timeframe,
    }


async def main() -> None:
    """
    Main async entry point orchestrating the entire workflow.

    Workflow:
    1. Load API key
    2. Display welcome header
    3. Collect user inputs
    4. Fetch data (live, conversions, changes, timeframe)
    5. Build evidence package
    6. Run 3-agent analysis
    7. Display and save report
    """
    try:
        # Load API configuration
        api_key = load_api_key()
        api = ExchangeRateAPI(api_key)

        # Welcome and inputs
        display_header()
        base, targets, amount, start_date, end_date = get_user_inputs()

        print("\n" + "=" * 80)
        print("FETCHING DATA FROM EXCHANGE RATE API")
        print("=" * 80)

        # Fetch all data
        live_rates = fetch_live_rates(api, base, targets)
        conversions = fetch_conversions(api, base, targets, amount)
        changes = fetch_changes(api, base, targets, start_date, end_date)
        timeframe = fetch_timeframe(api, base, targets, start_date, end_date)

        # Build evidence package
        print("\n🔧 Building evidence package...")
        evidence = build_evidence_package(
            base, targets, amount, start_date, end_date,
            live_rates, conversions, changes, timeframe
        )

        # Run agent workflow
        print("\n" + "=" * 80)
        print("RUNNING MULTI-AGENT ANALYSIS")
        print("=" * 80)

        report = await run_currency_agents(evidence)

        # Display report
        print("\n" + report)

        # Save report
        print("\n" + "=" * 80)
        print("SAVING REPORT")
        print("=" * 80)
        filepath = save_report(report)
        print(f"\n✓ Report saved to: {filepath}\n")

    except ValueError as e:
        print(f"\n❌ Configuration Error: {str(e)}\n")
        exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected Error: {str(e)}\n")
        exit(1)


if __name__ == "__main__":
    asyncio.run(main())
