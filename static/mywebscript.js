"use strict";

async function RunSentimentAnalysis() {
    const input = document.getElementById("textToAnalyze");
    const output = document.getElementById("system_response");
    const text = input.value.trim();

    if (!text) {
        output.textContent = "Please enter text to analyse.";
        return;
    }

    output.textContent = "Analysing...";

    try {
        const response = await fetch(
            "/emotionDetector?textToAnalyze=" + encodeURIComponent(text)
        );
        output.textContent = await response.text();
    } catch (error) {
        output.textContent = "Unable to contact the emotion detection service.";
    }
}
