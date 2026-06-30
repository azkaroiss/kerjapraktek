const searchInput = document.getElementById("searchInput");
const perPageSelect = document.getElementById("perPageSelect");

perPageSelect.addEventListener("change", function () {

    const url = new URL(window.location.href);

    url.searchParams.set("per_page", this.value);
    url.searchParams.set("page", 1);

    const currentSearch = searchInput.value.trim();

    if (currentSearch) {
        url.searchParams.set("search", currentSearch);
    } else {
        url.searchParams.delete("search");
    }

    window.location.href = url.toString();
});

// Modal detail reject
function openRejectPopup(el) {
    const text = el.dataset.full;
    if (!text) return;
    document.getElementById('rejectPopupContent').textContent = text;
    document.getElementById('rejectPopupOverlay').style.display = 'flex';
    document.body.style.overflow = 'hidden';
}

document.addEventListener('keydown', function(e) {
    if (e.key === 'Escape') closeRejectPopup();
});

function closeRejectPopup() {
    document.getElementById('rejectPopupOverlay').style.display = 'none';
    document.body.style.overflow = 'auto';
}

// Auto-calculate sticky left positions
document.addEventListener('DOMContentLoaded', function () {
    const table = document.querySelector('.table');
    if (!table) return;

    const stickyIndexes = [0, 1, 2]; // kolom ke-1, 2, 3 (0-based)
    let accumulated = 0;

    stickyIndexes.forEach(i => {
        const cells = table.querySelectorAll(`tr > *:nth-child(${i + 1})`);
        const width = cells[0]?.offsetWidth || 0;

        cells.forEach(cell => {
            cell.style.position = 'sticky';
            cell.style.left = accumulated + 'px';
            cell.style.zIndex = i === 2 ? '2' : '2';
            cell.style.background = cell.closest('thead') ? '#f8fafc' : '#ffffff';
        });

        if (i === 2) {
            cells.forEach(cell => {
                cell.style.boxShadow = '4px 0 8px rgba(15, 23, 42, 0.04)';
            });
        }

        accumulated += width;
    });
});