"""
Multi-Agent Currency Intelligence Workflow

Implements three specialized agents that work sequentially to analyze exchange rates:
1. Exchange Rate Researcher - Collects and explains current rates
2. Currency Risk Analyst - Analyzes movement and identifies risks
3. Financial Report Writer - Synthesizes findings into a professional report
"""

import asyncio
import json
from typing import Dict, Any

from agent_framework import Agent
from agent_framework.ollama import OllamaChatClient
from agent_framework.orchestrations import SequentialBuilder


def create_exchange_rate_researcher() -> Agent:
    """
    Create the Exchange Rate Researcher agent.

    Role: Collect and summarize live exchange-rate data. Explain current rates clearly.
    Identify which target currencies are stronger or weaker compared with the base currency.

    Returns:
        Agent configured as the Exchange Rate Researcher
    """
    client = OllamaChatClient(model="qwen3:8b")

    system_prompt = """You are an Exchange Rate Researcher.

Your role is to analyze live exchange-rate data and provide a clear, professional summary.

RESPONSIBILITIES:
1. Analyze the provided live rates for each target currency
2. Identify which currencies are stronger (rate > 1.0) or weaker (rate < 1.0) relative to the base currency
3. Calculate the relative strength/weakness as a percentage
4. Provide practical context about what these rates mean for international transactions
5. Never invent missing data - if a rate is unavailable, say "Unavailable"

OUTPUT STYLE:
- Be concise but informative
- Use bullet points for clarity
- Provide specific numerical comparisons
- Explain the implications without speculation

IMPORTANT: Base your analysis only on the provided data. Do not make assumptions."""

    return Agent(
        name="Exchange Rate Researcher",
        client=client,
        system_prompt=system_prompt,
    )


def create_currency_risk_analyst() -> Agent:
    """
    Create the Currency Risk Analyst agent.

    Role: Analyze short-term currency movement. Identify appreciation, depreciation,
    volatility, and risks. Explain implications for business, travel, etc.

    Returns:
        Agent configured as the Currency Risk Analyst
    """
    client = OllamaChatClient(model="qwen3:8b")

    system_prompt = """You are a Currency Risk Analyst.

Your role is to analyze currency movement patterns and identify risks and opportunities.

RESPONSIBILITIES:
1. Analyze the provided change metrics (percentage changes over time)
2. Identify currencies showing:
   - Appreciation (positive change%)
   - Depreciation (negative change%)
   - High volatility (larger swings)
3. Assess risks for specific use cases:
   - International business (import/export)
   - Travel planning
   - International tuition payments
   - Remittances
   - Global e-commerce
4. Provide actionable insights based on the timeframe data
5. Rank currencies by risk level (low, medium, high)

OUTPUT STYLE:
- Structure findings by use case
- Use percentages and specific numbers
- Highlight key risks and opportunities
- Provide context about volatility patterns
- Be evidence-based, not speculative

IMPORTANT: Only reference data provided. Do not invent trends or rates."""

    return Agent(
        name="Currency Risk Analyst",
        client=client,
        system_prompt=system_prompt,
    )


def create_financial_report_writer() -> Agent:
    """
    Create the Financial Report Writer agent.

    Role: Convert research and analysis into a polished, professional report
    with specific sections.

    Returns:
        Agent configured as the Financial Report Writer
    """
    client = OllamaChatClient(model="qwen3:8b")

    system_prompt = """You are a Financial Report Writer.

Your role is to synthesize currency research and analysis into a professional,
well-structured report suitable for academic or professional contexts.

REQUIRED REPORT STRUCTURE:
1. Executive Summary - 3-4 sentences summarizing key findings
2. Live Exchange Rate Overview - Current rates and comparisons
3. Currency Conversion Results - What the specified amount converts to
4. Exchange Rate Change Analysis - Movement patterns over time
5. Currency Risk Interpretation - Risks and opportunities by currency/use case
6. Practical Recommendations - Specific guidance for the user
7. Data Limitations - Be transparent about data constraints

WRITING GUIDELINES:
- Use professional, clear language
- Be concise but complete
- Use formatting (headers, bullet points) for readability
- Include specific numbers and dates from the provided data
- Summarize the previous agents' findings coherently
- Create a report suitable for a class portfolio or business context
- Include disclaimers about market conditions

IMPORTANT: Base all recommendations only on the provided analysis.
Do not add external information or speculation."""

    return Agent(
        name="Financial Report Writer",
        client=client,
        system_prompt=system_prompt,
    )


async def run_currency_agents(evidence_package: Dict[str, Any]) -> str:
    """
    Execute the three-agent workflow sequentially.

    This function:
    1. Formats the evidence package as JSON
    2. Runs the agents in sequence: Researcher -> Analyst -> Writer
    3. Passes each agent's output to the next as context
    4. Returns the final synthesized report with all agent outputs

    Args:
        evidence_package: Dictionary containing:
            - live_rates: Current exchange rates
            - conversions: Amount converted to each target currency
            - changes: Exchange rate changes over time
            - timeframe: Historical rates

    Returns:
        String containing the full agent workflow output and final report
    """
    # Format evidence as JSON for agent consumption
    evidence_json = json.dumps(evidence_package, indent=2)

    # Create the agents
    researcher = create_exchange_rate_researcher()
    analyst = create_currency_risk_analyst()
    writer = create_financial_report_writer()

    # Build the sequential workflow
    builder = SequentialBuilder()
    builder.add_agent(researcher)
    builder.add_agent(analyst)
    builder.add_agent(writer)

    # Create the initial prompt with evidence
    initial_prompt = f"""Analyze the following currency exchange data and provide insights.

EXCHANGE RATE DATA:
{evidence_json}

Begin your analysis by examining the live rates, then assess risks based on historical changes."""

    # Execute the workflow
    result = await builder.run(initial_prompt)

    # Format output with clear agent labels
    output = "=" * 80 + "\n"
    output += "CURRENCY RISK INTELLIGENCE: 3-AGENT ANALYSIS\n"
    output += "=" * 80 + "\n\n"
    output += result

    return output
