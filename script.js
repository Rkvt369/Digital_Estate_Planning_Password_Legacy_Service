document.addEventListener('DOMContentLoaded', () => {
  // Theme Toggle
  const themeToggles = [
    document.getElementById('theme-toggle'), 
    document.getElementById('mobile-theme-toggle'),
    document.getElementById('mobile-theme-toggle-quick')
  ];
  
  const applyTheme = (theme) => {
    if (theme === 'dark') {
      document.documentElement.classList.add('dark');
      localStorage.setItem('theme', 'dark');
    } else {
      document.documentElement.classList.remove('dark');
      localStorage.setItem('theme', 'light');
    }
  };

  // Check saved theme or system preference
  if (localStorage.getItem('theme') === 'dark' || (!('theme' in localStorage) && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
    applyTheme('dark');
  } else {
    applyTheme('light');
  }

  themeToggles.forEach(toggle => {
    if(toggle) {
      toggle.addEventListener('click', () => {
        const isDark = document.documentElement.classList.contains('dark');
        applyTheme(isDark ? 'light' : 'dark');
      });
    }
  });

  // RTL Toggle
  const rtlToggles = [document.getElementById('rtl-toggle'), document.getElementById('mobile-rtl-toggle')];
  
  const applyRTL = (isRTL) => {
    if (isRTL) {
      document.documentElement.setAttribute('dir', 'rtl');
      localStorage.setItem('dir', 'rtl');
    } else {
      document.documentElement.setAttribute('dir', 'ltr');
      localStorage.setItem('dir', 'ltr');
    }
  };

  if (localStorage.getItem('dir') === 'rtl') {
    applyRTL(true);
  }

  rtlToggles.forEach(toggle => {
    if(toggle) {
      toggle.addEventListener('click', () => {
        const currentDir = document.documentElement.getAttribute('dir');
        applyRTL(currentDir === 'ltr');
      });
    }
  });

  // Mobile & Tablet Menu
  const mobileMenuBtn = document.getElementById('mobile-menu-btn');
  const mobileMenu = document.getElementById('mobile-menu');
  
  const setMobileMenuState = (isOpen) => {
    if (!mobileMenu || !mobileMenuBtn) return;
    const icon = mobileMenuBtn.querySelector('i');
    if (isOpen) {
      mobileMenu.classList.remove('hidden');
      mobileMenuBtn.setAttribute('aria-expanded', 'true');
      if (icon) {
        icon.classList.remove('fa-bars');
        icon.classList.add('fa-xmark');
      }
    } else {
      mobileMenu.classList.add('hidden');
      mobileMenuBtn.setAttribute('aria-expanded', 'false');
      if (icon) {
        icon.classList.remove('fa-xmark');
        icon.classList.add('fa-bars');
      }
    }
  };

  if (mobileMenuBtn && mobileMenu) {
    mobileMenuBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      const isClosed = mobileMenu.classList.contains('hidden');
      setMobileMenuState(isClosed);
    });

    // Close menu when clicking outside
    document.addEventListener('click', (e) => {
      if (!mobileMenu.contains(e.target) && !mobileMenuBtn.contains(e.target) && !mobileMenu.classList.contains('hidden')) {
        setMobileMenuState(false);
      }
    });

    // Close on Escape key
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && !mobileMenu.classList.contains('hidden')) {
        setMobileMenuState(false);
      }
    });

    // Close when resizing beyond tablet breakpoint (xl: 1280px)
    window.addEventListener('resize', () => {
      if (window.innerWidth >= 1280 && !mobileMenu.classList.contains('hidden')) {
        setMobileMenuState(false);
      }
    });

    // Close menu when clicking any link inside
    const mobileLinks = mobileMenu.querySelectorAll('a');
    const currentPath = window.location.pathname.split('/').pop() || 'index.html';
    
    mobileLinks.forEach(link => {
      // Highlight active link
      const linkPath = link.getAttribute('href');
      if (linkPath === currentPath) {
        link.classList.add('bg-indigo-50', 'dark:bg-indigo-900/50', 'text-indigo-600', 'dark:text-indigo-400', 'font-bold');
        link.classList.remove('text-gray-700', 'dark:text-gray-300');
      }

      link.addEventListener('click', () => {
        setMobileMenuState(false);
      });
    });
  }

  // Dashboard Mobile & Tablet Menu
  const dashMenuBtn = document.getElementById('dashboard-menu-btn');
  const dashMenu = document.getElementById('dashboard-mobile-menu');

  const setDashMenuState = (isOpen) => {
    if (!dashMenu || !dashMenuBtn) return;
    const icon = dashMenuBtn.querySelector('i');
    if (isOpen) {
      dashMenu.classList.remove('hidden');
      dashMenuBtn.setAttribute('aria-expanded', 'true');
      if (icon) {
        icon.classList.remove('fa-bars');
        icon.classList.add('fa-xmark');
      }
    } else {
      dashMenu.classList.add('hidden');
      dashMenuBtn.setAttribute('aria-expanded', 'false');
      if (icon) {
        icon.classList.remove('fa-xmark');
        icon.classList.add('fa-bars');
      }
    }
  };

  if (dashMenuBtn && dashMenu) {
    dashMenuBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      const isClosed = dashMenu.classList.contains('hidden');
      setDashMenuState(isClosed);
    });

    document.addEventListener('click', (e) => {
      if (!dashMenu.contains(e.target) && !dashMenuBtn.contains(e.target) && !dashMenu.classList.contains('hidden')) {
        setDashMenuState(false);
      }
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && !dashMenu.classList.contains('hidden')) {
        setDashMenuState(false);
      }
    });

    window.addEventListener('resize', () => {
      if (window.innerWidth >= 1024 && !dashMenu.classList.contains('hidden')) {
        setDashMenuState(false);
      }
    });

    dashMenu.querySelectorAll('a').forEach(link => {
      link.addEventListener('click', () => {
        setDashMenuState(false);
      });
    });
  }

  // Sticky Header & Scroll to top
  const header = document.getElementById('header');
  const scrollToTopBtn = document.getElementById('scroll-to-top');

  window.addEventListener('scroll', () => {
    if (window.scrollY > 10) {
      if(header) header.classList.add('shadow-md');
    } else {
      if(header) header.classList.remove('shadow-md');
    }

    if (window.scrollY > 300) {
      if(scrollToTopBtn) {
        scrollToTopBtn.classList.remove('opacity-0', 'translate-y-10', 'pointer-events-none');
        scrollToTopBtn.classList.add('opacity-100', 'translate-y-0');
      }
    } else {
      if(scrollToTopBtn) {
        scrollToTopBtn.classList.add('opacity-0', 'translate-y-10', 'pointer-events-none');
        scrollToTopBtn.classList.remove('opacity-100', 'translate-y-0');
      }
    }
  });

  if (scrollToTopBtn) {
    scrollToTopBtn.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  // Active Nav Link highlighting
  const currentPath = window.location.pathname.split('/').pop() || 'index.html';
  const navLinks = document.querySelectorAll('.nav-link');
  navLinks.forEach(link => {
    if (link.getAttribute('href') === currentPath) {
      link.classList.add('active', 'text-indigo-600', 'dark:text-indigo-400');
    }
  });
});

// Password toggle helper for forms
function togglePassword(inputId) {
  const input = document.getElementById(inputId);
  if (input) {
    input.type = input.type === 'password' ? 'text' : 'password';
  }
}
