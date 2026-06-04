(function () {
    const feed = document.getElementById('news-feed');
    const sentinel = document.getElementById('feed-sentinel');
    if (!feed || !sentinel) {
        return;
    }

    let nextPage = 2;
    let loading = false;
    let hasNext = true;

    function renderItem(item) {
        const article = document.createElement('article');
        article.className = 'card news-card';
        article.innerHTML = `
            <div class="meta">
                <span class="pill">${item.category}</span>
                <span>${item.published_at}</span>
            </div>
            <h2>${item.title}</h2>
            <p>${item.text}</p>
            <small>Автор: ${item.author}</small>
        `;
        feed.append(article);
    }

    async function loadMore() {
        if (loading || !hasNext) {
            return;
        }
        loading = true;
        const response = await fetch(`/news/api/feed/?page=${nextPage}`);
        const data = await response.json();
        data.items.forEach(renderItem);
        hasNext = data.has_next;
        nextPage = data.next_page || nextPage;
        sentinel.textContent = hasNext ? 'Загрузка новостей...' : 'Все новости загружены';
        loading = false;
    }

    const observer = new IntersectionObserver((entries) => {
        if (entries[0].isIntersecting) {
            loadMore();
        }
    }, { rootMargin: '200px' });

    observer.observe(sentinel);
})();
