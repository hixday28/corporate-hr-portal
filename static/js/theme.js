(function () {
    const key = 'hr-portal-theme';
    const saved = localStorage.getItem(key) || 'light';
    document.documentElement.dataset.theme = saved;

    const button = document.getElementById('theme-toggle');
    if (!button) {
        return;
    }

    const updateText = () => {
        button.textContent = document.documentElement.dataset.theme === 'dark' ? 'Светлая' : 'Темная';
    };

    updateText();
    button.addEventListener('click', () => {
        const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
        document.documentElement.dataset.theme = next;
        localStorage.setItem(key, next);
        updateText();
    });
})();
