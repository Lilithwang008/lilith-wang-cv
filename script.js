/* =======================================
   JS - Lilith Wang 个人介绍页面
   ======================================= */

document.addEventListener('DOMContentLoaded', () => {

    /* ===================================
       1. SCROLL REVEAL ANIMATION
       =================================== */
    const revealElements = document.querySelectorAll('.reveal');

    const revealObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                // Optionally keep observing for re-trigger on scroll up
                // Since we want it once, we can unobserve after reveal
                // But keeping it allows re-trigger if the user scrolls back
            }
        });
    }, {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    });

    revealElements.forEach(el => revealObserver.observe(el));

    // Also trigger visible check for elements already in view
    setTimeout(() => {
        revealElements.forEach(el => {
            const rect = el.getBoundingClientRect();
            if (rect.top < window.innerHeight - 100) {
                el.classList.add('visible');
            }
        });
    }, 100);

    /* ===================================
       2. TIMELINE ITEMS - STAGGERED REVEAL
       =================================== */
    const timelineItems = document.querySelectorAll('.timeline-item');

    const timelineObserver = new IntersectionObserver((entries) => {
        entries.forEach((entry, index) => {
            if (entry.isIntersecting) {
                // Add a small delay for each item
                const delay = Array.from(timelineItems).indexOf(entry.target) * 150;
                setTimeout(() => {
                    entry.target.classList.add('visible');
                }, delay);
                timelineObserver.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.15,
        rootMargin: '0px 0px -50px 0px'
    });

    timelineItems.forEach(item => timelineObserver.observe(item));

    /* ===================================
       3. SKILL CATEGORY - STAGGERED REVEAL
       =================================== */
    const skillCategories = document.querySelectorAll('.skill-category');

    const skillObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const index = Array.from(skillCategories).indexOf(entry.target);
                setTimeout(() => {
                    entry.target.classList.add('visible');
                }, index * 200);
                skillObserver.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.15
    });

    skillCategories.forEach(cat => skillObserver.observe(cat));

    /* ===================================
       3.5. STRENGTH CARDS - STAGGERED REVEAL
       =================================== */
    const strengthCards = document.querySelectorAll('.strength-card');

    const strengthObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const index = Array.from(strengthCards).indexOf(entry.target);
                setTimeout(() => {
                    entry.target.classList.add('visible');
                }, index * 120);
                strengthObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.15 });

    strengthCards.forEach(card => strengthObserver.observe(card));

    /* ===================================
       3.6. PROJECT CARDS - STAGGERED REVEAL
       =================================== */
    const projectCards = document.querySelectorAll('.project-card');

    const projectObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const index = Array.from(projectCards).indexOf(entry.target);
                setTimeout(() => {
                    entry.target.classList.add('visible');
                }, index * 200);
                projectObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.15 });

    projectCards.forEach(card => projectObserver.observe(card));

    /* ===================================
       4. SMOOTH SCROLL FOR NAVIGATION
       =================================== */
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', (e) => {
            e.preventDefault();
            const targetId = anchor.getAttribute('href');
            const target = document.querySelector(targetId);
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    /* ===================================
       5. PARALLAX EFFECT ON HERO BACKGROUND
       =================================== */
    const hero = document.querySelector('.hero');
    const heroBg = document.querySelector('.hero-bg');

    if (hero && heroBg) {
        window.addEventListener('scroll', () => {
            const scrollY = window.scrollY;
            if (scrollY < window.innerHeight) {
                heroBg.style.transform = `translateY(${scrollY * 0.3}px)`;
                heroBg.style.opacity = 1 - (scrollY / (window.innerHeight * 0.6));
            }
        });
    }

    /* ===================================
       6. MOUSE TRACKING EFFECT (Desktop only)
       =================================== */
    const isTouchDevice = 'ontouchstart' in window || navigator.maxTouchPoints > 0;

    if (!isTouchDevice && hero) {
        hero.addEventListener('mousemove', (e) => {
            const { clientX, clientY } = e;
            const xPos = (clientX / window.innerWidth - 0.5) * 20;
            const yPos = (clientY / window.innerHeight - 0.5) * 20;

            const photoFrame = hero.querySelector('.photo-frame');
            if (photoFrame) {
                photoFrame.style.transform =
                    `translate(${xPos * 0.3}px, ${yPos * 0.3}px)`;
            }
        });

        hero.addEventListener('mouseleave', () => {
            const photoFrame = hero.querySelector('.photo-frame');
            if (photoFrame) {
                photoFrame.style.transform = '';
            }
        });
    }

    /* ===================================
       7. STAT COUNTER ANIMATION
       =================================== */
    const statNumbers = document.querySelectorAll('.stat-number');

    const counterObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const el = entry.target;
                const text = el.textContent;
                // Only animate numeric values
                const numMatch = text.match(/(\d+)(\+?)/);
                if (numMatch) {
                    const targetNum = parseInt(numMatch[1]);
                    const suffix = numMatch[2] || '';
                    const duration = 1500;
                    const startTime = performance.now();

                    function updateCounter(currentTime) {
                        const elapsed = currentTime - startTime;
                        const progress = Math.min(elapsed / duration, 1);
                        // Ease out cubic
                        const eased = 1 - Math.pow(1 - progress, 3);
                        const current = Math.floor(eased * targetNum);
                        el.textContent = current + suffix;

                        if (progress < 1) {
                            requestAnimationFrame(updateCounter);
                        } else {
                            el.textContent = targetNum + suffix;
                        }
                    }

                    requestAnimationFrame(updateCounter);
                }
                counterObserver.unobserve(el);
            }
        });
    }, { threshold: 0.5 });

    statNumbers.forEach(num => counterObserver.observe(num));

    /* ===================================
       8. CERTIFICATE CARDS - STAGGERED REVEAL
       =================================== */
    const certCards = document.querySelectorAll('.cert-card');

    const certObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const index = Array.from(certCards).indexOf(entry.target);
                setTimeout(() => {
                    entry.target.classList.add('visible');
                }, index * 150);
                certObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.15 });

    certCards.forEach(card => certObserver.observe(card));

    /* ===================================
       9. DYNAMIC YEAR IN FOOTER
       =================================== */
    const footerCopy = document.querySelector('.footer-copy');
    if (footerCopy) {
        const currentYear = new Date().getFullYear();
        footerCopy.textContent = `© ${currentYear} Lilith Wang. All Rights Reserved.`;
    }

    console.log('%c Lilith Wang - 个人介绍页 ',
        'background: #c9a84c; color: #0a1628; padding: 8px 16px; font-size: 14px; font-weight: bold;');
    console.log('%c 20+ 年外资企业经验 · 供应链管理 · AI 自动化 ',
        'background: #0f1f3a; color: #e8cf7a; padding: 6px 16px; font-size: 12px;');

});