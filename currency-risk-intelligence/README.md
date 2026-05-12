# Currency Risk Intelligence: 3-Agent Exchange Rate API System

## Project Overview

**Currency Risk Intelligence** is a professional AI-powered system that analyzes real-time and historical currency exchange rates to provide actionable financial insight. The project leverages three specialized AI agents that work sequentially to research, analyze, and report on currency market dynamics.

### Why This Project is Valuable

- **Real Data**: Uses live exchange rates from the exchangerate.host API
- **AI-Powered Analysis**: Three-agent architecture for thorough, nuanced analysis
- **Professional Output**: Generates publication-quality reports suitable for academic or business contexts
- **Practical Use Cases**: Analyzes risks for travel, business, tuition, remittances, and e-commerce
- **Educational**: Demonstrates multi-agent AI workflows, API integration, and async Python
- **Production-Ready**: Clean architecture with error handling, type hints, and security best practices

## The Three Agents

### Agent 1: Exchange Rate Researcher
**Role**: Understand current market conditions

The Researcher analyzes live exchange rates and explains:
- Current rates for all target currencies
- Which currencies are stronger/weaker vs. the base currency
- Relative percentage comparisons
- Practical implications for transactions

### Agent 2: Currency Risk Analyst
**Role**: Identify trends, risks, and opportunities

The Analyst evaluates historical currency movement and:
- Identifies appreciation, depreciation, and volatility trends
- Assesses risks for specific use cases (business, travel, tuition, remittances, e-commerce)
- Ranks currencies by risk level
- Provides evidence-based insights from API data

### Agent 3: Financial Report Writer
**Role**: Synthesize findings into professional documentation

The Writer produces a polished final report containing:
1. Executive Summary
2. Live Exchange Rate Overview
3. Currency Conversion Results
4. Exchange Rate Change Analysis
5. Currency Risk Interpretation
6. Practical Recommendations
7. Data Limitations

## API Used

**Service**: exchangerate.host (Free tier available)

**Base URL**: `https://api.exchangerate.host/`

**Endpoints**:
- `/live` — Current exchange rates
- `/convert` — Amount conversion between currencies
- `/change` — Percentage and absolute rate changes over time
- `/timeframe` — Daily exchange rates over a date range

**Documentation**: https://exchangerate.host/

## Technology Stack

- **Framework**: Agent Framework with Ollama integration
- **AI Model**: qwen3:8b (via Ollama)
- **API Client**: requests
- **Environment**: python-dotenv
- **Web Server**: FastAPI + Uvicorn
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Python Version**: 3.8+

## Two Ways to Run

### Option 1: Command-Line Interface (CLI)
Interactive terminal-based interface with prompts and direct output.

**Best for**: Quick analysis, batch processing, automation, testing

### Option 2: Web Interface (HTML)
Beautiful browser-based dashboard with form inputs and rich report display.

**Best for**: User-friendly interaction, presentations, portfolio showcase, sharing with non-technical users

## Project Structure

```
currency-risk-intelligence/
│
├── main.py                 # CLI entry point
├── app.py                  # FastAPI web server
├── exchange_api.py         # API client for exchangerate.host
├── agents.py               # Three-agent workflow with prompts
├── report_writer.py        # Report generation utilities
│
├── static/                 # Web interface files
│   ├── index.html          # Main HTML page
│   ├── style.css           # Responsive styling
│   └── script.js           # Frontend JavaScript
│
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── .env.example            # Template for API key configuration
├── .gitignore              # Git ignore rules
│
└── reports/                # Directory for saved reports
    └── .gitkeep            # Placeholder
```

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- Ollama installed locally (see below)
- An API key from exchangerate.host (free tier available at https://exchangerate.host/)
- Git (optional, for version control)

### Step 1: Clone or Download the Project

```bash
cd /path/to/project
git clone <repository-url>
cd currency-risk-intelligence
```

### Step 2: Create a Python Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Install Ollama

Download and install Ollama from: https://ollama.ai/

### Step 5: Pull the AI Model

Open a terminal and run:

```bash
ollama pull qwen3:8b
```

This downloads the Qwen 3 8B parameter model (~5GB). This only needs to be done once.

### Step 6: Start Ollama Server

Keep Ollama running in a separate terminal:

```bash
ollama serve
```

The server will listen on `http://localhost:11434` by default.

### Step 7: Configure Your API Key

1. Get an API key from exchangerate.host:
   - Visit: https://exchangerate.host/
   - Sign up for a free account
   - Copy your API key

2. Create a `.env` file in the project root:

```bash
cp .env.example .env
```

3. Edit `.env` and add your API key:

```
EXCHANGERATE_API_KEY=your_actual_api_key_here
```

**⚠️ SECURITY WARNING**: Never commit the `.env` file to Git. The `.gitignore` file protects it, but always verify before pushing.

## How to Run the Program

Make sure:
1. The virtual environment is activated
2. Ollama server is running in another terminal
3. The `.env` file contains your API key

### Option A: Command-Line Interface (CLI)

```bash
python main.py
```

You'll be prompted for inputs (hit Enter to accept defaults):

```
Base currency [USD]: 
Target currencies [EUR,GBP,GHS,JPY,NGN]: 
Amount to convert [1000]: 
Start date YYYY-MM-DD [default 7 days ago]: 
End date YYYY-MM-DD [today]: 
```

The program will fetch data, run the 3-agent analysis, display the report, and save it to `reports/` folder.

### Option B: Web Interface (HTML/Browser)

1. **Start the web server:**
   ```bash
   python app.py
   ```

2. **Open your browser:**
   - Navigate to: **http://localhost:8000**
   - You'll see the beautiful Currency Risk Intelligence dashboard

3. **Fill in the form:**
   - Base currency (default: USD)
   - Target currencies (comma-separated, default: EUR,GBP,GHS,JPY,NGN)
   - Amount to convert (default: 1000)
   - Start date and end date (defaults: 7 days ago to today)

4. **Click "Run Analysis":**
   - The 3 AI agents will run and analyze the data
   - Results will display in the report panel
   - Report is automatically saved to `reports/` folder

5. **View results:**
   - Executive summary, live rates, conversions, analysis, risks
   - Professional report formatted for sharing
   - Copy the report text or check the saved file

**Web Interface Features:**
- ✅ Beautiful, responsive design
- ✅ Real-time form validation
- ✅ Loading indicators
- ✅ Error messages with helpful guidance
- ✅ Mobile-friendly interface
- ✅ Dark mode support (respects system preference)

## Example User Inputs

### CLI Example:
```
Base currency [USD]: USD
Target currencies [EUR,GBP,GHS,JPY,NGN]: EUR,GBP,JPY,CHF
Amount to convert [1000]: 5000
Start date YYYY-MM-DD [default 7 days ago]: 2026-05-05
End date YYYY-MM-DD [today]: 2026-05-12
```

### Web Form Example:
- Base Currency: `USD`
- Target Currencies: `EUR,GBP,JPY,CHF`
- Amount: `5000`
- Start Date: `2026-05-05`
- End Date: `2026-05-12`
- Click: "🚀 Run Analysis"

Hit Enter to accept defaults (shown in brackets).

## Example Workflow Output

### 1. Data Fetching Phase
```
================================================================================
Currency Risk Intelligence: 3-Agent Exchange Rate API System
================================================================================

📊 Fetching live rates for USD to EUR, GBP, JPY, CHF...
✓ Live rates fetched successfully

💱 Converting 5000 USD to target currencies...
✓ Conversions completed (4 currencies)

📈 Fetching rate changes from 2026-05-05 to 2026-05-12...
✓ Change data fetched successfully

📅 Fetching historical rates (2026-05-05 to 2026-05-12)...
✓ Historical rates fetched successfully
```

### 2. Multi-Agent Analysis
```
================================================================================
RUNNING MULTI-AGENT ANALYSIS
================================================================================

================================================================================
CURRENCY RISK INTELLIGENCE: 3-AGENT ANALYSIS
================================================================================

**Agent 1: Exchange Rate Researcher**
- Current live rates for USD to EUR, GBP, JPY, CHF
- EUR is 15% stronger than USD (1 USD = 0.92 EUR)
- GBP is 20% stronger than USD (1 USD = 0.83 GBP)
- JPY is weaker (1 USD = 150.5 JPY)
... [detailed analysis]

**Agent 2: Currency Risk Analyst**
- EUR depreciated 2.3% over the past week
- GBP showed 1.8% volatility
- JPY remained stable
- Risk assessment by use case...
... [detailed analysis]

**Agent 3: Financial Report Writer**

EXECUTIVE SUMMARY
Over the 7-day analysis period from May 5-12, 2026, the USD/EUR pair showed 
moderate depreciation while other currencies demonstrated varied stability...

LIVE EXCHANGE RATE OVERVIEW
... [structured report]

CURRENCY CONVERSION RESULTS
... [detailed conversions]

EXCHANGE RATE CHANGE ANALYSIS
... [trend analysis]

CURRENCY RISK INTERPRETATION
... [risk by use case]

PRACTICAL RECOMMENDATIONS
... [actionable guidance]

DATA LIMITATIONS
- Historical data is limited to a 7-day window
- Rates are relative to USD only
... [transparency note]
```

### 3. Report Saving
```
================================================================================
SAVING REPORT
================================================================================

✓ Report saved to: /path/to/reports/currency_risk_report_2026_05_12_1430.txt
```

## Code Quality Features

✅ **Type Hints**: All functions have clear type annotations  
✅ **Error Handling**: Graceful handling of API failures, invalid input, and network errors  
✅ **Clean Architecture**: Separation of concerns (API, agents, reporting)  
✅ **Readable Names**: Descriptive variable and function names  
✅ **No Code Duplication**: Reusable functions throughout  
✅ **Beginner Friendly**: Clear comments and sensible defaults  
✅ **Professional**: Suitable for academic projects and portfolios  
✅ **Security**: API key never exposed in logs or errors  

## Troubleshooting

### Both CLI and Web Interface

**"EXCHANGERATE_API_KEY not found"**
- Verify the `.env` file exists in the project root
- Check that your API key is in the file: `EXCHANGERATE_API_KEY=xxx`
- Ensure the `.env` file is in the same directory as `main.py` or `app.py`

**"Unable to connect to the API"**
- Check your internet connection
- Verify the API key is correct
- Try the API URL in a browser: https://api.exchangerate.host/live?access_key=YOUR_KEY

**"Error connecting to Ollama"**
- Verify Ollama is running: `ollama serve` in a terminal
- Check Ollama is accessible at http://localhost:11434
- Ensure the model is pulled: `ollama pull qwen3:8b`

**"ConnectionError: Unable to connect to models.ollama.ai"**
- This indicates Ollama couldn't download the model
- Ensure your internet is stable
- Try: `ollama pull qwen3:8b` again

**"API returned HTTP error: 429"**
- You're hitting API rate limits
- Wait a few minutes before running again
- Consider using a paid tier for higher limits

### Web Interface (HTML) Specific

**"Cannot GET /static/index.html"**
- Make sure you're starting the server with `python app.py`
- Check that you're accessing `http://localhost:8000` (not a different port)
- Verify the `static/` folder exists with `index.html`, `style.css`, `script.js`

**"Analysis button doesn't work / stays loading forever"**
- Check Ollama is running in a separate terminal: `ollama serve`
- Check that `.env` file has your API key configured
- Open browser developer console (F12) to see error messages
- The analysis can take 30-60 seconds depending on your system

**"Page shows placeholder text after clicking Run Analysis"**
- This means the API returned an error
- Check the error message displayed below the form
- Most likely: `.env` file missing API key or Ollama not running
- Look at the browser console (F12 → Console tab) for detailed error logs

**"Port 8000 is already in use"**
- Another application is using port 8000
- Either: Stop the other application, or
- Modify `app.py` line to use a different port:
  ```python
  uvicorn.run(app, host="0.0.0.0", port=8001)  # Use 8001 instead
  ```

**"Dark mode isn't working"**
- Your operating system/browser settings control dark mode
- The interface automatically detects and applies dark mode if enabled
- Wait a few minutes before running again
- Consider using a paid tier for higher limits

### "Invalid amount" warning
- The program expected a number but got text
- Try again with numeric input only (e.g., `1000`, `5000.50`)

## Security and Best Practices

⚠️ **NEVER commit your `.env` file** — It contains your API credentials  
⚠️ **NEVER print or log the API key** — The code intentionally avoids this  
⚠️ **Use environment variables** — Secrets should never be in source code  
✅ **Rotate your API key regularly** — If compromised, get a new one quickly  
✅ **Use version control** — The `.gitignore` file protects sensitive data  
✅ **Review API costs** — Monitor your exchangerate.host usage for billing  

## Future Enhancements

- [ ] FastAPI server for REST API instead of CLI
- [ ] Database storage for historical analysis
- [ ] Real-time alerts for currency threshold breaches
- [ ] Multi-base-currency analysis
- [ ] Cryptocurrency integration
- [ ] Machine learning predictions
- [ ] Web dashboard for visualization
- [ ] Scheduled daily reports via email

## Contributing

This project is ideal for:
- Learning about multi-agent AI systems
- Understanding API integration in Python
- Practicing async/await patterns
- Building portfolio projects
- Financial data analysis

## License

This project is provided as-is for educational purposes. Ensure you comply with exchangerate.host's terms of service.

## Support

For issues with:
- **exchangerate.host API**: https://exchangerate.host/
- **Ollama**: https://ollama.ai/
- **agent_framework**: Refer to the package documentation

---

**Created**: May 2026  
**Language**: Python 3.8+  
**Status**: Production-Ready  

Enjoy analyzing currency markets with AI! 🤖💱
