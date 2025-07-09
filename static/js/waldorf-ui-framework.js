/**
 * =====================================
 * 🎓 WALDORF UNIVERSITY UI FRAMEWORK
 * Modern JavaScript Framework for Enhanced Interactions
 * =====================================
 */

class WaldorfUI {
    constructor() {
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.initializeAnimations();
        this.setupNotificationSystem();
        this.setupModalSystem();
        this.setupProgressBars();
        this.setupFormEnhancements();
        this.setupTableEnhancements();
        this.setupKeyboardShortcuts();
        this.setupThemeSystem();
        this.startPerformanceMonitoring();
    }

    /* ===== EVENT LISTENERS ===== */
    setupEventListeners() {
        document.addEventListener('DOMContentLoaded', () => {
            this.initializeComponents();
            this.setupScrollEffects();
            this.setupHoverEffects();
            this.setupClickEffects();
        });

        window.addEventListener('resize', () => {
            this.handleResize();
        });

        window.addEventListener('scroll', () => {
            this.handleScroll();
        });
    }

    /* ===== ANIMATIONS ===== */
    initializeAnimations() {
        // Intersection Observer for scroll animations
        this.createIntersectionObserver();
        
        // Counter animations
        this.animateCounters();
        
        // Loading animations
        this.setupLoadingAnimations();
    }

    createIntersectionObserver() {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const element = entry.target;
                    
                    // Add animation class based on data attribute
                    const animation = element.dataset.animation || 'animate-fade-in';
                    element.classList.add(animation);
                    
                    // Trigger counter animation if it's a stat card
                    if (element.classList.contains('stat-number')) {
                        this.animateCounter(element);
                    }
                    
                    observer.unobserve(element);
                }
            });
        }, { threshold: 0.1 });

        // Observe elements with animation data
        document.querySelectorAll('[data-animation]').forEach(el => {
            observer.observe(el);
        });

        // Observe stat cards
        document.querySelectorAll('.stat-card').forEach(el => {
            observer.observe(el);
        });
    }

    animateCounter(element) {
        const target = parseInt(element.dataset.count || element.textContent);
        const duration = parseInt(element.dataset.duration || 2000);
        const start = performance.now();

        const updateCounter = (currentTime) => {
            const elapsed = currentTime - start;
            const progress = Math.min(elapsed / duration, 1);
            
            // Easing function for smooth animation
            const easeOutQuart = 1 - Math.pow(1 - progress, 4);
            const current = Math.floor(easeOutQuart * target);
            
            element.textContent = current.toLocaleString();
            
            if (progress < 1) {
                requestAnimationFrame(updateCounter);
            } else {
                element.textContent = target.toLocaleString();
            }
        };

        requestAnimationFrame(updateCounter);
    }

    animateCounters() {
        document.querySelectorAll('.stat-number').forEach((counter, index) => {
            counter.style.opacity = '0';
            counter.dataset.animation = 'animate-fade-in';
            counter.style.animationDelay = `${index * 0.1}s`;
        });
    }

    setupLoadingAnimations() {
        // Create loading overlay
        this.createLoadingOverlay();
        
        // Setup skeleton loaders
        this.setupSkeletonLoaders();
    }

    createLoadingOverlay() {
        const overlay = document.createElement('div');
        overlay.id = 'loading-overlay';
        overlay.innerHTML = `
            <div class="loading-content">
                <div class="loading-spinner"></div>
                <div class="loading-text">Loading...</div>
            </div>
        `;
        overlay.style.cssText = `
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(26, 26, 46, 0.9);
            backdrop-filter: blur(10px);
            display: none;
            justify-content: center;
            align-items: center;
            z-index: 9999;
            flex-direction: column;
        `;
        document.body.appendChild(overlay);
    }

    showLoading(text = 'Loading...') {
        const overlay = document.getElementById('loading-overlay');
        const loadingText = overlay.querySelector('.loading-text');
        loadingText.textContent = text;
        overlay.style.display = 'flex';
        overlay.style.opacity = '0';
        
        requestAnimationFrame(() => {
            overlay.style.transition = 'opacity 0.3s ease';
            overlay.style.opacity = '1';
        });
    }

    hideLoading() {
        const overlay = document.getElementById('loading-overlay');
        overlay.style.opacity = '0';
        setTimeout(() => {
            overlay.style.display = 'none';
        }, 300);
    }

    /* ===== NOTIFICATION SYSTEM ===== */
    setupNotificationSystem() {
        this.notifications = [];
        this.maxNotifications = 5;
    }

    showNotification(message, type = 'info', duration = 5000) {
        const notification = this.createNotification(message, type);
        this.notifications.push(notification);
        
        // Position notifications
        this.positionNotifications();
        
        // Auto remove
        setTimeout(() => {
            this.removeNotification(notification);
        }, duration);
        
        return notification;
    }

    createNotification(message, type) {
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        
        const iconMap = {
            success: '✅',
            error: '❌',
            warning: '⚠️',
            info: 'ℹ️'
        };
        
        notification.innerHTML = `
            <div class="notification-content">
                <div class="notification-icon">${iconMap[type] || 'ℹ️'}</div>
                <div class="notification-message">${message}</div>
                <button class="notification-close">&times;</button>
            </div>
        `;
        
        // Add close functionality
        notification.querySelector('.notification-close').addEventListener('click', () => {
            this.removeNotification(notification);
        });
        
        document.body.appendChild(notification);
        
        // Trigger show animation
        requestAnimationFrame(() => {
            notification.classList.add('show');
        });
        
        return notification;
    }

    removeNotification(notification) {
        const index = this.notifications.indexOf(notification);
        if (index > -1) {
            this.notifications.splice(index, 1);
            notification.style.transform = 'translateX(100%)';
            setTimeout(() => {
                if (notification.parentNode) {
                    notification.parentNode.removeChild(notification);
                }
                this.positionNotifications();
            }, 300);
        }
    }

    positionNotifications() {
        this.notifications.forEach((notification, index) => {
            notification.style.top = `${20 + (index * 80)}px`;
        });
    }

    /* ===== MODAL SYSTEM ===== */
    setupModalSystem() {
        this.activeModal = null;
        this.modalStack = [];
        
        // Setup modal close on escape
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape' && this.activeModal) {
                this.closeModal(this.activeModal);
            }
        });
        
        // Setup modal close on backdrop click
        document.addEventListener('click', (e) => {
            if (e.target.classList.contains('modal') && this.activeModal) {
                this.closeModal(this.activeModal);
            }
        });
    }

    openModal(modalId, data = null) {
        const modal = document.getElementById(modalId);
        if (!modal) return;
        
        this.modalStack.push(this.activeModal);
        this.activeModal = modal;
        
        // Populate modal with data if provided
        if (data) {
            this.populateModal(modal, data);
        }
        
        modal.classList.add('show');
        document.body.style.overflow = 'hidden';
        
        // Focus management
        const firstFocusable = modal.querySelector('input, button, select, textarea');
        if (firstFocusable) {
            firstFocusable.focus();
        }
    }

    closeModal(modal) {
        if (typeof modal === 'string') {
            modal = document.getElementById(modal);
        }
        
        if (!modal) return;
        
        modal.classList.remove('show');
        this.activeModal = this.modalStack.pop();
        
        if (!this.activeModal) {
            document.body.style.overflow = '';
        }
    }

    populateModal(modal, data) {
        // Auto-populate form fields based on data keys
        Object.keys(data).forEach(key => {
            const field = modal.querySelector(`[name="${key}"], #${key}`);
            if (field) {
                field.value = data[key];
            }
        });
    }

    /* ===== FORM ENHANCEMENTS ===== */
    setupFormEnhancements() {
        this.setupFormValidation();
        this.setupFormAutoSave();
        this.setupFormSubmission();
    }

    setupFormValidation() {
        document.addEventListener('input', (e) => {
            if (e.target.classList.contains('form-input')) {
                this.validateField(e.target);
            }
        });
        
        document.addEventListener('submit', (e) => {
            if (e.target.tagName === 'FORM') {
                if (!this.validateForm(e.target)) {
                    e.preventDefault();
                }
            }
        });
    }

    validateField(field) {
        const value = field.value.trim();
        const rules = field.dataset.validation ? JSON.parse(field.dataset.validation) : {};
        let isValid = true;
        let message = '';
        
        // Required validation
        if (rules.required && !value) {
            isValid = false;
            message = `${field.dataset.label || 'This field'} is required`;
        }
        
        // Email validation
        if (rules.email && value && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value)) {
            isValid = false;
            message = 'Please enter a valid email address';
        }
        
        // Min length validation
        if (rules.minLength && value.length < rules.minLength) {
            isValid = false;
            message = `Minimum ${rules.minLength} characters required`;
        }
        
        this.showFieldValidation(field, isValid, message);
        return isValid;
    }

    showFieldValidation(field, isValid, message) {
        // Remove existing validation
        const existingError = field.parentNode.querySelector('.field-error');
        if (existingError) {
            existingError.remove();
        }
        
        // Update field styling
        field.classList.toggle('field-valid', isValid);
        field.classList.toggle('field-invalid', !isValid);
        
        // Show error message
        if (!isValid && message) {
            const errorDiv = document.createElement('div');
            errorDiv.className = 'field-error';
            errorDiv.textContent = message;
            errorDiv.style.cssText = `
                color: var(--error-color);
                font-size: 0.8rem;
                margin-top: 4px;
                animation: fadeInUp 0.3s ease;
            `;
            field.parentNode.appendChild(errorDiv);
        }
    }

    validateForm(form) {
        const fields = form.querySelectorAll('.form-input[data-validation]');
        let allValid = true;
        
        fields.forEach(field => {
            if (!this.validateField(field)) {
                allValid = false;
            }
        });
        
        return allValid;
    }

    setupFormAutoSave() {
        let autoSaveTimeout;
        
        document.addEventListener('input', (e) => {
            if (e.target.closest('[data-autosave]')) {
                clearTimeout(autoSaveTimeout);
                autoSaveTimeout = setTimeout(() => {
                    this.autoSaveForm(e.target.closest('form'));
                }, 2000);
            }
        });
    }

    autoSaveForm(form) {
        const formData = new FormData(form);
        const data = Object.fromEntries(formData);
        
        localStorage.setItem(`form_${form.id}_autosave`, JSON.stringify(data));
        this.showNotification('Form auto-saved', 'info', 2000);
    }

    /* ===== PROGRESS BARS ===== */
    setupProgressBars() {
        document.querySelectorAll('.progress-bar').forEach(bar => {
            this.animateProgressBar(bar);
        });
    }

    animateProgressBar(progressBar) {
        const fill = progressBar.querySelector('.progress-fill');
        const targetWidth = fill.dataset.progress || '0';
        
        fill.style.width = '0%';
        
        requestAnimationFrame(() => {
            fill.style.width = `${targetWidth}%`;
        });
    }

    /* ===== TABLE ENHANCEMENTS ===== */
    setupTableEnhancements() {
        this.setupTableSorting();
        this.setupTableFiltering();
        this.setupTablePagination();
    }

    setupTableSorting() {
        document.querySelectorAll('table[data-sortable] th').forEach(header => {
            header.style.cursor = 'pointer';
            header.addEventListener('click', () => {
                this.sortTable(header);
            });
        });
    }

    sortTable(header) {
        const table = header.closest('table');
        const tbody = table.querySelector('tbody');
        const rows = Array.from(tbody.querySelectorAll('tr'));
        const columnIndex = Array.from(header.parentNode.children).indexOf(header);
        const isNumeric = header.dataset.type === 'number';
        const currentSort = header.dataset.sort || 'none';
        
        // Determine sort direction
        let ascending = true;
        if (currentSort === 'asc') {
            ascending = false;
        }
        
        // Clear other headers
        header.parentNode.querySelectorAll('th').forEach(h => {
            h.dataset.sort = 'none';
            h.classList.remove('sort-asc', 'sort-desc');
        });
        
        // Sort rows
        rows.sort((a, b) => {
            const aValue = a.children[columnIndex].textContent.trim();
            const bValue = b.children[columnIndex].textContent.trim();
            
            let comparison = 0;
            if (isNumeric) {
                comparison = parseFloat(aValue) - parseFloat(bValue);
            } else {
                comparison = aValue.localeCompare(bValue);
            }
            
            return ascending ? comparison : -comparison;
        });
        
        // Update header state
        header.dataset.sort = ascending ? 'asc' : 'desc';
        header.classList.add(ascending ? 'sort-asc' : 'sort-desc');
        
        // Re-append sorted rows
        rows.forEach(row => tbody.appendChild(row));
    }

    /* ===== KEYBOARD SHORTCUTS ===== */
    setupKeyboardShortcuts() {
        const shortcuts = {
            'ctrl+s': (e) => { e.preventDefault(); this.saveCurrentForm(); },
            'ctrl+n': (e) => { e.preventDefault(); this.openNewItemModal(); },
            'escape': () => { this.closeActiveModal(); },
            'ctrl+f': (e) => { e.preventDefault(); this.focusSearch(); }
        };
        
        document.addEventListener('keydown', (e) => {
            const key = this.getKeyString(e);
            if (shortcuts[key]) {
                shortcuts[key](e);
            }
        });
    }

    getKeyString(e) {
        let keys = [];
        if (e.ctrlKey) keys.push('ctrl');
        if (e.shiftKey) keys.push('shift');
        if (e.altKey) keys.push('alt');
        keys.push(e.key.toLowerCase());
        return keys.join('+');
    }

    /* ===== THEME SYSTEM ===== */
    setupThemeSystem() {
        this.currentTheme = localStorage.getItem('waldorf_theme') || 'dark';
        this.applyTheme(this.currentTheme);
    }

    toggleTheme() {
        this.currentTheme = this.currentTheme === 'dark' ? 'light' : 'dark';
        this.applyTheme(this.currentTheme);
        localStorage.setItem('waldorf_theme', this.currentTheme);
    }

    applyTheme(theme) {
        document.documentElement.setAttribute('data-theme', theme);
    }

    /* ===== SCROLL EFFECTS ===== */
    setupScrollEffects() {
        let lastScrollY = window.scrollY;
        
        window.addEventListener('scroll', () => {
            const currentScrollY = window.scrollY;
            const navbar = document.querySelector('.navbar');
            
            if (navbar) {
                if (currentScrollY > lastScrollY && currentScrollY > 100) {
                    navbar.style.transform = 'translateY(-100%)';
                } else {
                    navbar.style.transform = 'translateY(0)';
                }
            }
            
            lastScrollY = currentScrollY;
        }, { passive: true });
    }

    handleScroll() {
        // Parallax effects
        const parallaxElements = document.querySelectorAll('[data-parallax]');
        parallaxElements.forEach(element => {
            const speed = element.dataset.parallax || 0.5;
            const yPos = -(window.scrollY * speed);
            element.style.transform = `translateY(${yPos}px)`;
        });
    }

    /* ===== HOVER EFFECTS ===== */
    setupHoverEffects() {
        // Card hover effects
        document.querySelectorAll('.glass-card').forEach(card => {
            card.addEventListener('mouseenter', (e) => {
                this.addGlowEffect(e.target);
            });
            
            card.addEventListener('mouseleave', (e) => {
                this.removeGlowEffect(e.target);
            });
        });
    }

    addGlowEffect(element) {
        element.style.setProperty('--glow-opacity', '1');
    }

    removeGlowEffect(element) {
        element.style.setProperty('--glow-opacity', '0');
    }

    /* ===== CLICK EFFECTS ===== */
    setupClickEffects() {
        document.addEventListener('click', (e) => {
            if (e.target.classList.contains('btn')) {
                this.createRippleEffect(e);
            }
        });
    }

    createRippleEffect(e) {
        const button = e.target;
        const rect = button.getBoundingClientRect();
        const ripple = document.createElement('span');
        
        const size = Math.max(rect.width, rect.height);
        const x = e.clientX - rect.left - size / 2;
        const y = e.clientY - rect.top - size / 2;
        
        ripple.style.cssText = `
            position: absolute;
            width: ${size}px;
            height: ${size}px;
            left: ${x}px;
            top: ${y}px;
            background: rgba(255, 255, 255, 0.3);
            border-radius: 50%;
            transform: scale(0);
            animation: ripple 0.6s linear;
            pointer-events: none;
        `;
        
        button.style.position = 'relative';
        button.style.overflow = 'hidden';
        button.appendChild(ripple);
        
        setTimeout(() => {
            ripple.remove();
        }, 600);
    }

    /* ===== PERFORMANCE MONITORING ===== */
    startPerformanceMonitoring() {
        // Monitor page load time
        window.addEventListener('load', () => {
            const loadTime = performance.now();
            console.log(`🎓 Waldorf UI loaded in ${loadTime.toFixed(2)}ms`);
        });
        
        // Monitor frame rate
        let frameCount = 0;
        let lastTime = performance.now();
        
        const checkFrameRate = () => {
            frameCount++;
            const currentTime = performance.now();
            
            if (currentTime - lastTime >= 1000) {
                const fps = Math.round((frameCount * 1000) / (currentTime - lastTime));
                if (fps < 30) {
                    console.warn('⚠️ Low frame rate detected:', fps + 'fps');
                }
                frameCount = 0;
                lastTime = currentTime;
            }
            
            requestAnimationFrame(checkFrameRate);
        };
        
        requestAnimationFrame(checkFrameRate);
    }

    /* ===== UTILITY METHODS ===== */
    handleResize() {
        // Update modal positioning
        if (this.activeModal) {
            this.centerModal(this.activeModal);
        }
        
        // Update notification positioning
        this.positionNotifications();
    }

    centerModal(modal) {
        const content = modal.querySelector('.modal-content');
        if (content) {
            content.style.marginTop = 'auto';
            content.style.marginBottom = 'auto';
        }
    }

    saveCurrentForm() {
        const activeForm = document.querySelector('form:focus-within');
        if (activeForm) {
            activeForm.requestSubmit();
        }
    }

    openNewItemModal() {
        const newBtn = document.querySelector('[data-action="new"]');
        if (newBtn) {
            newBtn.click();
        }
    }

    closeActiveModal() {
        if (this.activeModal) {
            this.closeModal(this.activeModal);
        }
    }

    focusSearch() {
        const searchInput = document.querySelector('.search-input, [data-search]');
        if (searchInput) {
            searchInput.focus();
        }
    }

    initializeComponents() {
        // Initialize all components that need setup
        this.setupProgressBars();
        this.animateCounters();
        
        // Add animation classes to cards
        document.querySelectorAll('.glass-card').forEach((card, index) => {
            card.style.opacity = '0';
            card.dataset.animation = 'animate-fade-in';
            card.style.animationDelay = `${index * 0.1}s`;
        });
    }
}

// Global utility functions
window.WaldorfUI = WaldorfUI;

// Auto-initialize when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    window.waldorfUI = new WaldorfUI();
    
    // Add CSS animations
    const style = document.createElement('style');
    style.textContent = `
        @keyframes ripple {
            to {
                transform: scale(4);
                opacity: 0;
            }
        }
        
        .field-valid {
            border-color: var(--success-color) !important;
            box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.1) !important;
        }
        
        .field-invalid {
            border-color: var(--error-color) !important;
            box-shadow: 0 0 0 3px rgba(239, 68, 68, 0.1) !important;
        }
        
        .notification-content {
            display: flex;
            align-items: center;
            gap: 12px;
        }
        
        .notification-close {
            background: none;
            border: none;
            color: var(--text-secondary);
            cursor: pointer;
            font-size: 1.2rem;
            margin-left: auto;
            padding: 4px;
            border-radius: 4px;
            transition: var(--transition-fast);
        }
        
        .notification-close:hover {
            background: var(--bg-secondary);
            color: var(--text-primary);
        }
        
        .sort-asc::after {
            content: " ↑";
            color: var(--primary-color);
        }
        
        .sort-desc::after {
            content: " ↓";
            color: var(--primary-color);
        }
        
        .loading-content {
            text-align: center;
            color: var(--text-primary);
        }
        
        .loading-text {
            margin-top: 20px;
            font-size: 1.1rem;
            font-weight: 500;
        }
    `;
    document.head.appendChild(style);
});

// Export for module systems
if (typeof module !== 'undefined' && module.exports) {
    module.exports = WaldorfUI;
} 