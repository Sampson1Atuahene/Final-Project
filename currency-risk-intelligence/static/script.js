/**
 * Currency Risk Intelligence - Web Interface JavaScript
 * 
 * Handles form submission, API communication, and result display
 */

// ============================================================================
// DOM Elements
// ============================================================================

const analysisForm = document.getElementById('analysisForm');
const submitBtn = document.getElementById('submitBtn');
const btnText = document.getElementById('btnText');
const btnSpinner = document.getElementById('btnSpinner');
const statusMessage = document.getElementById('statusMessage');
const resultsContainer = document.getElementById('resultsContainer');

const baseCurrencyInput = document.getElementById('baseCurrency');
const targetCurrenciesInput = document.getElementById('targetCurrencies');
const amountInput = document.getElementById('amount');
const startDateInput = document.getElementById('startDate');
const endDateInput = document.getElementById('endDate');

// ============================================================================
// Initialization
// ============================================================================

/**
 * Initialize the form with default dates and values
 */
function initializeForm() {
    // Get default values from API
    fetch('/api/defaults')
        .then(res => res.json())
        .then(data => {
            baseCurrencyInput.value = data.base_currency;
            targetCurrenciesInput.value = data.target_currencies.join(',');
            amountInput.value = data.amount;
            startDateInput.value = data.start_date;
            endDateInput.value = data.end_date;
        })
        .catch(err => {
            console.warned('Could not load defaults:', err);
            // Set manual defaults if API fails
            const today = new Date().toISOString().split('T')[0];
            const sevenDaysAgo = new Date(Date.now() - 7 * 24 * 60 * 60 * 1000)
                .toISOString()
                .split('T')[0];
            
            startDateInput.value = sevenDaysAgo;
            endDateInput.value = today;
        });
}

// ============================================================================
// Form Handling
// ============================================================================

/**
 * Show a status message (success, error, or loading)
 */
function showStatus(message, type = 'info') {
    statusMessage.textContent = message;
    statusMessage.className = `status-message ${type}`;
    statusMessage.style.display = 'block';

    // Auto-hide success/error messages after 5 seconds
    if (type !== 'loading') {
        setTimeout(() => {
            statusMessage.style.display = 'none';
        }, 5000);
    }
}

/**
 * Disable form while processing
 */
function disableForm(disabled = true) {
    submitBtn.disabled = disabled;
    baseCurrencyInput.disabled = disabled;
    targetCurrenciesInput.disabled = disabled;
    amountInput.disabled = disabled;
    startDateInput.disabled = disabled;
    endDateInput.disabled = disabled;

    if (disabled) {
        btnText.style.display = 'none';
        btnSpinner.style.display = 'inline-block';
    } else {
        btnText.style.display = 'inline';
        btnSpinner.style.display = 'none';
    }
}

/**
 * Parse target currencies from comma-separated string
 */
function parseTargetCurrencies(input) {
    return input
        .split(',')
        .map(c => c.trim().toUpperCase())
        .filter(c => c.length > 0 && c.length <= 3);
}

/**
 * Validate form inputs
 */
function validateForm() {
    const baseCurrency = baseCurrencyInput.value.trim().toUpperCase();
    const targetCurrencies = parseTargetCurrencies(targetCurrenciesInput.value);
    const amount = parseFloat(amountInput.value);
    const startDate = startDateInput.value;
    const endDate = endDateInput.value;

    // Validate currency codes
    if (!baseCurrency || baseCurrency.length !== 3) {
        showStatus('❌ Base currency must be a 3-letter code (e.g., USD)', 'error');
        return null;
    }

    if (targetCurrencies.length === 0) {
        showStatus('❌ Please provide at least one target currency', 'error');
        return null;
    }

    if (targetCurrencies.some(c => c.length !== 3)) {
        showStatus('❌ All currencies must be 3-letter codes (e.g., EUR, GBP)', 'error');
        return null;
    }

    // Validate amount
    if (isNaN(amount) || amount <= 0) {
        showStatus('❌ Amount must be a positive number', 'error');
        return null;
    }

    // Validate dates
    if (!startDate || !endDate) {
        showStatus('❌ Start and end dates are required', 'error');
        return null;
    }

    if (new Date(startDate) > new Date(endDate)) {
        showStatus('❌ Start date must be before end date', 'error');
        return null;
    }

    return {
        base_currency: baseCurrency,
        target_currencies: targetCurrencies,
        amount: amount,
        start_date: startDate,
        end_date: endDate
    };
}

/**
 * Format the report for display
 */
function formatReport(reportText) {
    // Escape HTML and preserve formatting
    const escaped = reportText
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#39;');

    return `<pre class="report-text">${escaped}</pre>`;
}

/**
 * Display analysis results
 */
function displayResults(data) {
    const html = `
        <div class="report-section">
            <div class="report-title">📊 Analysis Result</div>
            <p style="margin-bottom: 1rem; color: var(--text-secondary);">
                Completed at ${new Date(data.timestamp).toLocaleString()}
            </p>
            ${formatReport(data.report)}
        </div>
        <div class="report-section" style="border-bottom: none;">
            <div class="report-title">📂 Data Summary</div>
            <ul style="list-style-position: inside;">
                <li><strong>Base Currency:</strong> ${data.data_summary.base_currency}</li>
                <li><strong>Target Currencies:</strong> ${data.data_summary.target_currencies.join(', ')}</li>
                <li><strong>Conversion Amount:</strong> ${data.data_summary.conversion_amount}</li>
                <li><strong>Analysis Period:</strong> ${data.data_summary.analysis_dates}</li>
                <li><strong>Report Saved:</strong> ${data.data_summary.report_saved}</li>
            </ul>
        </div>
    `;

    resultsContainer.innerHTML = html;
}

/**
 * Submit the analysis form
 */
async function handleSubmit(event) {
    event.preventDefault();

    // Validate input
    const formData = validateForm();
    if (!formData) return;

    // Show loading state
    showStatus('🔄 Running AI agents analysis... This may take a few moments.', 'loading');
    disableForm(true);

    try {
        // Send request to API
        const response = await fetch('/api/analyze', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });

        // Handle response
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || `HTTP ${response.status}`);
        }

        const data = await response.json();

        // Display results
        displayResults(data);
        showStatus('✅ Analysis completed successfully!', 'success');

    } catch (error) {
        console.error('Analysis failed:', error);
        showStatus(
            `❌ Analysis failed: ${error.message}. Make sure Ollama is running and your API key is set.`,
            'error'
        );
        resultsContainer.innerHTML = '<p class="placeholder-text">Analysis failed. Please check the error message above.</p>';
    } finally {
        disableForm(false);
    }
}

/**
 * Reset form and clear results
 */
function handleReset() {
    analysisForm.reset();
    resultsContainer.innerHTML = '<p class="placeholder-text">Run an analysis to see results here...</p>';
    statusMessage.style.display = 'none';
    initializeForm();
}

// ============================================================================
// Event Listeners
// ============================================================================

analysisForm.addEventListener('submit', handleSubmit);
analysisForm.addEventListener('reset', handleReset);

// Initialize on page load
document.addEventListener('DOMContentLoaded', initializeForm);

// ============================================================================
// Utility Functions
// ============================================================================

/**
 * Format a date object to YYYY-MM-DD string
 */
function formatDate(date) {
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    return `${year}-${month}-${day}`;
}

/**
 * Format large numbers with commas
 */
function formatNumber(num) {
    return num.toLocaleString('en-US', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    });
}
