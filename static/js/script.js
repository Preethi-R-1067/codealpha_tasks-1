/**
 * MiniSocial - Interactive JavaScript
 */

document.addEventListener('DOMContentLoaded', function () {
    initPageLoader();
    initToasts();
    initLikeButtons();
    initFormValidation();
    initSmoothScroll();
    initNavbarScroll();
});

/**
 * Hide page loader after content loads
 */
function initPageLoader() {
    const loader = document.getElementById('page-loader');
    if (loader) {
        window.addEventListener('load', function () {
            setTimeout(function () {
                loader.classList.add('hidden');
            }, 400);
        });
    }
}

/**
 * Auto-dismiss toast notifications
 */
function initToasts() {
    const toasts = document.querySelectorAll('.toast');
    toasts.forEach(function (toast) {
        setTimeout(function () {
            const bsToast = bootstrap.Toast.getOrCreateInstance(toast, { delay: 4000 });
            bsToast.show();
        }, 300);
    });
}

/**
 * AJAX like button with animation
 */
function initLikeButtons() {
    document.querySelectorAll('.like-form').forEach(function (form) {
        form.addEventListener('submit', function (e) {
            e.preventDefault();

            const btn = form.querySelector('.like-btn');
            const icon = btn.querySelector('i');
            const countSpan = btn.querySelector('.like-count');
            const csrfToken = form.querySelector('[name=csrfmiddlewaretoken]').value;

            fetch(form.action, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': csrfToken,
                    'X-Requested-With': 'XMLHttpRequest',
                },
            })
                .then(function (response) { return response.json(); })
                .then(function (data) {
                    if (data.liked) {
                        btn.classList.add('liked');
                        icon.classList.remove('bi-heart');
                        icon.classList.add('bi-heart-fill');
                    } else {
                        btn.classList.remove('liked');
                        icon.classList.remove('bi-heart-fill');
                        icon.classList.add('bi-heart');
                    }
                    countSpan.textContent = data.likes_count;
                })
                .catch(function () {
                    form.submit();
                });
        });
    });
}

/**
 * Client-side form validation
 */
function initFormValidation() {
    const forms = document.querySelectorAll('form[novalidate]');
    forms.forEach(function (form) {
        form.addEventListener('submit', function (e) {
            const requiredFields = form.querySelectorAll('[required]');
            let isValid = true;

            requiredFields.forEach(function (field) {
                if (!field.value.trim()) {
                    isValid = false;
                    field.classList.add('is-invalid');
                } else {
                    field.classList.remove('is-invalid');
                }
            });

            const contentFields = form.querySelectorAll('textarea[name="content"], input[name="content"]');
            contentFields.forEach(function (field) {
                if (field.value.trim() === '') {
                    isValid = false;
                    field.classList.add('is-invalid');
                }
            });

            if (!isValid) {
                e.preventDefault();
                showToast('Please fill in all required fields.', 'warning');
            }
        });
    });
}

/**
 * Image preview utility
 */
function previewImage(input, previewId, wrapperId) {
    const preview = document.getElementById(previewId);
    const wrapper = wrapperId ? document.getElementById(wrapperId) : null;

    if (input.files && input.files[0]) {
        const file = input.files[0];
        const validTypes = ['image/jpeg', 'image/png', 'image/gif', 'image/webp'];

        if (!validTypes.includes(file.type)) {
            showToast('Please select a valid image (JPEG, PNG, GIF, WebP).', 'danger');
            input.value = '';
            return;
        }

        if (file.size > 10 * 1024 * 1024) {
            showToast('Image must be under 10MB.', 'danger');
            input.value = '';
            return;
        }

        const reader = new FileReader();
        reader.onload = function (e) {
            preview.src = e.target.result;
            if (wrapper) {
                wrapper.classList.remove('d-none');
            }
        };
        reader.readAsDataURL(file);
    }
}

/**
 * Show dynamic toast notification
 */
function showToast(message, type) {
    const container = document.querySelector('.toast-container');
    if (!container) return;

    const bgClass = {
        success: 'bg-success',
        danger: 'bg-danger',
        warning: 'bg-warning text-dark',
        info: 'bg-info',
    }[type] || 'bg-info';

    const toastEl = document.createElement('div');
    toastEl.className = 'toast show align-items-center text-white border-0 mb-2 ' + bgClass;
    toastEl.setAttribute('role', 'alert');
    toastEl.innerHTML =
        '<div class="d-flex">' +
        '<div class="toast-body">' + message + '</div>' +
        '<button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>' +
        '</div>';

    container.appendChild(toastEl);
    const bsToast = new bootstrap.Toast(toastEl, { delay: 4000 });
    bsToast.show();

    toastEl.addEventListener('hidden.bs.toast', function () {
        toastEl.remove();
    });
}

/**
 * Smooth scroll for anchor links
 */
function initSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
        anchor.addEventListener('click', function (e) {
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });
}

/**
 * Navbar shadow on scroll
 */
function initNavbarScroll() {
    const navbar = document.querySelector('.glass-nav');
    if (!navbar) return;

    window.addEventListener('scroll', function () {
        if (window.scrollY > 50) {
            navbar.style.boxShadow = '0 4px 20px rgba(0, 0, 0, 0.3)';
        } else {
            navbar.style.boxShadow = 'none';
        }
    });
}
