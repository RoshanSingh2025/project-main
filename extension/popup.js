const claimBox = document.getElementById("claim");
const resultDiv = document.getElementById("result");
const sourcesDiv = document.getElementById("sources");

// Load selected text
chrome.storage.local.get(["selectedText"], (data) => {
    if (data.selectedText) {
        claimBox.value = data.selectedText;
    }
});

document.getElementById("checkBtn").addEventListener("click", async () => {
    const claim = claimBox.value.trim();

    if (!claim) {
        resultDiv.innerHTML = " Enter a claim";
        return;
    }

    resultDiv.innerHTML = " Checking...";
    sourcesDiv.innerHTML = "";

    try {
        const response = await fetch("http://127.0.0.1:8000/check", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ claim })
        });

        const data = await response.json();

        if (data.error) {
            resultDiv.innerHTML = "❌ " + data.error;
            return;
        }

        //  Verdict Color
        let verdictText = data.verdict;
        let color = "black";

        if (verdictText.toLowerCase().includes("false")) color = "red";
        if (verdictText.toLowerCase().includes("true")) color = "green";

        resultDiv.innerHTML = `
            <h3 style="color:${color}">${verdictText}</h3>
        `;

        //  Sources
        sourcesDiv.innerHTML = "<h4>Sources:</h4>";

        data.sources.forEach(s => {
            let reliability = " Medium";

            if (s.url.includes(".gov") || s.url.includes(".edu")) {
                reliability = " High";
            }

            sourcesDiv.innerHTML += `
                ${reliability} → 
                <a href="${s.url}" target="_blank">${s.title}</a><br>
            `;
        });

    } catch (err) {
        resultDiv.innerHTML = " Server not reachable";
    }
});