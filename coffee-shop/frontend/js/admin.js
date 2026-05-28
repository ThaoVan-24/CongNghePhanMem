/**
 * Aroma Blend - Admin Dashboard JS
 * Handles CRUD operations, form validations, live image previews, statistics and toasts
 */

const API_BASE_URL = 'http://127.0.0.1:5000/api';
let categoriesList = [];
let deleteTargetId = null;

// Bootstrap Modal and Toast Instances
let productModalInstance = null;
let deleteModalInstance = null;
let toastInstance = null;

// DOM Elements
const productsTableBody = document.getElementById('productsTableBody');
const tableLoadingSpinner = document.getElementById('tableLoadingSpinner');
const tableEmptyState = document.getElementById('tableEmptyState');
const adminSearchInput = document.getElementById('adminSearchInput');
const adminCategoryFilter = document.getElementById('adminCategoryFilter');
const reloadTableBtn = document.getElementById('reloadTableBtn');

// Stat Elements
const statTotal = document.getElementById('statTotal');
const statInStock = document.getElementById('statInStock');
const statOutOfStock = document.getElementById('statOutOfStock');
const statCategories = document.getElementById('statCategories');

// Modal & Form Elements
const productModal = document.getElementById('productModal');
const productModalTitle = document.getElementById('productModalTitle');
const productForm = document.getElementById('productForm');
const addProductBtn = document.getElementById('addProductBtn');
const formProductId = document.getElementById('formProductId');
const formProductName = document.getElementById('formProductName');
const formProductPrice = document.getElementById('formProductPrice');
const formProductCategory = document.getElementById('formProductCategory');
const formProductStatus = document.getElementById('formProductStatus');
const formProductImage = document.getElementById('formProductImage');
const formProductDescription = document.getElementById('formProductDescription');
const formImagePreview = document.getElementById('formImagePreview');

// Deletion Elements
const deleteModal = document.getElementById('deleteModal');
const deleteProductName = document.getElementById('deleteProductName');
const confirmDeleteBtn = document.getElementById('confirmDeleteBtn');

// Toast Elements
const actionToast = document.getElementById('actionToast');
const toastIcon = document.getElementById('toastIcon');
const toastMessage = document.getElementById('toastMessage');

document.addEventListener('DOMContentLoaded', () => {
    // Initialize Bootstrap Components
    productModalInstance = new bootstrap.Modal(productModal);
    deleteModalInstance = new bootstrap.Modal(deleteModal);
    toastInstance = new bootstrap.Toast(actionToast, { delay: 3500 });
    
    initApp();
});

function initApp() {
    loadCategories();
    loadProductsTable();
    setupEventListeners();
}

/**
 * Setup DOM event listeners
 */
function setupEventListeners() {
    // Reload Table Button
    reloadTableBtn.addEventListener('click', () => {
        loadProductsTable();
        loadCategories();
    });

    // Filters and Search (with 300ms debounce)
    let searchTimeout = null;
    adminSearchInput.addEventListener('input', () => {
        clearTimeout(searchTimeout);
        searchTimeout = setTimeout(() => loadProductsTable(), 300);
    });
    
    adminCategoryFilter.addEventListener('change', () => {
        loadProductsTable();
    });

    // Image URL live preview
    formProductImage.addEventListener('input', (e) => {
        const url = e.target.value.trim();
        updateImagePreview(url);
    });

    // Add Product Button
    addProductBtn.addEventListener('click', () => {
        openModalForCreate();
    });

    // Form submission
    productForm.addEventListener('submit', (e) => {
        e.preventDefault();
        handleFormSubmit();
    });

    // Confirm Deletion Button
    confirmDeleteBtn.addEventListener('click', () => {
        if (deleteTargetId) {
            executeProductDelete(deleteTargetId);
        }
    });

    // Reset validations on modal hidden
    productModal.addEventListener('hidden.bs.modal', () => {
        productForm.classList.remove('was-validated');
        productForm.reset();
        formProductId.value = '';
        updateImagePreview('');
    });
}

/**
 * Update Image Preview Box
 */
function updateImagePreview(url) {
    const fallbackImage = 'https://images.unsplash.com/photo-1509042239860-f550ce710b93?w=600&auto=format&fit=crop&q=60';
    if (url) {
        formImagePreview.src = url;
    } else {
        formImagePreview.src = fallbackImage;
    }
}

/**
 * Show Toast Notification
 * @param {string} message - Notification text
 * @param {string} type - 'success' or 'danger'
 */
function showToast(message, type = 'success') {
    actionToast.classList.remove('toast-success', 'toast-danger');
    
    if (type === 'success') {
        actionToast.classList.add('toast-success');
        toastIcon.className = 'bi bi-check-circle-fill text-success fs-4 me-2';
    } else {
        actionToast.classList.add('toast-danger');
        toastIcon.className = 'bi bi-exclamation-triangle-fill text-danger fs-4 me-2';
    }
    
    toastMessage.textContent = message;
    toastInstance.show();
}

/**
 * Fetch and load Categories from backend
 */
async function loadCategories() {
    try {
        const response = await fetch(`${API_BASE_URL}/categories`);
        if (!response.ok) throw new Error('Không thể tải danh mục.');
        
        categoriesList = await response.json();
        
        // Populate Admin Filter
        populateCategoryFilter(categoriesList);
        
        // Populate Modal Dropdown
        populateCategoryDropdown(categoriesList);
        
        // Update stats
        statCategories.textContent = categoriesList.length;
    } catch (error) {
        console.error('Error fetching categories:', error);
        showToast('Không thể tải danh mục sản phẩm từ máy chủ.', 'danger');
    }
}

function populateCategoryFilter(categories) {
    // Keep first option "Tất cả danh mục"
    const currentVal = adminCategoryFilter.value;
    adminCategoryFilter.innerHTML = '<option value="all">Tất cả danh mục</option>';
    
    categories.forEach(cat => {
        const opt = document.createElement('option');
        opt.value = cat.id;
        opt.textContent = cat.name;
        adminCategoryFilter.appendChild(opt);
    });
    
    adminCategoryFilter.value = currentVal;
}

function populateCategoryDropdown(categories) {
    formProductCategory.innerHTML = '<option value="" disabled selected>Chọn danh mục...</option>';
    categories.forEach(cat => {
        const opt = document.createElement('option');
        opt.value = cat.id;
        opt.textContent = cat.name;
        formProductCategory.appendChild(opt);
    });
}

/**
 * Fetch and load products to Populate the Admin Table
 */
async function loadProductsTable() {
    try {
        tableLoadingSpinner.classList.remove('d-none');
        productsTableBody.classList.add('d-none');
        tableEmptyState.classList.add('d-none');

        const search = adminSearchInput.value.trim();
        const catId = adminCategoryFilter.value;

        // Construct URL query parameters
        let url = `${API_BASE_URL}/products`;
        const params = [];
        if (catId !== 'all') params.push(`category_id=${catId}`);
        if (search) params.push(`search=${encodeURIComponent(search)}`);
        
        if (params.length > 0) {
            url += `?${params.join('&')}`;
        }

        const response = await fetch(url);
        if (!response.ok) throw new Error('Không thể tải sản phẩm.');
        
        const products = await response.json();
        
        // Hide Spinner
        tableLoadingSpinner.classList.add('d-none');
        
        if (products.length === 0) {
            tableEmptyState.classList.remove('d-none');
            productsTableBody.innerHTML = '';
        } else {
            productsTableBody.classList.remove('d-none');
            renderAdminTable(products);
        }
        
        // Update stats card values
        calculateStatistics(products);
    } catch (error) {
        console.error('Error fetching table products:', error);
        tableLoadingSpinner.classList.add('d-none');
        productsTableBody.innerHTML = '';
        tableEmptyState.classList.remove('d-none');
        showToast('Có lỗi xảy ra khi kết nối máy chủ dữ liệu.', 'danger');
    }
}

/**
 * Render database products into HTML table rows
 */
function renderAdminTable(products) {
    productsTableBody.innerHTML = '';
    
    products.forEach(product => {
        const formattedPrice = new Intl.NumberFormat('vi-VN').format(product.price);
        const imageSrc = product.image_url || 'https://images.unsplash.com/photo-1509042239860-f550ce710b93?w=600&auto=format&fit=crop&q=60';
        
        const statusBadge = product.status === 'Còn hàng' 
            ? `<span class="admin-badge badge-active"><i class="bi bi-check2 me-1"></i>Còn hàng</span>`
            : `<span class="admin-badge badge-inactive"><i class="bi bi-x me-1"></i>Hết hàng</span>`;

        const row = document.createElement('tr');
        row.innerHTML = `
            <td class="ps-4 fw-semibold text-muted">#${product.id}</td>
            <td>
                <img src="${imageSrc}" class="table-img" alt="${product.name}" onerror="this.src='https://images.unsplash.com/photo-1509042239860-f550ce710b93?w=600&auto=format&fit=crop&q=60'">
            </td>
            <td>
                <div class="fw-bold text-dark-brown">${product.name}</div>
                <div class="text-muted fs-8 text-truncate" style="max-width: 250px;" title="${product.description || ''}">
                    ${product.description || 'Không có mô tả ngắn.'}
                </div>
            </td>
            <td>
                <span class="badge bg-light text-dark border">${product.category_name}</span>
            </td>
            <td class="text-end fw-bold text-medium-coffee">${formattedPrice} đ</td>
            <td class="text-center">${statusBadge}</td>
            <td class="fs-7 text-muted">${product.created_at || ''}</td>
            <td class="text-center pe-4">
                <div class="d-flex justify-content-center gap-2">
                    <button class="btn btn-outline-primary btn-sm rounded-circle" onclick="openModalForEdit(${product.id})" title="Sửa sản phẩm">
                        <i class="bi bi-pencil-square"></i>
                    </button>
                    <button class="btn btn-outline-danger btn-sm rounded-circle" onclick="openDeleteConfirmModal(${product.id}, '${product.name.replace(/'/g, "\\'")}')" title="Xóa sản phẩm">
                        <i class="bi bi-trash"></i>
                    </button>
                </div>
            </td>
        `;
        productsTableBody.appendChild(row);
    });
}

/**
 * Recalculate statistics from fetched list
 */
function calculateStatistics(products) {
    let total = products.length;
    let inStock = 0;
    let outOfStock = 0;
    
    products.forEach(p => {
        if (p.status === 'Còn hàng') {
            inStock++;
        } else {
            outOfStock++;
        }
    });

    statTotal.textContent = total;
    statInStock.textContent = inStock;
    statOutOfStock.textContent = outOfStock;
}

/**
 * Setup modal fields for Product Creation
 */
function openModalForCreate() {
    productForm.reset();
    formProductId.value = '';
    productModalTitle.textContent = 'Thêm sản phẩm mới';
    updateImagePreview('');
    
    // Set default value for Status
    formProductStatus.value = 'Còn hàng';
    
    productModalInstance.show();
}

/**
 * Fetch existing product details and fill the Edit Form
 */
async function openModalForEdit(productId) {
    try {
        const response = await fetch(`${API_BASE_URL}/products/${productId}`);
        if (!response.ok) throw new Error('Không thể tải chi tiết sản phẩm.');
        
        const product = await response.json();
        
        // Fill form fields
        formProductId.value = product.id;
        formProductName.value = product.name;
        formProductPrice.value = product.price;
        formProductCategory.value = product.category_id || '';
        formProductStatus.value = product.status;
        formProductImage.value = product.image_url || '';
        formProductDescription.value = product.description || '';
        
        // Update title and image preview
        productModalTitle.textContent = `Sửa sản phẩm #${product.id}`;
        updateImagePreview(product.image_url);
        
        productModalInstance.show();
    } catch (error) {
        console.error('Error fetching product details:', error);
        showToast('Không thể tải thông tin sản phẩm.', 'danger');
    }
}

// Map global functions to window so inline onclick attributes work
window.openModalForEdit = openModalForEdit;
window.openDeleteConfirmModal = openDeleteConfirmModal;

/**
 * Handle form submit for Create or Update
 */
async function handleFormSubmit() {
    // Custom validate client-side
    const name = formProductName.value.trim();
    const price = parseFloat(formProductPrice.value);
    const category = formProductCategory.value;
    
    let isValid = true;
    
    if (!name) {
        formProductName.classList.add('is-invalid');
        isValid = false;
    } else {
        formProductName.classList.remove('is-invalid');
    }
    
    if (isNaN(price) || price <= 0) {
        formProductPrice.classList.add('is-invalid');
        isValid = false;
    } else {
        formProductPrice.classList.remove('is-invalid');
    }
    
    if (!category) {
        formProductCategory.classList.add('is-invalid');
        isValid = false;
    } else {
        formProductCategory.classList.remove('is-invalid');
    }
    
    if (!isValid) {
        productForm.classList.add('was-validated');
        return;
    }

    const payload = {
        name: name,
        price: price,
        category_id: parseInt(category),
        status: formProductStatus.value,
        image_url: formProductImage.value.trim(),
        description: formProductDescription.value.trim()
    };
    
    const productId = formProductId.value;
    const isEditing = productId !== '';
    
    const url = isEditing 
        ? `${API_BASE_URL}/products/${productId}` 
        : `${API_BASE_URL}/products`;
        
    const method = isEditing ? 'PUT' : 'POST';

    try {
        const response = await fetch(url, {
            method: method,
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        });
        
        const result = await response.json();
        
        if (response.ok && result.success) {
            productModalInstance.hide();
            showToast(result.message, 'success');
            loadProductsTable();
        } else {
            showToast(result.message || 'Đã có lỗi xảy ra từ máy chủ.', 'danger');
        }
    } catch (error) {
        console.error('Error submitting form:', error);
        showToast('Có lỗi xảy ra khi thực hiện lưu dữ liệu.', 'danger');
    }
}

/**
 * Open Delete Confirmation Dialog
 */
function openDeleteConfirmModal(productId, productName) {
    deleteTargetId = productId;
    deleteProductName.textContent = productName;
    deleteModalInstance.show();
}

/**
 * Execute AJAX Delete call to API
 */
async function executeProductDelete(productId) {
    try {
        const response = await fetch(`${API_BASE_URL}/products/${productId}`, {
            method: 'DELETE'
        });
        
        const result = await response.json();
        
        deleteModalInstance.hide();
        
        if (response.ok && result.success) {
            showToast(result.message, 'success');
            loadProductsTable();
        } else {
            showToast(result.message || 'Xóa sản phẩm thất bại.', 'danger');
        }
    } catch (error) {
        console.error('Error deleting product:', error);
        deleteModalInstance.hide();
        showToast('Lỗi máy chủ khi yêu cầu xóa sản phẩm.', 'danger');
    } finally {
        deleteTargetId = null;
    }
}
