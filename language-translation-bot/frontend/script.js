const inputText = document.getElementById("inputText");
const targetLanguage = document.getElementById("targetLanguage");
const translateButton = document.getElementById("translateButton");
const outputText = document.getElementById("outputText");
const statusMessage = document.getElementById("statusMessage");

const API_BASE_URL = "http://localhost:5000";

const setStatus = (message, type = "") => {
  statusMessage.textContent = message;
  statusMessage.className = `status ${type}`.trim();
};

const setLoading = (isLoading) => {
  translateButton.disabled = isLoading;
  translateButton.textContent = isLoading ? "Translating..." : "Translate";
};

translateButton.addEventListener("click", async () => {
  const text = inputText.value.trim();
  const target = targetLanguage.value;

  if (!text) {
    setStatus("Please enter text to translate.", "status--error");
    outputText.textContent = "Your translation will appear here.";
    return;
  }

  setLoading(true);
  setStatus("", "");
  outputText.textContent = "Working on it...";

  try {
    const response = await fetch(`${API_BASE_URL}/api/translate`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        text,
        source: "en",
        target,
      }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || "Translation failed.");
    }

    outputText.textContent = data.translatedText;
    setStatus("Translation complete!", "status--success");
  } catch (error) {
    outputText.textContent = "Unable to translate at the moment.";
    setStatus(error.message, "status--error");
  } finally {
    setLoading(false);
  }
});
