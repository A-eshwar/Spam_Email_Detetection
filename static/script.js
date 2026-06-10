document.addEventListener('DOMContentLoaded', () => {
    const textarea = document.getElementById('email-input');
    const analyzeBtn = document.getElementById('analyze-btn');
    const clearBtn = document.getElementById('clear-btn');
    const resultsContainer = document.getElementById('results-container');
    const resultCard = document.getElementById('result-card');
    const resultIcon = document.getElementById('result-icon');
    const resultTitle = document.getElementById('result-title');
    const resultDesc = document.getElementById('result-desc');
    const probabilityBar = document.getElementById('probability-bar');

    clearBtn.addEventListener('click', () => {
        textarea.value = '';
        resultsContainer.classList.add('hidden');
        textarea.focus();
    });

    analyzeBtn.addEventListener('click', async () => {
        const text = textarea.value.trim();
        
        if (!text) {
            // Simple shake animation for empty input
            textarea.style.animation = 'shake 0.5s';
            setTimeout(() => textarea.style.animation = '', 500);
            return;
        }

        // Show loading state
        analyzeBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Analyzing...';
        analyzeBtn.disabled = true;
        
        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ email_text: text })
            });

            const data = await response.json();

            if (response.ok) {
                displayResult(data);
            } else {
                showError(data.error || 'Failed to analyze email.');
            }
        } catch (error) {
            showError('Network error occurred. Ensure the server is running.');
        } finally {
            // Restore button
            analyzeBtn.innerHTML = '<i class="fa-solid fa-magnifying-glass"></i> Analyze Email';
            analyzeBtn.disabled = false;
        }
    });

    function displayResult(data) {
        // Reset classes
        resultCard.className = 'result-card';
        resultsContainer.classList.remove('hidden');
        
        // Small delay to allow CSS animation to restart if already visible
        probabilityBar.style.width = '0%';
        
        setTimeout(() => {
            if (data.prediction === 'Spam') {
                resultCard.classList.add('spam');
                resultIcon.innerHTML = '<i class="fa-solid fa-triangle-exclamation"></i>';
                resultTitle.textContent = 'Spam Detected';
                resultDesc.innerHTML = `This email is classified as <strong>Spam</strong>. Probability: ${data.spam_probability}`;
                probabilityBar.style.width = data.spam_probability;
            } else {
                resultCard.classList.add('ham');
                resultIcon.innerHTML = '<i class="fa-solid fa-check-circle"></i>';
                resultTitle.textContent = 'Looks Safe (Not Spam)';
                
                // Invert probability for display (since it returns spam probability)
                const spamProb = parseFloat(data.spam_probability);
                const safeProb = (100 - spamProb).toFixed(2);
                
                resultDesc.innerHTML = `This email appears to be <strong>Safe</strong>. Confidence: ${safeProb}%`;
                probabilityBar.style.width = `${safeProb}%`;
            }
        }, 50);
    }

    function showError(message) {
        resultsContainer.classList.remove('hidden');
        resultCard.className = 'result-card';
        resultIcon.innerHTML = '<i class="fa-solid fa-circle-xmark" style="color: var(--text-secondary);"></i>';
        resultTitle.textContent = 'Error';
        resultTitle.style.color = 'var(--text-primary)';
        resultDesc.textContent = message;
        probabilityBar.style.width = '0%';
    }
});

// Add shake keyframes to document
const style = document.createElement('style');
style.innerHTML = `
@keyframes shake {
    0%, 100% { transform: translateX(0); }
    10%, 30%, 50%, 70%, 90% { transform: translateX(-5px); }
    20%, 40%, 60%, 80% { transform: translateX(5px); }
}
`;
document.head.appendChild(style);
