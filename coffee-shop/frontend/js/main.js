/**
 * Aroma Blend - Client Storefront JS
 * Handles dynamic rendering of products and categories, filtering and search
 */

const API_BASE_URL = 'http://127.0.0.1:5000/api';
let activeCategory = 'all';
let searchQuery = '';
let searchTimeout = null;

// DOM Elements
const categoryFiltersContainer = document.getElementById('categoryFilters');
const searchInput = document.getElementById('searchInput');
const productGrid = document.getElementById('productGrid');
const loadingSpinner = document.getElementById('menuLoadingSpinner');
const emptyState = document.getElementById('emptyState');
const resetFiltersBtn = document.getElementById('resetFiltersBtn');

document.addEventListener('DOMContentLoaded', () => {
    initApp();
});

function initApp() {
    loadCategories();
    loadProducts();
    setupEventListeners();
}

/**
 * Setup DOM event listeners
 */
function setupEventListeners() {
    // Search input event with 300ms debounce
    searchInput.addEventListener('input', (e) => {
        clearTimeout(searchTimeout);
        searchQuery = e.target.value.trim();
        searchTimeout = setTimeout(() => {
            loadProducts();
        }, 300);
    });

    // Reset filters button in Empty State
    resetFiltersBtn.addEventListener('click', () => {
        searchInput.value = '';
        searchQuery = '';
        activeCategory = 'all';
        
        // Reset active state in category buttons
        const categoryButtons = categoryFiltersContainer.querySelectorAll('button');
        categoryButtons.forEach(btn => {
            if (btn.getAttribute('data-category') === 'all') {
                btn.classList.add('active');
            } else {
                btn.classList.remove('active');
            }
        });
        
        loadProducts();
    });
}

/**
 * Fetch and render categories from backend
 */
async function loadCategories() {
    try {
        const response = await fetch(`${API_BASE_URL}/categories`);
        if (!response.ok) throw new Error('Không thể tải danh mục.');
        
        const categories = await response.json();
        renderCategoryFilters(categories);
    } catch (error) {
        console.error('Error fetching categories:', error);
    }
}

/**
 * Render category filter buttons
 */
function renderCategoryFilters(categories) {
    // Keep the "Tất cả" button and clear others
    const allBtn = document.getElementById('filterBtnAll');
    categoryFiltersContainer.innerHTML = '';
    categoryFiltersContainer.appendChild(allBtn);

    categories.forEach(cat => {
        const button = document.createElement('button');
        button.type = 'button';
        button.className = 'btn btn-outline-coffee rounded-pill px-4 py-2';
        button.setAttribute('data-category', cat.id);
        button.innerHTML = cat.name;
        
        button.addEventListener('click', () => {
            // Update active states
            const activeBtn = categoryFiltersContainer.querySelector('.active');
            if (activeBtn) activeBtn.classList.remove('active');
            button.classList.add('active');
            
            activeCategory = cat.id;
            loadProducts();
        });
        
        categoryFiltersContainer.appendChild(button);
    });

    // Add event listener to "All" button
    allBtn.addEventListener('click', () => {
        const activeBtn = categoryFiltersContainer.querySelector('.active');
        if (activeBtn) activeBtn.classList.remove('active');
        allBtn.classList.add('active');
        
        activeCategory = 'all';
        loadProducts();
    });
}

/**
 * Fetch and render products with current filters
 */
async function loadProducts() {
    try {
        // Show loading spinner, hide grid and empty state
        loadingSpinner.classList.remove('d-none');
        productGrid.classList.add('d-none');
        emptyState.classList.add('d-none');

        // Construct URL with query parameters
        let url = `${API_BASE_URL}/products`;
        const params = [];
        if (activeCategory !== 'all') {
            params.push(`category_id=${activeCategory}`);
        }
        if (searchQuery) {
            params.push(`search=${encodeURIComponent(searchQuery)}`);
        }
        if (params.length > 0) {
            url += `?${params.join('&')}`;
        }

        const response = await fetch(url);
        if (!response.ok) throw new Error('Không thể tải sản phẩm.');
        
        const products = await response.json();
        
        // Hide spinner
        loadingSpinner.classList.add('d-none');
        
        if (products.length === 0) {
            emptyState.classList.remove('d-none');
        } else {
            productGrid.classList.remove('d-none');
            renderProducts(products);
        }
    } catch (error) {
        console.error('Error fetching products:', error);
        loadingSpinner.classList.add('d-none');
        productGrid.innerHTML = `
            <div class="col-12 text-center py-5">
                <i class="bi bi-exclamation-triangle display-1 text-danger"></i>
                <h4 class="mt-3 text-dark-brown">Đã xảy ra lỗi kết nối</h4>
                <p class="text-muted">Không thể tải dữ liệu từ máy chủ. Vui lòng kiểm tra lại kết nối backend hoặc xem file README để thiết lập.</p>
            </div>
        `;
        productGrid.classList.remove('d-none');
    }
}

/**
 * Render product cards into the grid
 */
function renderProducts(products) {
    productGrid.innerHTML = '';
    
    products.forEach(product => {
        // Format price to VND
        const formattedPrice = new Intl.NumberFormat('vi-VN').format(product.price);
        
        // Fallback default image if URL is missing or invalid
        const imageSrc = product.image_url || 'https://images.unsplash.com/photo-1509042239860-f550ce710b93?w=600&auto=format&fit=crop&q=60';
        
        // Status badge configuration
        const isOutOfStock = product.status === 'Hết hàng';
        const badgeClass = isOutOfStock ? 'badge-outofstock' : 'badge-instock';
        const badgeText = product.status;
        const opacityClass = isOutOfStock ? 'opacity-75' : '';

        const cardCol = document.createElement('div');
        cardCol.className = `col animate-fade-in-up ${opacityClass}`;
        
        cardCol.innerHTML = `
            <div class="card product-card">
                <div class="product-img-wrapper">
                    <span class="status-badge ${badgeClass}">${badgeText}</span>
                    <img src="${imageSrc}" class="product-img" alt="${product.name}" onerror="this.src='https://images.unsplash.com/photo-1509042239860-f550ce710b93?w=600&auto=format&fit=crop&q=60'">
                </div>
                <div class="product-card-body">
                    <span class="product-category">${product.category_name}</span>
                    <h3 class="product-title">${product.name}</h3>
                    <p class="product-desc">${product.description || 'Không có mô tả ngắn.'}</p>
                    <div class="product-price-wrapper d-flex align-items-center justify-content-between">
                        <div class="product-price">
                            ${formattedPrice}<span class="product-currency">đ</span>
                        </div>
                        <button class="btn btn-gold btn-sm rounded-pill px-3" ${isOutOfStock ? 'disabled' : ''} id="orderBtn-${product.id}">
                            ${isOutOfStock ? 'Hết hàng' : '<i class="bi bi-cart-plus me-1"></i>Đặt mua'}
                        </button>
                    </div>
                </div>
            </div>
        `;
        
        productGrid.appendChild(cardCol);
    });
}
