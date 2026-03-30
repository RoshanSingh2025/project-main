document.addEventListener("mouseup", () => {
    const selectedText = window.getSelection().toString().trim();

    if (selectedText.length > 10) {
        chrome.storage.local.set({ selectedText });
    }
});