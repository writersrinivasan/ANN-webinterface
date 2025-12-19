document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('inference-form');
    const predictBtn = document.getElementById('predict-btn');
    const spinner = document.getElementById('loading-spinner');
    const errorMsg = document.getElementById('error-msg');
    const resultCard = document.getElementById('result-card');
    const rawScoreEl = document.getElementById('raw-score');
    const badgeEl = document.getElementById('prediction-badge');
    const confidenceTextEl = document.getElementById('confidence-text');
    const confidenceFillEl = document.getElementById('confidence-fill');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        // Reset UI
        errorMsg.classList.add('hidden');
        resultCard.classList.add('hidden');
        spinner.classList.remove('hidden');
        predictBtn.disabled = true;

        // Gather Data
        const formData = new FormData(form);
        const features = [];
        for (let pair of formData.entries()) {
            const val = parseFloat(pair[1]);
            if (isNaN(val)) {
                showError("All features must be valid numbers");
                resetState();
                return;
            }
            features.push(val);
        }

        try {
            // API Call
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ features: features })
            });

            if (!response.ok) {
                const errData = await response.json();
                throw new Error(errData.detail || 'Inference failed');
            }

            const data = await response.json();
            showResult(data);

        } catch (err) {
            showError(err.message);
        } finally {
            resetState();
        }
    });

    function resetState() {
        spinner.classList.add('hidden');
        predictBtn.disabled = false;
    }

    function showError(msg) {
        errorMsg.textContent = msg;
        errorMsg.classList.remove('hidden');
    }

    function showResult(data) {
        // Update DOM elements
        const score = data.prediction;
        const confidence = data.confidence * 100;

        rawScoreEl.textContent = score.toFixed(4);
        confidenceTextEl.textContent = `${confidence.toFixed(1)}%`;
        confidenceFillEl.style.width = `${confidence}%`;

        // Simple logic for badge class (arbitrary threshold 0.5)
        if (score > 0.5) {
            badgeEl.textContent = "Positive Class";
            badgeEl.style.backgroundColor = "rgba(34, 197, 94, 0.2)";
            badgeEl.style.color = "var(--success-color)";
        } else {
            badgeEl.textContent = "Negative Class";
            badgeEl.style.backgroundColor = "rgba(239, 68, 68, 0.2)";
            badgeEl.style.color = "var(--error-color)";
        }

        resultCard.classList.remove('hidden');
    }
});
