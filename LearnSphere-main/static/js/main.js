/**
 * LearnSphere - Main JavaScript
 */

// Global API base URL
const API_BASE = '';

/**
 * Make API request
 */
async function apiRequest(endpoint, method = 'GET', data = null) {
    const options = {
        method,
        headers: {
            'Content-Type': 'application/json'
        }
    };

    if (data) {
        options.body = JSON.stringify(data);
    }

    try {
        const response = await fetch(`${API_BASE}${endpoint}`, options);
        return await response.json();
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

/**
 * Show notification toast
 */
function showToast(message, type = 'info') {
    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    toast.textContent = message;
    document.body.appendChild(toast);

    setTimeout(() => {
        toast.classList.add('show');
    }, 100);

    setTimeout(() => {
        toast.classList.remove('show');
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

/**
 * Copy text to clipboard
 */
async function copyToClipboard(text, successMessage = 'Copied!') {
    try {
        await navigator.clipboard.writeText(text);
        showToast(successMessage, 'success');
        return true;
    } catch (error) {
        showToast('Failed to copy', 'error');
        return false;
    }
}

/**
 * Download text as file
 */
function downloadAsFile(content, filename, type = 'text/plain') {
    const blob = new Blob([content], { type });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    a.click();
    URL.revokeObjectURL(url);
}

/**
 * Initialize topic autocomplete
 */
function initTopicAutocomplete() {
    const customInputs = document.querySelectorAll('#custom-topic');
    const topicSelects = document.querySelectorAll('#topic-select');

    // Clear custom input when select changes
    topicSelects.forEach(select => {
        select.addEventListener('change', () => {
            const customInput = select.closest('.input-panel').querySelector('#custom-topic');
            if (customInput && select.value) {
                customInput.value = '';
            }
        });
    });

    // Clear select when custom input changes
    customInputs.forEach(input => {
        input.addEventListener('input', () => {
            const select = input.closest('.input-panel').querySelector('#topic-select');
            if (select && input.value.trim()) {
                select.value = '';
            }
        });
    });
}

/**
 * Initialize smooth scrolling
 */
function initSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });
}

/**
 * Add loading state to button
 */
function setButtonLoading(btn, loading, originalText = null) {
    if (loading) {
        btn.dataset.originalText = btn.textContent;
        btn.textContent = '⏳ Generating...';
        btn.disabled = true;
    } else {
        btn.textContent = originalText || btn.dataset.originalText;
        btn.disabled = false;
    }
}

/**
 * Format markdown-like text
 */
function formatText(text) {
    // Basic formatting
    return text
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/\*(.*?)\*/g, '<em>$1</em>')
        .replace(/`(.*?)`/g, '<code>$1</code>')
        .replace(/\n\n/g, '</p><p>')
        .replace(/\n/g, '<br>');
}

/**
 * Initialize on DOM ready
 */
document.addEventListener('DOMContentLoaded', () => {
    initTopicAutocomplete();
    initSmoothScroll();

    // Add keyboard shortcuts
    document.addEventListener('keydown', (e) => {
        // Ctrl/Cmd + Enter to generate
        if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
            const generateBtn = document.getElementById('generate-btn');
            if (generateBtn && !generateBtn.disabled) {
                generateBtn.click();
            }
        }
    });

    console.log('🎓 LearnSphere initialized');
});
