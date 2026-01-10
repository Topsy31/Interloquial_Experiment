(function() {
    'use strict';

    const WORDS_PER_MINUTE = 238;

    const textInput = document.getElementById('text-input');
    const results = document.getElementById('results');

    function stripHtmlTags(text) {
        return text.replace(/<[^>]*>/g, '');
    }

    function countWords(text) {
        const cleanedText = stripHtmlTags(text).trim();
        if (cleanedText === '') {
            return 0;
        }
        const words = cleanedText.split(/\s+/);
        return words.length;
    }

    function calculateReadingTime(wordCount) {
        const totalSeconds = Math.round((wordCount / WORDS_PER_MINUTE) * 60);
        const minutes = Math.floor(totalSeconds / 60);
        const seconds = totalSeconds % 60;
        return { minutes, seconds };
    }

    function formatReadingTime(minutes, seconds) {
        return `${minutes} minutes, ${seconds} seconds`;
    }

    function updateReadingTime() {
        const text = textInput.value;
        const wordCount = countWords(text);
        const { minutes, seconds } = calculateReadingTime(wordCount);
        results.textContent = formatReadingTime(minutes, seconds);
    }

    textInput.addEventListener('input', updateReadingTime);
})();
