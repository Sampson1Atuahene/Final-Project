"""
Report Writer Utilities

Handles the creation of report directories and saving final analysis reports
with timestamps.
"""

import os
from datetime import datetime
from pathlib import Path
from typing import Optional


def format_timestamp() -> str:
    """
    Generate a human-readable timestamp for report filenames.

    Returns:
        String in format YYYY_MM_DD_HHMM
    """
    now = datetime.now()
    return now.strftime("%Y_%m_%d_%H%M")


def create_reports_folder() -> Path:
    """
    Create the reports folder if it doesn't exist.

    Returns:
        Path object pointing to the reports folder
    """
    reports_dir = Path(__file__).parent / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    return reports_dir


def save_report(report_text: str, filename: Optional[str] = None) -> str:
    """
    Save the final report to a timestamped file in the reports folder.

    Args:
        report_text: The complete report content
        filename: Optional custom filename. If None, uses auto-generated timestamp

    Returns:
        The full path to the saved report file
    """
    reports_dir = create_reports_folder()

    if filename is None:
        timestamp = format_timestamp()
        filename = f"currency_risk_report_{timestamp}.txt"

    filepath = reports_dir / filename
    filepath.write_text(report_text, encoding="utf-8")

    return str(filepath)
