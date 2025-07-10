// Waldorf UI Framework v3.2

// Theme Management
class ThemeManager {
    constructor() {
        this.theme = localStorage.getItem('waldorf-theme') || 'dark';
        this.init();
    }

    init() {
        document.body.classList.add(`waldorf-theme-${this.theme}`);
        this.setupThemeToggle();
        this.setupSystemThemeDetection();
    }

    setupThemeToggle() {
        const toggleBtn = document.querySelector('.theme-toggle');
        if (toggleBtn) {
            toggleBtn.addEventListener('click', () => this.toggleTheme());
        }
    }

    setupSystemThemeDetection() {
        const mediaQuery = window.matchMedia('(prefers-color-scheme: dark)');
        mediaQuery.addEventListener('change', (e) => {
            if (!localStorage.getItem('waldorf-theme')) {
                this.setTheme(e.matches ? 'dark' : 'light');
            }
        });
    }

    toggleTheme() {
        const newTheme = this.theme === 'dark' ? 'light' : 'dark';
        this.setTheme(newTheme);
        ToastManager.show(`Switched to ${newTheme} mode`, 'info');
    }

    setTheme(theme) {
        document.body.classList.remove(`waldorf-theme-${this.theme}`);
        document.body.classList.add(`waldorf-theme-${theme}`);
        this.theme = theme;
        localStorage.setItem('waldorf-theme', theme);
    }
}

// Toast Notifications
class ToastManager {
    static container = null;

    static init() {
        if (!this.container) {
            this.container = document.createElement('div');
            this.container.className = 'toast-container';
            document.body.appendChild(this.container);
        }
    }

    static show(message, type = 'info', duration = 3000) {
        this.init();
        
        const toast = document.createElement('div');
        toast.className = `waldorf-toast ${type}`;
        toast.innerHTML = `
            <i class="icon ${this.getIconForType(type)}"></i>
            <span>${message}</span>
        `;
        
        this.container.appendChild(toast);
        
        // Trigger animation
        requestAnimationFrame(() => {
            toast.classList.add('show');
        });

        // Auto dismiss
        setTimeout(() => {
            toast.classList.remove('show');
            setTimeout(() => toast.remove(), 300);
        }, duration);
    }

    static getIconForType(type) {
        switch (type) {
            case 'success': return 'icon-check';
            case 'error': return 'icon-x';
            case 'warning': return 'icon-alert-triangle';
            default: return 'icon-info';
        }
    }
}

// Card Animations
class CardAnimator {
    static init() {
        this.setupCardAnimations();
        this.setupIntersectionObserver();
    }

    static setupCardAnimations() {
        const cards = document.querySelectorAll('.status-card, .action-card');
        cards.forEach(card => {
            card.addEventListener('mouseenter', () => {
                card.style.transform = 'translateY(-8px)';
                card.style.boxShadow = 'var(--shadow-lg)';
            });

            card.addEventListener('mouseleave', () => {
                card.style.transform = '';
                card.style.boxShadow = '';
            });
        });
    }

    static setupIntersectionObserver() {
        const observer = new IntersectionObserver(
            (entries) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add('fade-in');
                        observer.unobserve(entry.target);
                    }
                });
            },
            { threshold: 0.1 }
        );

        document.querySelectorAll('.card-grid > *, .action-grid > *').forEach(
            el => observer.observe(el)
        );
    }
}

// Form Validation
class FormValidator {
    static init() {
        this.setupFormValidation();
    }

    static setupFormValidation() {
        const forms = document.querySelectorAll('form');
        forms.forEach(form => {
            form.addEventListener('submit', (e) => {
                if (!form.checkValidity()) {
                    e.preventDefault();
                    this.showValidationErrors(form);
                }
            });

            // Real-time validation
            form.querySelectorAll('input, select, textarea').forEach(input => {
                input.addEventListener('input', () => {
                    this.validateField(input);
                });

                input.addEventListener('blur', () => {
                    this.validateField(input);
                });
            });
        });
    }

    static validateField(field) {
        if (field.checkValidity()) {
            field.classList.remove('invalid');
            field.classList.add('valid');
        } else {
            field.classList.remove('valid');
            field.classList.add('invalid');
        }
    }

    static showValidationErrors(form) {
        form.querySelectorAll('input, select, textarea').forEach(field => {
            this.validateField(field);
            if (!field.checkValidity()) {
                ToastManager.show(field.validationMessage, 'error');
            }
        });
    }
}

// Navigation
class NavigationManager {
    static init() {
        this.setupMobileNav();
        this.highlightCurrentPage();
    }

    static setupMobileNav() {
        const navToggle = document.querySelector('.nav-toggle');
        const navLinks = document.querySelector('.nav-links');
        
        if (navToggle && navLinks) {
            navToggle.addEventListener('click', () => {
                navLinks.classList.toggle('show');
                navToggle.setAttribute(
                    'aria-expanded',
                    navLinks.classList.contains('show')
                );
            });
        }
    }

    static highlightCurrentPage() {
        const currentPath = window.location.pathname;
        document.querySelectorAll('.nav-link').forEach(link => {
            if (link.getAttribute('href') === currentPath) {
                link.classList.add('active');
            }
        });
    }
}

// Data Loading States
class LoadingManager {
    static showLoading(element) {
        element.classList.add('loading');
        element.setAttribute('aria-busy', 'true');
    }

    static hideLoading(element) {
        element.classList.remove('loading');
        element.setAttribute('aria-busy', 'false');
    }

    static async loadWithSpinner(element, loadingFn) {
        this.showLoading(element);
        try {
            await loadingFn();
        } finally {
            this.hideLoading(element);
        }
    }
}

// Initialize Framework
document.addEventListener('DOMContentLoaded', () => {
    // Initialize all managers
    new ThemeManager();
    ToastManager.init();
    CardAnimator.init();
    FormValidator.init();
    NavigationManager.init();

    // Add smooth scroll behavior
    document.documentElement.style.scrollBehavior = 'smooth';
});

// Export managers for external use
window.WaldorfUI = {
    ThemeManager,
    ToastManager,
    CardAnimator,
    FormValidator,
    NavigationManager,
    LoadingManager
}; 