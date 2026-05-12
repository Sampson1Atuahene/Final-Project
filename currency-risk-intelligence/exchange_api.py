"""
Exchange Rate API Client

A clean wrapper around the exchangerate.host API for fetching real-time and historical
currency data. Handles errors gracefully without exposing sensitive information.
"""

import requests
from typing import Dict, Any, Optional
from datetime import datetime


class ExchangeRateAPI:
    """Client for the exchangerate.host API."""

    BASE_URL = "https://api.exchangerate.host"

    def __init__(self, access_key: str) -> None:
        """
        Initialize the API client.

        Args:
            access_key: The API key for exchangerate.host (never exposed in errors)
        """
        self.access_key = access_key
        self.timeout = 10

    def _get(self, endpoint: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Make a GET request to the API.

        Args:
            endpoint: The API endpoint (e.g., 'live', 'convert')
            params: Query parameters

        Returns:
            Dictionary containing the API response

        Raises:
            ConnectionError: If the API cannot be reached
            ValueError: If the API returns invalid JSON or an error
        """
        # Add API key to parameters
        params["access_key"] = self.access_key

        url = f"{self.BASE_URL}/{endpoint}"

        try:
            response = requests.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
        except requests.exceptions.ConnectionError:
            raise ConnectionError(
                f"Unable to connect to {self.BASE_URL}. Check your internet connection."
            )
        except requests.exceptions.Timeout:
            raise ConnectionError(
                f"Request to {self.BASE_URL} timed out after {self.timeout} seconds."
            )
        except requests.exceptions.HTTPError as e:
            raise ValueError(f"API returned HTTP error: {e.response.status_code}")

        try:
            data = response.json()
        except ValueError:
            raise ValueError("API returned invalid JSON. The service may be unavailable.")

        # Check if the API response indicates an error
        if not data.get("success", True) is True:
            error_message = data.get("error", {}).get("info", "Unknown error from API")
            raise ValueError(f"API error: {error_message}")

        return data

    def live(self, source: str, symbols: str) -> Dict[str, Any]:
        """
        Fetch live exchange rates.

        Args:
            source: Base currency code (e.g., 'USD')
            symbols: Comma-separated target currency codes (e.g., 'EUR,GBP,GHS')

        Returns:
            Dictionary with 'rates' key containing live exchange rates
        """
        params = {"source": source, "symbols": symbols}
        return self._get("live", params)

    def convert(
        self, from_currency: str, to_currency: str, amount: float
    ) -> Dict[str, Any]:
        """
        Convert an amount from one currency to another.

        Args:
            from_currency: Source currency code (e.g., 'USD')
            to_currency: Target currency code (e.g., 'EUR')
            amount: Amount to convert

        Returns:
            Dictionary with conversion result and rate information
        """
        params = {"from": from_currency, "to": to_currency, "amount": amount}
        return self._get("convert", params)

    def change(
        self,
        source: str,
        symbols: str,
        start_date: str,
        end_date: str,
    ) -> Dict[str, Any]:
        """
        Get exchange rate changes over a date range.

        Args:
            source: Base currency code (e.g., 'USD')
            symbols: Comma-separated target currency codes
            start_date: Start date in YYYY-MM-DD format
            end_date: End date in YYYY-MM-DD format

        Returns:
            Dictionary with absolute and percentage changes for each currency
        """
        params = {
            "source": source,
            "symbols": symbols,
            "start_date": start_date,
            "end_date": end_date,
        }
        return self._get("change", params)

    def timeframe(
        self,
        source: str,
        symbols: str,
        start_date: str,
        end_date: str,
    ) -> Dict[str, Any]:
        """
        Retrieve exchange rate movement over a date range.

        Args:
            source: Base currency code (e.g., 'USD')
            symbols: Comma-separated target currency codes
            start_date: Start date in YYYY-MM-DD format
            end_date: End date in YYYY-MM-DD format

        Returns:
            Dictionary with daily rates for each date in the range
        """
        params = {
            "source": source,
            "symbols": symbols,
            "start_date": start_date,
            "end_date": end_date,
        }
        return self._get("timeframe", params)
