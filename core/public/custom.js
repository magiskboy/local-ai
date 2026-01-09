// Custom JavaScript for Chainlit UI Enhancements

(function() {
    'use strict';

    // Wait for DOM to be ready
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }

    function init() {
        // Add smooth scroll behavior
        addSmoothScroll();
        
        // Enhance message animations
        enhanceMessageAnimations();
        
        // Add typing indicator enhancement
        enhanceTypingIndicator();
        
        // Add keyboard shortcuts
        addKeyboardShortcuts();
    }

    function addSmoothScroll() {
        // Smooth scroll to bottom when new messages arrive
        const observer = new MutationObserver(() => {
            const chatContainer = document.querySelector('.cl-chat-container');
            if (chatContainer) {
                chatContainer.scrollTo({
                    top: chatContainer.scrollHeight,
                    behavior: 'smooth'
                });
            }
        });

        const chatContainer = document.querySelector('.cl-chat-container');
        if (chatContainer) {
            observer.observe(chatContainer, {
                childList: true,
                subtree: true
            });
        }
    }

    function enhanceMessageAnimations() {
        // Add fade-in animation to new messages
        const messageObserver = new MutationObserver((mutations) => {
            mutations.forEach((mutation) => {
                mutation.addedNodes.forEach((node) => {
                    if (node.nodeType === 1 && node.classList.contains('cl-message')) {
                        node.style.opacity = '0';
                        node.style.transform = 'translateY(10px)';
                        requestAnimationFrame(() => {
                            node.style.transition = 'opacity 0.3s ease, transform 0.3s ease';
                            node.style.opacity = '1';
                            node.style.transform = 'translateY(0)';
                        });
                    }
                });
            });
        });

        const chatContainer = document.querySelector('.cl-chat-container');
        if (chatContainer) {
            messageObserver.observe(chatContainer, {
                childList: true,
                subtree: true
            });
        }
    }

    function enhanceTypingIndicator() {
        // Enhanced typing indicator with dots animation
        const style = document.createElement('style');
        style.textContent = `
            @keyframes typing-dots {
                0%, 20% { opacity: 0; }
                50% { opacity: 1; }
                100% { opacity: 0; }
            }
            .typing-dot {
                animation: typing-dots 1.4s infinite;
            }
            .typing-dot:nth-child(2) {
                animation-delay: 0.2s;
            }
            .typing-dot:nth-child(3) {
                animation-delay: 0.4s;
            }
        `;
        document.head.appendChild(style);
    }

    function addKeyboardShortcuts() {
        // Add keyboard shortcuts
        document.addEventListener('keydown', (e) => {
            // Ctrl/Cmd + K to focus input
            if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
                e.preventDefault();
                const input = document.querySelector('textarea[placeholder*="message"], input[type="text"]');
                if (input) {
                    input.focus();
                }
            }

            // Escape to clear input
            if (e.key === 'Escape') {
                const input = document.querySelector('textarea[placeholder*="message"], input[type="text"]');
                if (input && document.activeElement === input) {
                    input.value = '';
                    input.blur();
                }
            }
        });
    }

    // Add custom event listeners for better UX
    window.addEventListener('load', () => {
        // Add loading state management
        const loadingElements = document.querySelectorAll('.cl-loading');
        loadingElements.forEach(el => {
            el.classList.add('animate-pulse');
        });
    });
})();

