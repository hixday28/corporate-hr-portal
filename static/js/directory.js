const copyButtons = document.querySelectorAll("[data-copy]");
const toast = document.getElementById("copy-toast");

function showToast(message) {
    if (!toast) return;
    toast.textContent = message;
    toast.classList.add("show");
    window.setTimeout(() => toast.classList.remove("show"), 1800);
}

async function copyText(value) {
    if (navigator.clipboard) {
        await navigator.clipboard.writeText(value);
        return;
    }
    const input = document.createElement("input");
    input.value = value;
    document.body.appendChild(input);
    input.select();
    document.execCommand("copy");
    input.remove();
}

copyButtons.forEach((button) => {
    button.addEventListener("click", async () => {
        await copyText(button.dataset.copy);
        showToast("Контакт скопирован");
    });
});
