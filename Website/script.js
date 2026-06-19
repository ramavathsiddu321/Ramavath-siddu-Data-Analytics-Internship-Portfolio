/* ==========================================================================
   PREMIUM ENTERPRISE SAAS DATA ANALYTICS PORTFOLIO JAVASCRIPT
   Author: Ramavath Siddu
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {

    /* ── 1. Custom Cursor Glow Tracking ───────────────────────────────────── */
    const cursorGlow = document.getElementById('jsCursorGlow');
    if (cursorGlow) {
        // Only track mouse on screens with pointer capability to avoid mobile lag
        if (window.matchMedia("(pointer: fine)").matches) {
            window.addEventListener('mousemove', (e) => {
                cursorGlow.style.left = `${e.clientX}px`;
                cursorGlow.style.top = `${e.clientY}px`;
            });
        } else {
            cursorGlow.style.display = 'none';
        }
    }

    /* ── 2. Mobile Menu Toggle Interactivity ─────────────────────────────── */
    const mobileNavToggle = document.getElementById('mobileNavToggle');
    const navLinks = document.getElementById('navLinksList');
    
    if (mobileNavToggle && navLinks) {
        mobileNavToggle.addEventListener('click', () => {
            navLinks.classList.toggle('active');
            
            // Toggle hamburger icon to X close icon
            const icon = mobileNavToggle.querySelector('i');
            if (icon) {
                if (navLinks.classList.contains('active')) {
                    icon.classList.remove('fa-bars');
                    icon.classList.add('fa-xmark');
                } else {
                    icon.classList.remove('fa-xmark');
                    icon.classList.add('fa-bars');
                }
            }
        });
        
        // Close menu when clicking on any nav link
        navLinks.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', () => {
                navLinks.classList.remove('active');
                const icon = mobileNavToggle.querySelector('i');
                if (icon) {
                    icon.classList.remove('fa-xmark');
                    icon.classList.add('fa-bars');
                }
            });
        });
    }

    /* ── 3. Scroll Header Class & Active Section Highlight ────────────────── */
    const nav = document.getElementById('mainNavbar');
    const sections = document.querySelectorAll('section, header');
    const navLinkItems = document.querySelectorAll('.nav-links a');

    if (nav) {
        window.addEventListener('scroll', () => {
            // Toggle Scrolled Class
            if (window.scrollY > 40) {
                nav.classList.add('scrolled');
            } else {
                nav.classList.remove('scrolled');
            }

            // Intersect and Toggle Active Nav Items
            let currentSectionId = '';
            sections.forEach(section => {
                const sectionTop = section.offsetTop - 150;
                const sectionHeight = section.clientHeight;
                if (window.scrollY >= sectionTop && window.scrollY < sectionTop + sectionHeight) {
                    currentSectionId = section.getAttribute('id');
                }
            });

            if (currentSectionId) {
                navLinkItems.forEach(link => {
                    link.classList.remove('active');
                    if (link.getAttribute('href') === `#${currentSectionId}`) {
                        link.classList.add('active');
                    }
                });
            }
        });
    }

    /* ── 4. Projects Showcase Tab Filter ──────────────────────────────────── */
    const filterButtons = document.querySelectorAll('.filter-btn');
    const projectCards = document.querySelectorAll('.project-card-item');

    filterButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            // Remove Active Class from all buttons and add to current
            filterButtons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');

            const filterValue = btn.getAttribute('data-filter');

            projectCards.forEach(card => {
                const cardCategory = card.getAttribute('data-category');
                
                // Reset card transition properties
                card.style.opacity = '0';
                card.style.transform = 'translateY(10px)';
                
                setTimeout(() => {
                    if (filterValue === 'all' || cardCategory === filterValue) {
                        card.style.display = 'flex';
                        // Trigger fade-in
                        setTimeout(() => {
                            card.style.opacity = '1';
                            card.style.transform = 'translateY(0)';
                        }, 50);
                    } else {
                        card.style.display = 'none';
                    }
                }, 200);
            });
        });
    });

    /* ── 5. Certificate & Visual Metric Viewer Modal ──────────────────────── */
    const modal = document.getElementById('certModal');
    const closeBtn = document.getElementById('closeCertModal');
    
    // Modal elements to update
    const modalTitle = document.getElementById('modalTitle');
    const modalSubtitle = document.getElementById('modalSubtitle');
    const modalBody = document.getElementById('modalBodyText');
    const modalFooter = document.getElementById('modalFooterText');
    const modalIcon = document.getElementById('modalIcon');
    const modalGraphic = document.getElementById('modalGraphicBox');

    // Dashboard Gallery Metric Modal View triggers
    const galleryCards = document.querySelectorAll('.gallery-card');
    galleryCards.forEach(card => {
        card.querySelector('.gallery-image-box').addEventListener('click', () => {
            if (modal && modalTitle && modalBody) {
                const title = card.querySelector('h3').innerText;
                const desc = card.querySelector('p').innerText;
                
                // Get KPI values from the card list
                const kpiSpans = card.querySelectorAll('.gallery-kpis span');
                let metricsText = "Key Indicators:\n";
                kpiSpans.forEach(span => {
                    metricsText += `• ${span.innerText}\n`;
                });
                
                // Update Modal Elements
                modalTitle.innerText = title;
                modalSubtitle.innerText = "Analytical Visualization Insight";
                modalBody.innerText = `${desc}\n\n${metricsText}`;
                
                if (modalIcon) {
                    modalIcon.className = 'fa-solid fa-chart-line large-icon';
                    modalIcon.style.color = '#38bdf8';
                }
                if (modalGraphic) {
                    modalGraphic.style.borderColor = 'rgba(56, 189, 248, 0.2)';
                }
                if (modalFooter) {
                    modalFooter.innerHTML = `<span>ApexPlanet Enterprise BI</span><span>Internal Report View</span>`;
                }
                
                modal.style.display = 'flex';
                document.body.style.overflow = 'hidden'; // Stop page scroll
            }
        });
    });

    // Close Modal events
    if (closeBtn && modal) {
        closeBtn.addEventListener('click', () => {
            modal.style.display = 'none';
            document.body.style.overflow = ''; // Resume scroll
        });

        // Close on clicking modal background
        window.addEventListener('click', (e) => {
            if (e.target === modal) {
                modal.style.display = 'none';
                document.body.style.overflow = ''; // Resume scroll
            }
        });
    }

    /* ── 6. Contact Form Mock Handler ──────────────────────────────────────── */
    const contactForm = document.getElementById('contactForm');
    const formStatus = document.getElementById('formStatus');

    if (contactForm && formStatus) {
        contactForm.addEventListener('submit', (e) => {
            e.preventDefault();
            
            // Toggle form status message
            formStatus.className = 'form-status-message';
            formStatus.innerText = 'Sending message...';
            formStatus.style.opacity = '1';
            
            const submitBtn = document.getElementById('btnSubmitForm');
            if (submitBtn) submitBtn.disabled = true;
            
            // Mock API Endpoint Delivery Delay
            setTimeout(() => {
                formStatus.className = 'form-status-message success';
                formStatus.innerText = 'Thank you! Your message has been sent successfully. I will get back to you soon.';
                
                // Clear fields
                contactForm.reset();
                if (submitBtn) submitBtn.disabled = false;
                
                // Fade out message after 4 seconds
                setTimeout(() => {
                    formStatus.style.opacity = '0';
                }, 4000);
                
            }, 1000);
        });
    }
});
