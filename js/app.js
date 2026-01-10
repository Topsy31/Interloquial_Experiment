/**
 * Interloquial Experiment - Main Application Logic
 */

// Application configuration
const CONFIG = {
    // Contact email for GDPR queries (update this)
    contactEmail: 'experiment@interloquial.com',

    // Sample article URL (can be changed after testing)
    sampleArticleUrl: 'https://www.cats.org.uk/cats-blog/keeping-your-cat-safe-in-winter',

    // Total number of evaluations
    totalEvaluations: 9
};

/**
 * Initialize the application
 */
document.addEventListener('DOMContentLoaded', function() {
    // Update contact email where displayed
    const emailElements = document.querySelectorAll('#contact-email');
    emailElements.forEach(el => {
        el.textContent = CONFIG.contactEmail;
    });
});

/**
 * Generate a random pseudonym for anonymous participants
 */
function generatePseudonym() {
    const adjectives = [
        'Swift', 'Bright', 'Calm', 'Keen', 'Bold',
        'Wise', 'Quick', 'Warm', 'Cool', 'Sharp',
        'Brave', 'Clear', 'Fair', 'Kind', 'True'
    ];
    const nouns = [
        'Fox', 'Owl', 'Bear', 'Wolf', 'Hawk',
        'Deer', 'Lynx', 'Crow', 'Hare', 'Seal',
        'Robin', 'Otter', 'Finch', 'Wren', 'Swan'
    ];
    const adj = adjectives[Math.floor(Math.random() * adjectives.length)];
    const noun = nouns[Math.floor(Math.random() * nouns.length)];
    const num = Math.floor(Math.random() * 1000);
    return `${adj}${noun}${num}`;
}

/**
 * Generate randomised evaluation order
 * Ensures styles are evenly distributed and categories are interleaved
 */
function generateStyleOrder() {
    const styles = ['minimal', 'instruction', 'interloquial'];
    const categories = ['app', 'prose', 'art'];

    // Create all 9 combinations
    const combinations = [];
    styles.forEach(style => {
        categories.forEach(category => {
            combinations.push({ style, category });
        });
    });

    // Shuffle using Fisher-Yates algorithm
    for (let i = combinations.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [combinations[i], combinations[j]] = [combinations[j], combinations[i]];
    }

    // Assign display labels
    return combinations.map((combo, index) => ({
        ...combo,
        displayLabel: `Output ${index + 1}`
    }));
}

/**
 * Validate email format
 */
function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

/**
 * Format date for display
 */
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-GB', {
        day: 'numeric',
        month: 'long',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

/**
 * Show loading state
 */
function showLoading(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.innerHTML = '<div class="loading"><div class="spinner"></div></div>';
    }
}

/**
 * Hide loading state
 */
function hideLoading(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        const loader = element.querySelector('.loading');
        if (loader) {
            loader.remove();
        }
    }
}

/**
 * Show error message
 */
function showError(message, containerId) {
    const container = document.getElementById(containerId);
    if (container) {
        const errorDiv = document.createElement('div');
        errorDiv.className = 'info-box warning';
        errorDiv.textContent = message;
        container.prepend(errorDiv);

        // Auto-remove after 5 seconds
        setTimeout(() => errorDiv.remove(), 5000);
    }
}

/**
 * Export responses for debugging
 */
function exportResponses() {
    const participant = JSON.parse(sessionStorage.getItem('participant') || '{}');
    const responses = JSON.parse(sessionStorage.getItem('responses') || '[]');

    const exportData = {
        participant,
        responses,
        exportedAt: new Date().toISOString()
    };

    const blob = new Blob([JSON.stringify(exportData, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `experiment-responses-${participant.pseudonym || 'unknown'}.json`;
    a.click();
    URL.revokeObjectURL(url);
}

/**
 * Clear session data (for testing)
 */
function clearSession() {
    sessionStorage.removeItem('participant');
    sessionStorage.removeItem('participantId');
    sessionStorage.removeItem('responses');
    sessionStorage.removeItem('currentStep');
    console.log('Session cleared');
}

// Expose functions for debugging
window.experimentDebug = {
    exportResponses,
    clearSession,
    generatePseudonym,
    generateStyleOrder,
    getParticipant: () => JSON.parse(sessionStorage.getItem('participant') || '{}'),
    getResponses: () => JSON.parse(sessionStorage.getItem('responses') || '[]')
};
