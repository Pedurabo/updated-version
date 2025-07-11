// Modern JavaScript with ES6+ features
class DarkDashboard {
    constructor() {
        this.init();
    }

    init() {
        this.loadFontAwesome();
        this.animateStats();
        this.initScrollAnimations();
        this.initCardInteractions();
        this.initLoadingAnimations();
        this.initThemeToggle();
        this.initNavigation();
    }

    loadFontAwesome() {
        if (typeof FontAwesome === 'undefined') {
            const link = document.createElement('link');
            link.rel = 'stylesheet';
            link.href = 'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css';
            document.head.appendChild(link);
        }
    }

    animateStats() {
        const stats = document.querySelectorAll('.stat-number');
        
        const animateValue = (element, start, end, duration) => {
            const startTime = performance.now();
            
            const updateValue = (currentTime) => {
                const elapsed = currentTime - startTime;
                const progress = Math.min(elapsed / duration, 1);
                
                const current = Math.floor(start + (end - start) * this.easeOutQuart(progress));
                element.textContent = current.toLocaleString();
                
                if (progress < 1) {
                    requestAnimationFrame(updateValue);
                }
            };
            
            requestAnimationFrame(updateValue);
        };

        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const target = entry.target;
                    const finalValue = parseInt(target.dataset.target);
                    animateValue(target, 0, finalValue, 2000);
                    observer.unobserve(target);
                }
            });
        }, { threshold: 0.5 });

        stats.forEach(stat => observer.observe(stat));
    }

    easeOutQuart(t) {
        return 1 - Math.pow(1 - t, 4);
    }

    initScrollAnimations() {
        const elements = document.querySelectorAll('.department-card, .quick-card, .section-header');
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('fade-in', 'visible');
                }
            });
        }, {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        });

        elements.forEach(el => {
            el.classList.add('fade-in');
            observer.observe(el);
        });
    }

    initCardInteractions() {
        const cards = document.querySelectorAll('.department-card, .quick-card');
        
        cards.forEach(card => {
            card.addEventListener('mouseenter', this.handleCardHover.bind(this));
            card.addEventListener('mouseleave', this.handleCardLeave.bind(this));
        });
    }

    handleCardHover(e) {
        const card = e.currentTarget;
        card.style.transform = 'translateY(-8px) scale(1.02)';
        
        // Add ripple effect
        this.createRippleEffect(card, e);
    }

    handleCardLeave(e) {
        const card = e.currentTarget;
        card.style.transform = 'translateY(0) scale(1)';
    }

    createRippleEffect(card, event) {
        const ripple = document.createElement('div');
        const rect = card.getBoundingClientRect();
        const size = Math.max(rect.width, rect.height);
        const x = event.clientX - rect.left - size / 2;
        const y = event.clientY - rect.top - size / 2;
        
        ripple.style.cssText = `
            position: absolute;
            width: ${size}px;
            height: ${size}px;
            left: ${x}px;
            top: ${y}px;
            background: radial-gradient(circle, rgba(102, 126, 234, 0.3) 0%, transparent 70%);
            border-radius: 50%;
            transform: scale(0);
            animation: ripple 0.6s ease-out;
            pointer-events: none;
            z-index: 1;
        `;
        
        card.appendChild(ripple);
        
        setTimeout(() => {
            ripple.remove();
        }, 600);
    }

    initLoadingAnimations() {
        const elements = document.querySelectorAll('.department-card, .quick-card');
        
        elements.forEach((el, index) => {
            el.style.opacity = '0';
            el.style.transform = 'translateY(20px)';
            
            setTimeout(() => {
                el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
                el.style.opacity = '1';
                el.style.transform = 'translateY(0)';
            }, index * 100);
        });
    }

    initThemeToggle() {
        const themeBtn = document.getElementById('themeToggle');
        if (themeBtn) {
            themeBtn.addEventListener('click', () => {
                document.body.classList.toggle('light-theme');
                const icon = themeBtn.querySelector('i');
                if (document.body.classList.contains('light-theme')) {
                    icon.className = 'fas fa-sun';
                } else {
                    icon.className = 'fas fa-moon';
                }
            });
        }
    }

    initNavigation() {
        // Add navigation event listeners
        document.addEventListener('click', (e) => {
            if (e.target.closest('.department-card')) {
                const card = e.target.closest('.department-card');
                const department = card.dataset.department;
                this.navigateToDepartment(department);
            }
            
            if (e.target.closest('.quick-card')) {
                const card = e.target.closest('.quick-card');
                const tool = card.dataset.tool;
                this.navigateToTool(tool);
            }
        });
    }

    navigateToDepartment(department) {
        const routes = {
            'academic': '/academic/dashboard',
            'student': '/student-affairs/dashboard',
            'finance': '/finance/dashboard',
            'hr': '/hr/dashboard',
            'library': '/library/dashboard',
            'it': '/it/dashboard'
        };
        
        if (routes[department]) {
            // Add loading animation
            this.showLoadingAnimation();
            setTimeout(() => {
                window.location.href = routes[department];
            }, 500);
        }
    }

    navigateToTool(tool) {
        const routes = {
            'analytics': '/analytics',
            'settings': '/settings',
            'help': '/help',
            'notifications': '/notifications'
        };
        
        if (routes[tool]) {
            this.showLoadingAnimation();
            setTimeout(() => {
                window.location.href = routes[tool];
            }, 500);
        }
    }

    showLoadingAnimation() {
        const loader = document.createElement('div');
        loader.className = 'page-loader';
        loader.innerHTML = `
            <div class="loader-content">
                <div class="spinner"></div>
                <p>Loading...</p>
            </div>
        `;
        document.body.appendChild(loader);
        
        // Add loader styles
        const style = document.createElement('style');
        style.textContent = `
            .page-loader {
                position: fixed;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                background: rgba(0, 0, 0, 0.8);
                display: flex;
                align-items: center;
                justify-content: center;
                z-index: 9999;
            }
            .loader-content {
                text-align: center;
                color: white;
            }
            .spinner {
                width: 50px;
                height: 50px;
                border: 3px solid rgba(255, 255, 255, 0.3);
                border-top: 3px solid #667eea;
                border-radius: 50%;
                animation: spin 1s linear infinite;
                margin: 0 auto 1rem;
            }
            @keyframes spin {
                0% { transform: rotate(0deg); }
                100% { transform: rotate(360deg); }
            }
        `;
        document.head.appendChild(style);
    }
}

// Global navigation functions
function navigateToDepartment(department) {
    const dashboard = new DarkDashboard();
    dashboard.navigateToDepartment(department);
}

function navigateToTool(tool) {
    const dashboard = new DarkDashboard();
    dashboard.navigateToTool(tool);
}

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new DarkDashboard();
    
    // Add CSS animation for ripple effect
    const style = document.createElement('style');
    style.textContent = `
        @keyframes ripple {
            to {
                transform: scale(2);
                opacity: 0;
            }
        }
    `;
    document.head.appendChild(style);
});

// Smooth scrolling for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Add parallax effect to background shapes
window.addEventListener('scroll', () => {
    const scrolled = window.pageYOffset;
    const shapes = document.querySelectorAll('.shape');
    
    shapes.forEach((shape, index) => {
        const speed = 0.5 + (index * 0.1);
        shape.style.transform = `translateY(${scrolled * speed}px) rotate(${scrolled * 0.1}deg)`;
    });
});

// Add keyboard navigation
document.addEventListener('keydown', (e) => {
    if (e.key === 'Tab') {
        document.body.classList.add('keyboard-navigation');
    }
});

document.addEventListener('mousedown', () => {
    document.body.classList.remove('keyboard-navigation');
});

// Add focus styles for accessibility
document.querySelectorAll('button, a, input').forEach(element => {
    element.addEventListener('focus', () => {
        element.style.outline = '2px solid var(--primary-color)';
        element.style.outlineOffset = '2px';
    });
    
    element.addEventListener('blur', () => {
        element.style.outline = 'none';
    });
});

// Add window resize handler
window.addEventListener('resize', () => {
    // Recalculate any responsive elements
    const cards = document.querySelectorAll('.department-card, .quick-card');
    cards.forEach(card => {
        card.style.transform = '';
    });
});

// Add error handling
window.addEventListener('error', (e) => {
    console.error('Dashboard error:', e.error);
});

// Add performance monitoring
window.addEventListener('load', () => {
    const loadTime = performance.now();
    console.log(`Dashboard loaded in ${loadTime.toFixed(2)}ms`);
}); 