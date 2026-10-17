import os
import re

out_dir = os.path.dirname(os.path.abspath(__file__))

def get_header(active_page="index.html"):
    nav_items = [
        ("index.html", "Home"),
        ("home2.html", "Home 2"),
        ("about.html", "About"),
        ("digital-estate-planning.html", "Planning"),
        ("security-privacy.html", "Security"),
        ("resources-guide.html", "Resource"),
        ("dashboard.html", "Dashboard"),
        ("contact.html", "Contact")
    ]
    
    desktop_nav_links = []
    for url, label in nav_items:
        is_active = (url == active_page)
        active_class = "text-indigo-600 dark:text-indigo-400 font-bold active" if is_active else "text-gray-700 dark:text-gray-300 hover:text-indigo-600 dark:hover:text-indigo-400 font-medium"
        desktop_nav_links.append(f'<a href="{url}" class="nav-link {active_class} transition text-sm whitespace-nowrap">{label}</a>')
    
    mobile_nav_links = []
    nav_icons = {
        "index.html": "fa-house",
        "home2.html": "fa-layer-group",
        "about.html": "fa-circle-info",
        "digital-estate-planning.html": "fa-file-signature",
        "security-privacy.html": "fa-shield-halved",
        "resources-guide.html": "fa-book-open",
        "dashboard.html": "fa-gauge-high",
        "contact.html": "fa-envelope"
    }
    for url, label in nav_items:
        is_active = (url == active_page)
        active_class = "bg-indigo-50 dark:bg-indigo-900/50 text-indigo-600 dark:text-indigo-400 font-bold" if is_active else "text-gray-700 dark:text-gray-300 hover:bg-gray-50 dark:hover:bg-gray-800 font-medium"
        icon_name = nav_icons.get(url, "fa-chevron-right")
        mobile_nav_links.append(f'<a href="{url}" class="flex items-center gap-2.5 px-3.5 py-2.5 rounded-xl text-sm transition {active_class}"><i class="fa-solid {icon_name} w-5 text-indigo-500"></i><span>{label}</span></a>')

    return f"""
  <!-- HEADER -->
  <header class="fixed w-full top-0 z-50 transition-all duration-300 bg-white/95 dark:bg-gray-900/95 backdrop-blur-md border-b border-gray-200 dark:border-gray-800 shadow-sm" id="header">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex justify-between items-center h-20">
        
        <!-- Logo -->
        <div class="flex-shrink-0 flex items-center min-w-0">
          <a href="index.html" class="flex items-center gap-2.5 sm:gap-3 group">
            <div class="w-10 h-10 bg-gradient-to-tr from-indigo-600 to-indigo-500 rounded-xl flex items-center justify-center text-white font-bold text-xl group-hover:scale-105 transition-transform shadow-md shadow-indigo-600/30 flex-shrink-0 logo-box">
              <i class="fa-solid fa-shield-halved"></i>
            </div>
            <div class="flex flex-col min-w-0">
              <span class="font-bold text-xl sm:text-2xl text-gray-900 dark:text-white tracking-tight leading-none whitespace-nowrap">Legacy<span class="text-indigo-600 dark:text-indigo-400">Vault</span></span>
              <span class="text-[9px] sm:text-[10px] text-gray-500 dark:text-gray-400 font-medium tracking-wide uppercase mt-0.5 truncate max-w-[170px] sm:max-w-none">Digital Estate &amp; Password Legacy</span>
            </div>
          </a>
        </div>

        <!-- Desktop Nav -->
        <nav class="hidden lg:flex gap-4 xl:gap-5 2xl:gap-6 items-center" id="desktop-nav">
          {''.join(desktop_nav_links)}
        </nav>

        <!-- Desktop Actions & CTAs -->
        <div class="hidden lg:flex items-center gap-3">
          <!-- Toggles -->
          <button id="theme-toggle" class="w-9 h-9 rounded-lg flex items-center justify-center bg-gray-100 dark:bg-gray-800 text-gray-600 dark:text-gray-300 hover:bg-gray-200 dark:hover:bg-gray-700 transition" aria-label="Toggle Theme" title="Toggle Dark/Light Mode">
            <i class="fa-solid fa-moon dark:hidden"></i>
            <i class="fa-solid fa-sun hidden dark:block"></i>
          </button>
          <button id="rtl-toggle" class="w-9 h-9 rounded-lg flex items-center justify-center bg-gray-100 dark:bg-gray-800 text-gray-600 dark:text-gray-300 hover:bg-gray-200 dark:hover:bg-gray-700 transition font-bold text-xs" aria-label="Toggle RTL" title="Toggle RTL/LTR">
            RTL
          </button>

          <!-- Exact Required CTA: Get Started -->
          <a href="signup.html" class="bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-lg text-sm font-semibold transition shadow-md shadow-indigo-600/25 flex items-center gap-1.5 whitespace-nowrap">
            <span>Get Started</span>
            <i class="fa-solid fa-arrow-right text-xs"></i>
          </a>
        </div>

        <!-- Mobile & Tablet Actions & Menu Button -->
        <div class="flex items-center lg:hidden gap-2 sm:gap-3 flex-shrink-0">
          <!-- Tablet Quick CTA -->
          <a href="signup.html" class="hidden sm:inline-flex lg:hidden bg-indigo-600 hover:bg-indigo-700 text-white px-3.5 py-2 rounded-lg text-xs font-bold transition shadow-sm items-center gap-1.5 whitespace-nowrap">
            <span>Get Started</span>
            <i class="fa-solid fa-arrow-right text-[10px]"></i>
          </a>
          <button id="mobile-theme-toggle-quick" class="w-10 h-10 rounded-lg flex items-center justify-center bg-gray-100 dark:bg-gray-800 text-gray-600 dark:text-gray-300 hover:bg-gray-200 dark:hover:bg-gray-700 transition" aria-label="Toggle Theme" title="Toggle Theme">
            <i class="fa-solid fa-moon dark:hidden"></i>
            <i class="fa-solid fa-sun hidden dark:block"></i>
          </button>
          <button id="mobile-menu-btn" class="w-10 h-10 rounded-lg flex items-center justify-center bg-gray-100 dark:bg-gray-800 text-gray-700 dark:text-gray-200 hover:text-indigo-600 dark:hover:text-indigo-400 hover:bg-gray-200 dark:hover:bg-gray-700 transition focus:outline-none" aria-label="Toggle Navigation Menu" aria-expanded="false">
            <i class="fa-solid fa-bars text-xl transition-transform duration-200"></i>
          </button>
        </div>
      </div>
    </div>

    <!-- Mobile & Tablet Menu Panel -->
    <div id="mobile-menu" class="hidden lg:hidden bg-white/95 dark:bg-gray-900/95 backdrop-blur-md border-b border-gray-200 dark:border-gray-800 shadow-2xl max-h-[calc(100vh-5rem)] overflow-y-auto">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-4 pb-6 space-y-4">
        
        <!-- Primary Navigation: 1 col on mobile, 2 cols on tablet -->
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-1.5 sm:gap-2">
          {''.join(mobile_nav_links)}
        </div>
        
        <!-- Secondary Knowledge & Auth Row -->
        <div class="border-t border-gray-200 dark:border-gray-800 pt-3 grid grid-cols-3 gap-2 text-center">
          <a href="blog.html" class="px-2 py-2 rounded-lg bg-gray-50 dark:bg-gray-800/60 text-xs font-semibold text-gray-700 dark:text-gray-300 hover:text-indigo-600 transition flex items-center justify-center gap-1.5">
            <i class="fa-solid fa-newspaper text-indigo-500"></i>
            <span>Blog</span>
          </a>
          <a href="login.html" class="px-2 py-2 rounded-lg bg-gray-50 dark:bg-gray-800/60 text-xs font-semibold text-gray-700 dark:text-gray-300 hover:text-indigo-600 transition flex items-center justify-center gap-1.5">
            <i class="fa-solid fa-arrow-right-to-bracket text-indigo-500"></i>
            <span>Sign In</span>
          </a>
          <a href="signup.html" class="px-2 py-2 rounded-lg bg-gray-50 dark:bg-gray-800/60 text-xs font-semibold text-gray-700 dark:text-gray-300 hover:text-indigo-600 transition flex items-center justify-center gap-1.5">
            <i class="fa-solid fa-user-plus text-indigo-500"></i>
            <span>Register</span>
          </a>
        </div>

        <!-- Preferences: Theme & RTL Toggles -->
        <div class="border-t border-gray-200 dark:border-gray-800 pt-3 flex items-center gap-3">
          <button id="mobile-theme-toggle" class="flex-1 flex items-center justify-center gap-2 px-3 py-2.5 bg-gray-100 dark:bg-gray-800 rounded-xl text-xs font-bold text-gray-700 dark:text-gray-300 hover:bg-gray-200 dark:hover:bg-gray-700 transition">
            <i class="fa-solid fa-moon dark:hidden"></i>
            <i class="fa-solid fa-sun hidden dark:block"></i>
            <span class="dark:hidden">Dark Mode</span>
            <span class="hidden dark:inline">Light Mode</span>
          </button>
          <button id="mobile-rtl-toggle" class="flex-1 px-3 py-2.5 bg-gray-100 dark:bg-gray-800 rounded-xl text-xs font-bold text-gray-700 dark:text-gray-300 hover:bg-gray-200 dark:hover:bg-gray-700 transition">Toggle RTL / LTR</button>
        </div>

        <!-- Action CTAs: 1 col on mobile, 2 cols on tablet -->
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-2.5 pt-1">
          <a href="signup.html" class="w-full flex items-center justify-center gap-2 py-3 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl text-sm font-bold shadow-md shadow-indigo-600/30 transition">
            <span>Get Started</span>
            <i class="fa-solid fa-arrow-right text-xs"></i>
          </a>
          <a href="resources-guide.html" class="w-full flex items-center justify-center gap-2 py-3 bg-gray-100 dark:bg-gray-800 hover:bg-gray-200 dark:hover:bg-gray-700 text-gray-700 dark:text-gray-300 rounded-xl text-xs font-bold transition">
            <i class="fa-solid fa-compass text-indigo-500"></i>
            <span>Explore Digital Legacy Planning</span>
          </a>
        </div>
      </div>
    </div>
  </header>
  <!-- Spacer for fixed header -->
  <div class="h-20"></div>
"""

def get_footer():
    return """
  <!-- FOOTER -->
  <footer class="bg-gray-950 text-gray-300 pt-16 pb-8 border-t border-gray-800 mt-auto">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-10 mb-12">
        
        <!-- Brand -->
        <div class="lg:col-span-2 space-y-5">
          <a href="index.html" class="flex items-center gap-3 group">
            <div class="w-10 h-10 bg-gradient-to-tr from-indigo-600 to-indigo-500 rounded-xl flex items-center justify-center text-white font-bold text-xl group-hover:scale-105 transition-transform shadow-md shadow-indigo-600/30 flex-shrink-0 logo-box">
              <i class="fa-solid fa-shield-halved"></i>
            </div>
            <div class="flex flex-col">
              <span class="font-bold text-xl sm:text-2xl text-white tracking-tight leading-none">Legacy<span class="text-indigo-400">Vault</span></span>
              <span class="text-[10px] text-gray-400 font-medium tracking-wide uppercase mt-0.5">Digital Estate & Password Legacy</span>
            </div>
          </a>
          <p class="text-gray-400 text-sm leading-relaxed max-w-sm">
            Empowering individuals and families to secure, catalog, and seamlessly transfer passwords, crypto assets, accounts, and confidential estate directives with zero-knowledge military-grade encryption.
          </p>
          <div class="flex space-x-3 pt-2">
            <a href="https://twitter.com" target="_blank" rel="noopener noreferrer" class="w-9 h-9 rounded-lg bg-gray-900 flex items-center justify-center text-white hover:bg-indigo-600 transition shadow-sm" aria-label="X (formerly Twitter)" title="X (formerly Twitter)">
              <svg style="width: 15px; height: 15px; fill: #ffffff; display: block;" viewBox="0 0 24 24" aria-hidden="true">
                <path fill="#ffffff" d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/>
              </svg>
            </a>
            <a href="https://linkedin.com" target="_blank" rel="noopener noreferrer" class="w-9 h-9 rounded-lg bg-gray-900 flex items-center justify-center text-white hover:bg-indigo-600 transition shadow-sm text-sm" aria-label="LinkedIn" title="LinkedIn">
              <i class="fa-brands fa-linkedin-in text-base text-white"></i>
            </a>
            <a href="https://github.com" target="_blank" rel="noopener noreferrer" class="w-9 h-9 rounded-lg bg-gray-900 flex items-center justify-center text-white hover:bg-indigo-600 transition shadow-sm text-sm" aria-label="GitHub" title="GitHub">
              <i class="fa-brands fa-github text-base text-white"></i>
            </a>
            <a href="https://youtube.com" target="_blank" rel="noopener noreferrer" class="w-9 h-9 rounded-lg bg-gray-900 flex items-center justify-center text-white hover:bg-indigo-600 transition shadow-sm text-sm" aria-label="YouTube" title="YouTube">
              <i class="fa-brands fa-youtube text-base text-white"></i>
            </a>
          </div>
        </div>

        <!-- Dedicated Core Solutions -->
        <div>
          <h4 class="font-semibold text-white mb-5 uppercase tracking-wider text-xs">Dedicated Solutions</h4>
          <ul class="space-y-3 text-sm">
            <li><a href="digital-estate-planning.html" class="text-gray-400 hover:text-indigo-400 transition flex items-center gap-2"><i class="fa-solid fa-chevron-right text-[10px] text-indigo-500"></i> Digital Estate Planning</a></li>
            <li><a href="password-account-management.html" class="text-gray-400 hover:text-indigo-400 transition flex items-center gap-2"><i class="fa-solid fa-chevron-right text-[10px] text-indigo-500"></i> Password & Account Vault</a></li>
            <li><a href="trusted-contacts.html" class="text-gray-400 hover:text-indigo-400 transition flex items-center gap-2"><i class="fa-solid fa-chevron-right text-[10px] text-indigo-500"></i> Trusted Contacts Setup</a></li>
            <li><a href="security-privacy.html" class="text-gray-400 hover:text-indigo-400 transition flex items-center gap-2"><i class="fa-solid fa-chevron-right text-[10px] text-indigo-500"></i> Security & Zero-Knowledge</a></li>
            <li><a href="resources-guide.html" class="text-gray-400 hover:text-indigo-400 transition flex items-center gap-2"><i class="fa-solid fa-chevron-right text-[10px] text-indigo-500"></i> Digital Legacy Guide</a></li>
          </ul>
        </div>

        <!-- Resources & Guides -->
        <div>
          <h4 class="font-semibold text-white mb-5 uppercase tracking-wider text-xs">Knowledge & Guide</h4>
          <ul class="space-y-3 text-sm">
            <li><a href="resources-guide.html#checklist" class="text-gray-400 hover:text-indigo-400 transition">Estate Planning Checklist</a></li>
            <li><a href="resources-guide.html#legal" class="text-gray-400 hover:text-indigo-400 transition">RUFADAA Compliance</a></li>
            <li><a href="resources-guide.html#executor" class="text-gray-400 hover:text-indigo-400 transition">Digital Executor Guide</a></li>
            <li><a href="blog.html" class="text-gray-400 hover:text-indigo-400 transition">Security & Privacy Blog</a></li>
            <li><a href="dashboard.html" class="text-gray-400 hover:text-indigo-400 transition">Live Vault Demo</a></li>
          </ul>
        </div>

        <!-- Legal & Compliance -->
        <div>
          <h4 class="font-semibold text-white mb-5 uppercase tracking-wider text-xs">Trust & Legal</h4>
          <ul class="space-y-3 text-sm">
            <li><a href="security-privacy.html#encryption" class="text-gray-400 hover:text-indigo-400 transition">AES-256 Architecture</a></li>
            <li><a href="contact.html" class="text-gray-400 hover:text-indigo-400 transition">Legal Counsel Inquiries</a></li>
            <li><a href="about.html" class="text-gray-400 hover:text-indigo-400 transition">About Our Mission</a></li>
            <li><a href="contact.html" class="text-gray-400 hover:text-indigo-400 transition">Contact Support</a></li>
            <li class="pt-2">
              <span class="inline-flex items-center gap-1.5 px-2.5 py-1 rounded bg-green-950/60 text-green-400 border border-green-800 text-[11px] font-medium">
                <i class="fa-solid fa-circle-check text-[9px]"></i> Zero-Knowledge Audited
              </span>
            </li>
          </ul>
        </div>
      </div>

      <div class="border-t border-gray-800 pt-8 flex flex-col md:flex-row justify-between items-center gap-4 text-xs text-gray-500">
        <p>
          &copy; 2026 LegacyVault Inc. All rights reserved. Digital Estate Planning & Password Legacy Service.
        </p>
        <div class="flex items-center gap-6">
          <a href="security-privacy.html" class="hover:text-gray-400 transition">Security Policy</a>
          <a href="contact.html" class="hover:text-gray-400 transition">Terms of Service</a>
          <a href="contact.html" class="hover:text-gray-400 transition">Privacy Practices</a>
        </div>
      </div>
    </div>
  </footer>

  <!-- Scroll to Top -->
  <button id="scroll-to-top" class="fixed bottom-8 right-8 w-11 h-11 bg-indigo-600 text-white rounded-xl shadow-xl flex items-center justify-center opacity-0 translate-y-10 transition-all duration-300 pointer-events-none hover:bg-indigo-700 z-40" aria-label="Scroll to top">
    <i class="fa-solid fa-arrow-up text-sm"></i>
  </button>
"""

def wrap_html(title, content, active_page="index.html"):
    header = get_header(active_page)
    footer = get_footer()
    return f"""<!DOCTYPE html>
<html lang="en" class="scroll-smooth" dir="ltr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | LegacyVault - Digital Estate & Password Legacy Service</title>
  <meta name="description" content="Secure, catalog, and legally transfer passwords, digital assets, and legacy instructions with LegacyVault - Digital Estate Planning & Password Legacy Service.">
  
  <!-- Favicon -->
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 512 512'%3E%3Crect width='512' height='512' rx='100' fill='%234f46e5' /%3E%3Cg transform='translate(128, 128) scale(0.5)' fill='%23ffffff'%3E%3Cpath d='M256 0c-14.7 0-28.7 6-39 16.7L42.5 197.3C15.3 225 0 263.6 0 304v96c0 61.9 50.1 112 112 112h144V0z' /%3E%3Cpath opacity='0.75' d='M256 0v512h144c61.9 0 112-50.1 112-112v-96c0-40.4-15.3-79-42.5-106.7L295 16.7C284.7 6 270.7 0 256 0z' /%3E%3C/g%3E%3C/svg%3E" type="image/svg+xml">

  <!-- Google Fonts: Inter & Outfit -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Outfit:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  
  <!-- FontAwesome -->
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">
  
  <!-- Tailwind CSS -->
  <script src="https://cdn.tailwindcss.com"></script>
  
  <!-- Tailwind Config -->
  <script>
    tailwind.config = {{
      darkMode: 'class',
      theme: {{
        extend: {{
          fontFamily: {{
            sans: ['Inter', 'sans-serif'],
            heading: ['Outfit', 'sans-serif'],
          }},
          colors: {{
            indigo: {{
              50: '#eef2ff',
              100: '#e0e7ff',
              200: '#c7d2fe',
              300: '#a5b4fc',
              400: '#818cf8',
              500: '#6366f1',
              600: '#4f46e5',
              700: '#4338ca',
              800: '#3730a3',
              900: '#312e81',
              950: '#1e1b4b',
            }}
          }},
          animation: {{
            'fade-in-up': 'fadeInUp 0.6s ease-out forwards',
          }},
          keyframes: {{
            fadeInUp: {{
              '0%': {{ opacity: 0, transform: 'translateY(20px)' }},
              '100%': {{ opacity: 1, transform: 'translateY(0)' }},
            }}
          }}
        }}
      }}
    }}
  </script>
  
  <!-- Custom Styles -->
  <link rel="stylesheet" href="styles.css">
</head>
<body class="bg-white dark:bg-gray-900 text-gray-900 dark:text-gray-100 font-sans min-h-screen flex flex-col transition-colors duration-300">
  
  {header}

  <main class="flex-grow flex flex-col w-full">
    {content}
  </main>

  {footer}

  <script src="script.js"></script>
</body>
</html>"""

# -------------------------------------------------------------
# 1. INDEX.HTML: Landing Page with Dedicated Sections & CTAs
# -------------------------------------------------------------
index_content = """
    <!-- HERO SECTION -->
    <section class="relative pt-16 pb-20 lg:pt-28 lg:pb-36 overflow-hidden bg-gradient-to-b from-indigo-50/70 via-white to-white dark:from-gray-950 dark:via-gray-900 dark:to-gray-900 border-b border-gray-100 dark:border-gray-800">
      <!-- Background Image: Bright, Crisp & High-Impact -->
      <div class="absolute inset-0 z-0 overflow-hidden pointer-events-none">
        <img src="images/hero-main.jpg" alt="LegacyVault Vault Architecture" class="w-full h-full object-cover object-center opacity-85 dark:opacity-65 brightness-110 contrast-110 saturate-110 scale-105 transform">
        <!-- Bright contrast overlay to ensure all foreground text shines vividly with zero background visual interference -->
        <div class="absolute inset-0 bg-gradient-to-r from-white/95 via-white/85 to-white/40 dark:from-gray-950/95 dark:via-gray-950/85 dark:to-gray-950/50"></div>
        <div class="absolute inset-0 bg-gradient-to-t from-white via-transparent to-transparent dark:from-gray-950 dark:via-transparent dark:to-transparent"></div>
        <div class="absolute inset-0 opacity-15 dark:opacity-10 bg-[radial-gradient(#4f46e5_1px,transparent_1px)] [background-size:24px_24px]"></div>
      </div>
      
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <div class="grid lg:grid-cols-12 gap-12 lg:gap-8 items-center">
          
          <!-- Left Column: Introduction & Value Proposition -->
          <div class="lg:col-span-7 space-y-8 animate-fade-in-up">
            
            <!-- Value Prop Eyebrow Badge: Bright, Glowing & High Contrast -->
            <div class="inline-flex items-center gap-2.5 px-4 py-2 rounded-full bg-indigo-50/95 dark:bg-indigo-950/90 text-indigo-950 dark:text-indigo-200 font-bold text-xs sm:text-sm border-2 border-indigo-400/80 dark:border-indigo-400/70 shadow-md backdrop-blur-md">
              <span class="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse shadow-[0_0_8px_#34d399]"></span>
              <i class="fa-solid fa-shield-halved text-indigo-600 dark:text-indigo-300 text-sm"></i>
              <span class="tracking-wide">Digital Estate Planning &amp; Password Legacy Service</span>
            </div>

            <!-- Main Headline: Crisp, Radiant & Vividly Contrasting -->
            <h1 class="font-heading text-4xl sm:text-5xl lg:text-6xl font-black tracking-tight leading-[1.15] text-gray-950 dark:text-white drop-shadow-sm">
              Protect Your <span class="text-transparent bg-clip-text bg-gradient-to-r from-indigo-600 via-purple-600 to-cyan-600 dark:from-indigo-300 dark:via-purple-200 dark:to-cyan-300 font-black">Digital Estate</span> &amp; Passwords For Those You Love
            </h1>

            <!-- Value Proposition & Service Explanation: Bright, Clear, High Legibility -->
            <p class="text-lg sm:text-xl text-gray-950 dark:text-white font-medium max-w-2xl leading-relaxed">
              Ensure your loved ones have verified, seamless, and cryptographically secure access to your passwords, digital assets, cloud accounts, and final directives. Powered by zero-knowledge military-grade encryption and legal RUFADAA compliance.
            </p>

            <!-- MANDATORY PROMINENT CTA BUTTONS (Hero Section) -->
            <div class="flex flex-col sm:flex-row flex-wrap gap-4 pt-2">
              <!-- Exact CTA 1 -->
              <a href="digital-estate-planning.html" class="px-6 py-3.5 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl font-bold text-center transition shadow-lg shadow-indigo-600/30 text-base min-h-[50px] inline-flex items-center justify-center gap-2.5 group">
                <i class="fa-solid fa-file-signature text-lg group-hover:scale-110 transition-transform"></i>
                <span>Create Your Digital Will</span>
              </a>

              <!-- Exact CTA 2 -->
              <a href="signup.html" class="px-6 py-3.5 bg-gray-900 dark:bg-white text-white dark:text-gray-900 hover:bg-gray-800 dark:hover:bg-gray-100 rounded-xl font-bold text-center transition shadow-md text-base min-h-[50px] inline-flex items-center justify-center gap-2">
                <span>Get Started</span>
                <i class="fa-solid fa-arrow-right text-xs"></i>
              </a>

              <!-- Exact CTA 3 -->
              <a href="#digital-estate-planning" class="px-6 py-3.5 bg-white/95 dark:bg-gray-800 text-gray-950 dark:text-white border-2 border-gray-300 dark:border-gray-600 hover:border-indigo-600 dark:hover:border-indigo-400 rounded-xl font-bold text-center transition shadow-sm text-base min-h-[50px] inline-flex items-center justify-center gap-2">
                <i class="fa-solid fa-compass text-indigo-600 dark:text-indigo-400"></i>
                <span>Explore Digital Legacy Planning</span>
              </a>
            </div>

            <!-- Trust Bar / Security Proof: Bright Badges with High Contrast Icons & Labels -->
            <div class="pt-6 border-t border-gray-200/80 dark:border-gray-800 grid grid-cols-2 sm:grid-cols-4 gap-3">
              <div class="flex items-center gap-2.5 px-3 py-2 rounded-xl bg-white/95 dark:bg-gray-900/90 border border-indigo-100 dark:border-gray-800 shadow-sm backdrop-blur-sm">
                <i class="fa-solid fa-lock text-indigo-600 dark:text-indigo-400 text-sm"></i>
                <span class="text-xs font-bold text-gray-950 dark:text-white">AES-256-GCM Vault</span>
              </div>
              <div class="flex items-center gap-2.5 px-3 py-2 rounded-xl bg-white/95 dark:bg-gray-900/90 border border-indigo-100 dark:border-gray-800 shadow-sm backdrop-blur-sm">
                <i class="fa-solid fa-eye-slash text-indigo-600 dark:text-indigo-400 text-sm"></i>
                <span class="text-xs font-bold text-gray-950 dark:text-white">Zero-Knowledge</span>
              </div>
              <div class="flex items-center gap-2.5 px-3 py-2 rounded-xl bg-white/95 dark:bg-gray-900/90 border border-indigo-100 dark:border-gray-800 shadow-sm backdrop-blur-sm">
                <i class="fa-solid fa-user-shield text-indigo-600 dark:text-indigo-400 text-sm"></i>
                <span class="text-xs font-bold text-gray-950 dark:text-white">Dead Man's Switch</span>
              </div>
              <div class="flex items-center gap-2.5 px-3 py-2 rounded-xl bg-white/95 dark:bg-gray-900/90 border border-indigo-100 dark:border-gray-800 shadow-sm backdrop-blur-sm">
                <i class="fa-solid fa-scale-balanced text-indigo-600 dark:text-indigo-400 text-sm"></i>
                <span class="text-xs font-bold text-gray-950 dark:text-white">RUFADAA Ready</span>
              </div>
            </div>

          </div>

          <!-- Right Column: Interactive Vault Dashboard Visual -->
          <div class="lg:col-span-5 relative">
            <div class="relative mx-auto max-w-md lg:max-w-none rounded-2xl bg-gradient-to-tr from-indigo-500/30 via-purple-500/30 to-blue-500/30 p-2 shadow-2xl">
              <div class="bg-gray-950 rounded-2xl border-2 border-indigo-500/30 p-6 text-white shadow-2xl space-y-6">
                
                <!-- Card Header -->
                <div class="flex items-center justify-between border-b border-gray-800 pb-4">
                  <div class="flex items-center gap-3">
                    <div class="w-10 h-10 rounded-xl bg-indigo-600/40 border border-indigo-400/50 flex items-center justify-center text-indigo-300 shadow-sm">
                      <i class="fa-solid fa-vault text-lg"></i>
                    </div>
                    <div>
                      <h4 class="font-extrabold text-base text-white tracking-wide">Protected Estate Vault</h4>
                      <p class="text-xs text-gray-200">Status: <span class="text-emerald-300 font-bold">Active &amp; Encrypted</span></p>
                    </div>
                  </div>
                  <span class="px-3 py-1 rounded-full bg-emerald-500/20 border border-emerald-400/50 text-emerald-300 text-xs font-bold shadow-[0_0_10px_rgba(52,211,153,0.25)]">Live 256-bit</span>
                </div>

                <!-- Asset Summary Widgets -->
                <div class="grid grid-cols-2 gap-3 text-left">
                  <div class="p-3.5 rounded-xl bg-gray-900/90 border border-gray-700/80 shadow-md">
                    <div class="flex items-center justify-between text-gray-200 text-xs font-semibold mb-1">
                      <span class="text-gray-200 font-bold">Credentials</span>
                      <i class="fa-solid fa-key text-indigo-300"></i>
                    </div>
                    <div class="text-2xl font-black text-white">142 Items</div>
                    <div class="text-xs text-gray-300 font-medium mt-1">Passwords &amp; 2FA Seeds</div>
                  </div>

                  <div class="p-3.5 rounded-xl bg-gray-900/90 border border-gray-700/80 shadow-md">
                    <div class="flex items-center justify-between text-gray-200 text-xs font-semibold mb-1">
                      <span class="text-gray-200 font-bold">Digital Assets</span>
                      <i class="fa-solid fa-coins text-amber-300"></i>
                    </div>
                    <div class="text-2xl font-black text-white">$248,500</div>
                    <div class="text-xs text-gray-300 font-medium mt-1">Crypto, Domains, Portfolios</div>
                  </div>
                </div>

                <!-- Trusted Contacts Status -->
                <div class="p-4 rounded-xl bg-gray-900/90 border border-gray-700/80 space-y-3 shadow-md">
                  <div class="flex items-center justify-between text-xs">
                    <span class="font-bold text-white tracking-wide">Designated Trusted Contacts</span>
                    <span class="text-indigo-300 font-extrabold">2 of 3 Confirmed</span>
                  </div>
                  <div class="space-y-2">
                    <div class="flex items-center justify-between text-xs bg-gray-950/80 px-3.5 py-2.5 rounded-lg border border-gray-800">
                      <div class="flex items-center gap-2">
                        <i class="fa-solid fa-user-check text-emerald-400"></i>
                        <span class="text-white font-semibold">Sarah Jenkins (Spouse - Primary)</span>
                      </div>
                      <span class="text-[11px] bg-emerald-500/25 border border-emerald-400/40 text-emerald-200 font-bold px-2 py-0.5 rounded">Full Vault</span>
                    </div>
                    <div class="flex items-center justify-between text-xs bg-gray-950/80 px-3.5 py-2.5 rounded-lg border border-gray-800">
                      <div class="flex items-center gap-2">
                        <i class="fa-solid fa-user-check text-emerald-400"></i>
                        <span class="text-white font-semibold">David Miller (Estate Attorney)</span>
                      </div>
                      <span class="text-[11px] bg-blue-500/25 border border-blue-400/40 text-blue-200 font-bold px-2 py-0.5 rounded">Digital Will</span>
                    </div>
                  </div>
                </div>

                <!-- Heartbeat & Release Trigger -->
                <div class="p-3.5 rounded-xl bg-indigo-950/70 border border-indigo-500/50 flex items-center justify-between shadow-md">
                  <div class="flex items-center gap-3">
                    <div class="w-8 h-8 rounded-lg bg-indigo-600 flex items-center justify-center text-white text-xs shadow-sm">
                      <i class="fa-solid fa-heart-pulse"></i>
                    </div>
                    <div>
                      <p class="text-xs font-bold text-white">Inactivity Heartbeat</p>
                      <p class="text-[11px] text-indigo-200 font-medium">Next Ping: In 28 days (30-day delay)</p>
                    </div>
                  </div>
                  <span class="text-xs text-emerald-300 font-extrabold flex items-center gap-1.5"><i class="fa-solid fa-check"></i> Armed</span>
                </div>

                <!-- Quick Action in Card -->
                <a href="digital-estate-planning.html" class="block w-full py-3 text-center text-xs font-bold bg-indigo-600 hover:bg-indigo-500 rounded-xl text-white shadow-lg shadow-indigo-600/40 transition tracking-wide uppercase">
                  <i class="fa-solid fa-pen-nib mr-1.5"></i> Update Digital Estate Instructions
                </a>

              </div>
            </div>
          </div>

        </div>
      </div>
    </section>

    <!-- SECTION 1: WHY DIGITAL ESTATE PLANNING MATTERS & BENEFITS OF PLANNING FOR DIGITAL ASSETS -->
    <section class="py-20 lg:py-28 bg-white dark:bg-gray-900" id="why-it-matters">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        <div class="text-center max-w-3xl mx-auto mb-16 space-y-4">
          <span class="text-indigo-600 dark:text-indigo-400 font-bold uppercase tracking-wider text-xs">The Digital Age Dilemma</span>
          <h2 class="font-heading text-3xl sm:text-4xl lg:text-5xl font-bold tracking-tight text-gray-900 dark:text-white">
            Why Digital Estate Planning Matters
          </h2>
          <p class="text-gray-600 dark:text-gray-400 text-base sm:text-lg">
            Today, over 90% of our financial life, memories, and communication are locked behind passwords and two-factor authentication. Traditional paper wills cannot unlock your encrypted digital world.
          </p>
        </div>

        <!-- The Crisis of Unplanned Digital Estates -->
        <div class="grid md:grid-cols-2 lg:grid-cols-4 gap-8 mb-16">
          <div class="p-6 rounded-2xl bg-rose-50/50 dark:bg-rose-950/20 border border-rose-100 dark:border-rose-900/40 space-y-3">
            <div class="w-12 h-12 rounded-xl bg-rose-600/10 text-rose-600 dark:text-rose-400 flex items-center justify-center text-xl font-bold">
              <i class="fa-solid fa-lock"></i>
            </div>
            <h3 class="font-bold text-lg text-gray-900 dark:text-white">Permanently Locked Accounts</h3>
            <p class="text-sm text-gray-600 dark:text-gray-400 leading-relaxed">
              When someone passes away, bank portals, cloud drives, and email accounts lock heirs out. Without credentials, probate courts can take 12-18 months to intervene.
            </p>
          </div>

          <div class="p-6 rounded-2xl bg-amber-50/50 dark:bg-amber-950/20 border border-amber-100 dark:border-amber-900/40 space-y-3">
            <div class="w-12 h-12 rounded-xl bg-amber-600/10 text-amber-600 dark:text-amber-400 flex items-center justify-center text-xl font-bold">
              <i class="fa-solid fa-credit-card"></i>
            </div>
            <h3 class="font-bold text-lg text-gray-900 dark:text-white">Draining Recurring Subscriptions</h3>
            <p class="text-sm text-gray-600 dark:text-gray-400 leading-relaxed">
              SaaS tools, web hosting, streaming services, and auto-renewing subscriptions continue silently siphoning bank accounts because no one can log in to cancel.
            </p>
          </div>

          <div class="p-6 rounded-2xl bg-purple-50/50 dark:bg-purple-950/20 border border-purple-100 dark:border-purple-900/40 space-y-3">
            <div class="w-12 h-12 rounded-xl bg-purple-600/10 text-purple-600 dark:text-purple-400 flex items-center justify-center text-xl font-bold">
              <i class="fa-solid fa-images"></i>
            </div>
            <h3 class="font-bold text-lg text-gray-900 dark:text-white">Irreplaceable Family Memories</h3>
            <p class="text-sm text-gray-600 dark:text-gray-400 leading-relaxed">
              Decades of baby photos, vacation videos, family family trees, and heartfelt personal correspondence in iCloud or Google Photos get deleted due to inactivity.
            </p>
          </div>

          <div class="p-6 rounded-2xl bg-blue-50/50 dark:bg-blue-950/20 border border-blue-100 dark:border-blue-900/40 space-y-3">
            <div class="w-12 h-12 rounded-xl bg-blue-600/10 text-blue-600 dark:text-blue-400 flex items-center justify-center text-xl font-bold">
              <i class="fa-solid fa-coins"></i>
            </div>
            <h3 class="font-bold text-lg text-gray-900 dark:text-white">Lost Crypto & Digital Wealth</h3>
            <p class="text-sm text-gray-600 dark:text-gray-400 leading-relaxed">
              Over $30 Billion in cryptocurrency and domain investments have been lost forever simply because private keys and seed phrases were never securely passed on.
            </p>
          </div>
        </div>

        <!-- Core Benefits of Planning for Digital Assets -->
        <div class="bg-gradient-to-br from-indigo-900 to-gray-900 rounded-3xl p-8 sm:p-12 text-white shadow-2xl relative overflow-hidden">
          <div class="absolute -right-12 -bottom-12 w-80 h-80 rounded-full bg-indigo-600/20 blur-3xl pointer-events-none"></div>
          
          <div class="relative z-10 grid lg:grid-cols-2 gap-10 items-center">
            <div class="space-y-6">
              <span class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-500/20 text-indigo-300 text-xs font-semibold">
                <i class="fa-solid fa-circle-check"></i> Key Strategic Advantages
              </span>
              <h3 class="font-heading text-2xl sm:text-3xl font-bold">
                The Tangible Benefits of Planning for Digital Assets
              </h3>
              <p class="text-gray-300 text-base leading-relaxed">
                By organizing your digital estate ahead of time, you eliminate ambiguity, protect your surviving family members from emotional stress, and guarantee that what took a lifetime to build is transferred securely and lawfully.
              </p>
              <div class="flex flex-wrap gap-4 pt-2">
                <a href="digital-estate-planning.html" class="px-6 py-3 bg-indigo-600 hover:bg-indigo-500 rounded-xl text-white font-bold text-sm transition shadow-lg flex items-center gap-2">
                  <i class="fa-solid fa-file-signature"></i> Create Your Digital Will
                </a>
                <a href="resources-guide.html" class="px-6 py-3 bg-white/10 hover:bg-white/20 rounded-xl text-white font-medium text-sm transition flex items-center gap-2">
                  <i class="fa-solid fa-book-open"></i> Read the Digital Legacy Guide
                </a>
              </div>
            </div>

            <div class="grid sm:grid-cols-2 gap-4 text-sm">
              <div class="p-5 rounded-2xl bg-white/5 border border-white/10 space-y-2">
                <div class="text-indigo-400 font-bold flex items-center gap-2">
                  <i class="fa-solid fa-gavel"></i>
                  <span>Legal Compliance</span>
                </div>
                <p class="text-xs text-gray-300 leading-relaxed">
                  Compliant with the Revised Uniform Fiduciary Access to Digital Assets Act (RUFADAA), giving legal authority to your named executor.
                </p>
              </div>

              <div class="p-5 rounded-2xl bg-white/5 border border-white/10 space-y-2">
                <div class="text-emerald-400 font-bold flex items-center gap-2">
                  <i class="fa-solid fa-shield-virus"></i>
                  <span>Fraud & Identity Shield</span>
                </div>
                <p class="text-xs text-gray-300 leading-relaxed">
                  Prevents hackers from taking over dormant accounts for ghost-fraud, credit fraud, or synthetic identity theft.
                </p>
              </div>

              <div class="p-5 rounded-2xl bg-white/5 border border-white/10 space-y-2">
                <div class="text-blue-400 font-bold flex items-center gap-2">
                  <i class="fa-solid fa-stopwatch"></i>
                  <span>Zero Probate Delay</span>
                </div>
                <p class="text-xs text-gray-300 leading-relaxed">
                  Trusted contacts receive time-gated access without waiting for grueling court subpoenas or multi-year legal battles.
                </p>
              </div>

              <div class="p-5 rounded-2xl bg-white/5 border border-white/10 space-y-2">
                <div class="text-amber-400 font-bold flex items-center gap-2">
                  <i class="fa-solid fa-envelope-open-text"></i>
                  <span>Direct Personal Messages</span>
                </div>
                <p class="text-xs text-gray-300 leading-relaxed">
                  Leave personal encrypted legacy letters, farewell video recordings, and unsaid words exclusively for specific individuals.
                </p>
              </div>
            </div>

          </div>
        </div>

      </div>
    </section>

    <!-- SECTION 2: DEDICATED "DIGITAL ESTATE PLANNING" SECTION -->
    <section class="py-20 lg:py-28 bg-gray-50 dark:bg-gray-950 border-t border-b border-gray-200 dark:border-gray-800" id="digital-estate-planning">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        <div class="grid lg:grid-cols-2 gap-16 items-center">
          
          <div class="space-y-6">
            <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-indigo-100 dark:bg-indigo-900/50 text-indigo-700 dark:text-indigo-300 text-xs font-bold">
              <i class="fa-solid fa-folder-tree"></i> Dedicated Solution 01
            </div>

            <h2 class="font-heading text-3xl sm:text-4xl lg:text-5xl font-bold text-gray-900 dark:text-white leading-tight">
              Digital Estate Planning
            </h2>

            <p class="text-gray-600 dark:text-gray-300 text-lg leading-relaxed">
              Our Digital Estate Planning engine allows you to catalog every facet of your online presence—from financial brokerages and cryptocurrency holdings to intellectual property, blogs, and memorialized social profiles.
            </p>

            <div class="space-y-4 pt-2">
              <div class="flex items-start gap-4">
                <div class="w-9 h-9 rounded-lg bg-indigo-600 text-white flex items-center justify-center flex-shrink-0 mt-1">
                  <i class="fa-solid fa-list-check text-sm"></i>
                </div>
                <div>
                  <h4 class="font-bold text-base text-gray-900 dark:text-white">Comprehensive Digital Asset Inventory</h4>
                  <p class="text-sm text-gray-600 dark:text-gray-400">Step-by-step wizard to map financial portals, cloud repositories, crypto wallets, and domain portfolios.</p>
                </div>
              </div>

              <div class="flex items-start gap-4">
                <div class="w-9 h-9 rounded-lg bg-indigo-600 text-white flex items-center justify-center flex-shrink-0 mt-1">
                  <i class="fa-solid fa-file-signature text-sm"></i>
                </div>
                <div>
                  <h4 class="font-bold text-base text-gray-900 dark:text-white">Digital Will Annex Generation</h4>
                  <p class="text-sm text-gray-600 dark:text-gray-400">Generate legal directives that legally accompany your traditional Will or Living Trust under RUFADAA guidelines.</p>
                </div>
              </div>

              <div class="flex items-start gap-4">
                <div class="w-9 h-9 rounded-lg bg-indigo-600 text-white flex items-center justify-center flex-shrink-0 mt-1">
                  <i class="fa-solid fa-trash-can-arrow-up text-sm"></i>
                </div>
                <div>
                  <h4 class="font-bold text-base text-gray-900 dark:text-white">Account Disposition & Memorialization Directives</h4>
                  <p class="text-sm text-gray-600 dark:text-gray-400">Specify whether accounts should be permanently erased, downloaded, or transitioned to memorial status.</p>
                </div>
              </div>
            </div>

            <!-- Dedicated CTAs -->
            <div class="flex flex-wrap gap-4 pt-4">
              <a href="digital-estate-planning.html" class="px-6 py-3.5 bg-indigo-600 hover:bg-indigo-700 text-white font-bold rounded-xl text-sm transition shadow-lg shadow-indigo-600/30 flex items-center gap-2">
                <i class="fa-solid fa-file-signature"></i> Create Your Digital Will
              </a>
              <a href="resources-guide.html" class="px-6 py-3.5 border border-gray-300 dark:border-gray-700 hover:border-indigo-600 text-gray-700 dark:text-gray-300 font-semibold rounded-xl text-sm transition flex items-center gap-2">
                <i class="fa-solid fa-compass"></i> Explore Digital Legacy Planning
              </a>
            </div>

          </div>

          <!-- Interactive Asset Planner Preview -->
          <div class="relative">
            <div class="bg-white dark:bg-gray-900 rounded-3xl p-6 sm:p-8 border border-gray-200 dark:border-gray-800 shadow-xl space-y-5">
              <div class="flex items-center justify-between border-b border-gray-100 dark:border-gray-800 pb-4">
                <h3 class="font-bold text-gray-900 dark:text-white text-base">Digital Asset Catalog Sample</h3>
                <span class="text-xs bg-indigo-50 dark:bg-indigo-950 text-indigo-600 dark:text-indigo-400 px-3 py-1 rounded-full font-semibold">Tier 1 Encryption</span>
              </div>

              <div class="space-y-3">
                <div class="p-3.5 rounded-xl border border-gray-100 dark:border-gray-800 bg-gray-50/50 dark:bg-gray-800/40 flex items-center justify-between">
                  <div class="flex items-center gap-3">
                    <div class="w-9 h-9 rounded-lg bg-orange-100 dark:bg-orange-950/60 text-orange-600 flex items-center justify-center font-bold">
                      <i class="fa-brands fa-bitcoin"></i>
                    </div>
                    <div>
                      <p class="font-bold text-sm text-gray-900 dark:text-white">Hardware Crypto Wallet (Ledger)</p>
                      <p class="text-xs text-gray-500">Seed phrase stored in encrypted vault &bull; Release to Son</p>
                    </div>
                  </div>
                  <span class="text-xs font-semibold text-emerald-600 dark:text-emerald-400">Assigned</span>
                </div>

                <div class="p-3.5 rounded-xl border border-gray-100 dark:border-gray-800 bg-gray-50/50 dark:bg-gray-800/40 flex items-center justify-between">
                  <div class="flex items-center gap-3">
                    <div class="w-9 h-9 rounded-lg bg-blue-100 dark:bg-blue-950/60 text-blue-600 flex items-center justify-center font-bold">
                      <i class="fa-brands fa-google"></i>
                    </div>
                    <div>
                      <p class="font-bold text-sm text-gray-900 dark:text-white">Google Workspace & Photos</p>
                      <p class="text-xs text-gray-500">Takeout backup directive &bull; Release to Spouse</p>
                    </div>
                  </div>
                  <span class="text-xs font-semibold text-emerald-600 dark:text-emerald-400">Assigned</span>
                </div>

                <div class="p-3.5 rounded-xl border border-gray-100 dark:border-gray-800 bg-gray-50/50 dark:bg-gray-800/40 flex items-center justify-between">
                  <div class="flex items-center gap-3">
                    <div class="w-9 h-9 rounded-lg bg-emerald-100 dark:bg-emerald-950/60 text-emerald-600 flex items-center justify-center font-bold">
                      <i class="fa-solid fa-building-columns"></i>
                    </div>
                    <div>
                      <p class="font-bold text-sm text-gray-900 dark:text-white">Vanguard & Fidelity Brokerage</p>
                      <p class="text-xs text-gray-500">Account numbers & Executor letter &bull; Release to Attorney</p>
                    </div>
                  </div>
                  <span class="text-xs font-semibold text-emerald-600 dark:text-emerald-400">Assigned</span>
                </div>

                <div class="p-3.5 rounded-xl border border-gray-100 dark:border-gray-800 bg-gray-50/50 dark:bg-gray-800/40 flex items-center justify-between">
                  <div class="flex items-center gap-3">
                    <div class="w-9 h-9 rounded-lg bg-purple-100 dark:bg-purple-950/60 text-purple-600 flex items-center justify-center font-bold">
                      <i class="fa-solid fa-globe"></i>
                    </div>
                    <div>
                      <p class="font-bold text-sm text-gray-900 dark:text-white">Domain Portfolios & Cloudflare</p>
                      <p class="text-xs text-gray-500">DNS instructions & business continuity guide</p>
                    </div>
                  </div>
                  <span class="text-xs font-semibold text-emerald-600 dark:text-emerald-400">Assigned</span>
                </div>
              </div>

              <div class="pt-2">
                <a href="digital-estate-planning.html" class="block w-full py-3 text-center text-xs font-bold text-indigo-600 dark:text-indigo-400 hover:bg-indigo-50 dark:hover:bg-indigo-950/50 rounded-xl border border-indigo-200 dark:border-indigo-800 transition">
                  View Full Digital Estate Planning Feature Guide <i class="fa-solid fa-arrow-right ml-1"></i>
                </a>
              </div>
            </div>
          </div>

        </div>

      </div>
    </section>

    <!-- SECTION 3: DEDICATED "PASSWORD & ACCOUNT MANAGEMENT" SECTION -->
    <section class="py-20 lg:py-28 bg-white dark:bg-gray-900" id="password-management">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        <div class="text-center max-w-3xl mx-auto mb-16 space-y-4">
          <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-indigo-100 dark:bg-indigo-900/50 text-indigo-700 dark:text-indigo-300 text-xs font-bold">
            <i class="fa-solid fa-key"></i> Dedicated Solution 02
          </div>
          <h2 class="font-heading text-3xl sm:text-4xl lg:text-5xl font-bold tracking-tight text-gray-900 dark:text-white">
            Password & Account Management
          </h2>
          <p class="text-gray-600 dark:text-gray-400 text-base sm:text-lg">
            A zero-knowledge password vault built specifically for life and legacy. Manage your daily logins with maximum convenience while ensuring designated heirs receive credentials automatically when conditions are verified.
          </p>
        </div>

        <div class="grid md:grid-cols-3 gap-6 lg:gap-8 items-stretch">
          
          <!-- Card 1 -->
          <div class="bg-gray-50 dark:bg-gray-800/40 rounded-2xl p-6 lg:p-8 border border-gray-200 dark:border-gray-800 flex flex-col justify-between hover:border-indigo-500 transition group h-full">
            <div class="flex flex-col flex-grow">
              <div class="w-12 h-12 rounded-xl bg-indigo-600 text-white flex items-center justify-center text-xl font-bold group-hover:scale-110 transition-transform mb-4">
                <i class="fa-solid fa-shield-cat"></i>
              </div>
              <div class="vault-title-wrap" style="min-height: 4.5rem; display: flex; align-items: flex-start; margin-bottom: 0.75rem;">
                <h3 class="font-bold text-lg lg:text-xl text-gray-900 dark:text-white leading-snug">
                  Zero-Knowledge Vault
                </h3>
              </div>
              <div class="vault-text-wrap" style="min-height: 8.5rem; margin-bottom: 1rem;">
                <p class="text-sm text-gray-600 dark:text-gray-400 leading-relaxed" style="margin: 0; text-align: left; hyphens: none; -webkit-hyphens: none; text-wrap: pretty;">
                  Every credential is encrypted with keys derived locally on your device using Argon2id and AES-256-GCM. We never store or transmit your plaintext password.
                </p>
              </div>
            </div>
            <div class="pt-4 border-t border-gray-200/80 dark:border-gray-700/80 mt-auto">
              <ul class="text-xs text-gray-500 dark:text-gray-400 space-y-2">
                <li class="flex items-center"><i class="fa-solid fa-check text-emerald-500 mr-2 flex-shrink-0"></i> <span>Client-side key generation</span></li>
                <li class="flex items-center"><i class="fa-solid fa-check text-emerald-500 mr-2 flex-shrink-0"></i> <span>2FA seed code preservation</span></li>
                <li class="flex items-center"><i class="fa-solid fa-check text-emerald-500 mr-2 flex-shrink-0"></i> <span>Secure custom field notes</span></li>
              </ul>
            </div>
          </div>

          <!-- Card 2 -->
          <div class="bg-gray-50 dark:bg-gray-800/40 rounded-2xl p-6 lg:p-8 border border-gray-200 dark:border-gray-800 flex flex-col justify-between hover:border-indigo-500 transition group h-full">
            <div class="flex flex-col flex-grow">
              <div class="w-12 h-12 rounded-xl bg-indigo-600 text-white flex items-center justify-center text-xl font-bold group-hover:scale-110 transition-transform mb-4">
                <i class="fa-solid fa-heart-pulse"></i>
              </div>
              <div class="vault-title-wrap" style="min-height: 4.5rem; display: flex; align-items: flex-start; margin-bottom: 0.75rem;">
                <h3 class="font-bold text-lg lg:text-xl text-gray-900 dark:text-white leading-snug">
                  Automated Heartbeat Check-ins
                </h3>
              </div>
              <div class="vault-text-wrap" style="min-height: 8.5rem; margin-bottom: 1rem;">
                <p class="text-sm text-gray-600 dark:text-gray-400 leading-relaxed" style="margin: 0; text-align: left; hyphens: none; -webkit-hyphens: none; text-wrap: pretty;">
                  Set periodic verification pings (e.g. monthly or quarterly). If a ping goes unanswered, our automated Dead Man's Switch initiates the security grace-period.
                </p>
              </div>
            </div>
            <div class="pt-4 border-t border-gray-200/80 dark:border-gray-700/80 mt-auto">
              <ul class="text-xs text-gray-500 dark:text-gray-400 space-y-2">
                <li class="flex items-center"><i class="fa-solid fa-check text-emerald-500 mr-2 flex-shrink-0"></i> <span>Multi-channel alerts (SMS, Email, App)</span></li>
                <li class="flex items-center"><i class="fa-solid fa-check text-emerald-500 mr-2 flex-shrink-0"></i> <span>Custom grace period (7 to 90 days)</span></li>
                <li class="flex items-center"><i class="fa-solid fa-check text-emerald-500 mr-2 flex-shrink-0"></i> <span>Instant false-alarm cancellation</span></li>
              </ul>
            </div>
          </div>

          <!-- Card 3 -->
          <div class="bg-gray-50 dark:bg-gray-800/40 rounded-2xl p-6 lg:p-8 border border-gray-200 dark:border-gray-800 flex flex-col justify-between hover:border-indigo-500 transition group h-full">
            <div class="flex flex-col flex-grow">
              <div class="w-12 h-12 rounded-xl bg-indigo-600 text-white flex items-center justify-center text-xl font-bold group-hover:scale-110 transition-transform mb-4">
                <i class="fa-solid fa-tags"></i>
              </div>
              <div class="vault-title-wrap" style="min-height: 4.5rem; display: flex; align-items: flex-start; margin-bottom: 0.75rem;">
                <h3 class="font-bold text-lg lg:text-xl text-gray-900 dark:text-white leading-snug">
                  Granular Account Tiers
                </h3>
              </div>
              <div class="vault-text-wrap" style="min-height: 8.5rem; margin-bottom: 1rem;">
                <p class="text-sm text-gray-600 dark:text-gray-400 leading-relaxed" style="margin: 0; text-align: left; hyphens: none; -webkit-hyphens: none; text-wrap: pretty;">
                  Categorize logins by sensitivity: Immediate Release for utilities, Executor-Only for banking and taxes, and Private with an automated erase-on-death protocol.
                </p>
              </div>
            </div>
            <div class="pt-4 border-t border-gray-200/80 dark:border-gray-700/80 mt-auto">
              <ul class="text-xs text-gray-500 dark:text-gray-400 space-y-2">
                <li class="flex items-center"><i class="fa-solid fa-check text-emerald-500 mr-2 flex-shrink-0"></i> <span>Custom recipient routing</span></li>
                <li class="flex items-center"><i class="fa-solid fa-check text-emerald-500 mr-2 flex-shrink-0"></i> <span>Auto-wipe sensitive history</span></li>
                <li class="flex items-center"><i class="fa-solid fa-check text-emerald-500 mr-2 flex-shrink-0"></i> <span>Selective decryption sharing</span></li>
              </ul>
            </div>
          </div>

        </div>

        <div class="text-center mt-12">
          <a href="password-account-management.html" class="inline-flex items-center gap-2 px-8 py-3.5 bg-indigo-600 hover:bg-indigo-700 text-white font-bold rounded-xl text-sm transition shadow-lg shadow-indigo-600/30">
            <span>Explore Password & Account Management System</span>
            <i class="fa-solid fa-arrow-right text-xs"></i>
          </a>
        </div>

      </div>
    </section>

    <!-- SECTION 4: DEDICATED "TRUSTED CONTACTS & LEGACY INSTRUCTIONS" SECTION -->
    <section class="py-20 lg:py-28 bg-gray-50 dark:bg-gray-950 border-t border-b border-gray-200 dark:border-gray-800" id="trusted-contacts">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        <div class="grid lg:grid-cols-2 gap-16 items-center">
          
          <!-- Visual Process Diagram -->
          <div class="order-2 lg:order-1 space-y-4">
            <div class="bg-white dark:bg-gray-900 rounded-2xl p-6 border border-gray-200 dark:border-gray-800 shadow-xl space-y-6">
              <h3 class="font-bold text-base text-gray-900 dark:text-white flex items-center justify-between">
                <span>The 4-Step Legacy Transfer Protocol</span>
                <span class="text-xs bg-emerald-100 dark:bg-emerald-950 text-emerald-600 dark:text-emerald-400 px-2.5 py-1 rounded-full font-semibold">Fail-Safe</span>
              </h3>

              <div class="space-y-4 text-sm">
                <div class="flex gap-4 items-start p-3 rounded-xl bg-gray-50 dark:bg-gray-800/50">
                  <div class="w-8 h-8 rounded-lg bg-indigo-600 text-white flex items-center justify-center font-bold text-xs flex-shrink-0">1</div>
                  <div>
                    <h5 class="font-bold text-gray-900 dark:text-white">You Appoint Trusted Contacts</h5>
                    <p class="text-xs text-gray-500 dark:text-gray-400 mt-0.5">Designate your spouse, children, trusted friends, or legal counsel. Set individualized permissions for each.</p>
                  </div>
                </div>

                <div class="flex gap-4 items-start p-3 rounded-xl bg-gray-50 dark:bg-gray-800/50">
                  <div class="w-8 h-8 rounded-lg bg-indigo-600 text-white flex items-center justify-center font-bold text-xs flex-shrink-0">2</div>
                  <div>
                    <h5 class="font-bold text-gray-900 dark:text-white">Emergency Request or Inactivity Trigger</h5>
                    <p class="text-xs text-gray-500 dark:text-gray-400 mt-0.5">A contact requests access or your periodic heartbeat check-in goes unanswered across multiple channels.</p>
                  </div>
                </div>

                <div class="flex gap-4 items-start p-3 rounded-xl bg-gray-50 dark:bg-gray-800/50">
                  <div class="w-8 h-8 rounded-lg bg-indigo-600 text-white flex items-center justify-center font-bold text-xs flex-shrink-0">3</div>
                  <div>
                    <h5 class="font-bold text-gray-900 dark:text-white">Mandatory Safety Grace Period</h5>
                    <p class="text-xs text-gray-500 dark:text-gray-400 mt-0.5">Our system notifies you continuously over 14-30 days. You can cancel with 1-click if it was a false alarm.</p>
                  </div>
                </div>

                <div class="flex gap-4 items-start p-3 rounded-xl bg-gray-50 dark:bg-gray-800/50">
                  <div class="w-8 h-8 rounded-lg bg-indigo-600 text-white flex items-center justify-center font-bold text-xs flex-shrink-0">4</div>
                  <div>
                    <h5 class="font-bold text-gray-900 dark:text-white">Multi-Key Decryption & Final Instructions</h5>
                    <p class="text-xs text-gray-500 dark:text-gray-400 mt-0.5">Shamir's key shards combine to decrypt designated records and private farewell letters for each recipient.</p>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Description & CTAs -->
          <div class="order-1 lg:order-2 space-y-6">
            <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-indigo-100 dark:bg-indigo-900/50 text-indigo-700 dark:text-indigo-300 text-xs font-bold">
              <i class="fa-solid fa-users"></i> Dedicated Solution 03
            </div>

            <h2 class="font-heading text-3xl sm:text-4xl lg:text-5xl font-bold text-gray-900 dark:text-white leading-tight">
              Trusted Contacts & Legacy Instructions
            </h2>

            <p class="text-gray-600 dark:text-gray-300 text-lg leading-relaxed">
              You should never have to choose between keeping your accounts private while living and making sure they are accessible when you are gone. Our protocol guarantees airtight privacy now and seamless execution later.
            </p>

            <div class="space-y-3 text-sm text-gray-600 dark:text-gray-300">
              <div class="flex items-center gap-3">
                <i class="fa-solid fa-circle-check text-indigo-600 dark:text-indigo-400"></i>
                <span>Tiered authorizations: assign executors, heirs, and business partners separate vaults.</span>
              </div>
              <div class="flex items-center gap-3">
                <i class="fa-solid fa-circle-check text-indigo-600 dark:text-indigo-400"></i>
                <span>Attach heartfelt audio, video, or encrypted written messages to any digital asset.</span>
              </div>
              <div class="flex items-center gap-3">
                <i class="fa-solid fa-circle-check text-indigo-600 dark:text-indigo-400"></i>
                <span>Multi-party verification consensus prevents unauthorized individual requests.</span>
              </div>
            </div>

            <div class="flex flex-wrap gap-4 pt-4">
              <a href="trusted-contacts.html" class="px-6 py-3.5 bg-indigo-600 hover:bg-indigo-700 text-white font-bold rounded-xl text-sm transition shadow-lg shadow-indigo-600/30 flex items-center gap-2">
                <span>Configure Trusted Contacts</span>
                <i class="fa-solid fa-arrow-right text-xs"></i>
              </a>
              <a href="digital-estate-planning.html" class="px-6 py-3.5 border border-indigo-600 text-indigo-600 dark:text-indigo-400 hover:bg-indigo-50 dark:hover:bg-indigo-950/40 font-bold rounded-xl text-sm transition flex items-center gap-2">
                <i class="fa-solid fa-file-signature"></i> Create Your Digital Will
              </a>
            </div>

          </div>

        </div>

      </div>
    </section>

    <!-- SECTION 5: DEDICATED "SECURITY & PRIVACY" SECTION -->
    <section class="py-20 lg:py-28 bg-gray-900 text-white relative overflow-hidden" id="security-privacy">
      <!-- Glow ambient -->
      <div class="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] bg-indigo-600/10 rounded-full blur-3xl pointer-events-none"></div>

      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        
        <div class="text-center max-w-3xl mx-auto mb-16 space-y-4">
          <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-indigo-500/20 text-indigo-300 text-xs font-bold border border-indigo-500/30">
            <i class="fa-solid fa-lock"></i> Dedicated Solution 04
          </div>
          <h2 class="font-heading text-3xl sm:text-4xl lg:text-5xl font-bold tracking-tight text-white">
            Security & Privacy Architecture
          </h2>
          <p class="text-gray-300 text-base sm:text-lg">
            Built with uncompromising cryptographic foundations. Even in the event of a government subpoena or internal rogue operator, your data remains mathematically indecipherable without your keys.
          </p>
        </div>

        <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6 text-left">
          
          <div class="bg-gray-800/60 rounded-2xl p-6 border border-gray-700/60 space-y-3">
            <div class="w-12 h-12 rounded-xl bg-indigo-500/20 text-indigo-400 flex items-center justify-center text-xl font-bold">
              <i class="fa-solid fa-key"></i>
            </div>
            <h4 class="font-bold text-lg text-white">AES-256-GCM Encryption</h4>
            <p class="text-xs text-gray-400 leading-relaxed">
              Authenticated military-grade symmetric encryption protecting every password, file attachment, and will document.
            </p>
          </div>

          <div class="bg-gray-800/60 rounded-2xl p-6 border border-gray-700/60 space-y-3">
            <div class="w-12 h-12 rounded-xl bg-indigo-500/20 text-indigo-400 flex items-center justify-center text-xl font-bold">
              <i class="fa-solid fa-eye-slash"></i>
            </div>
            <h4 class="font-bold text-lg text-white">Zero-Knowledge Proof</h4>
            <p class="text-xs text-gray-400 leading-relaxed">
              Keys are generated client-side with PBKDF2/Argon2id. LegacyVault employees cannot decrypt or view your data under any circumstance.
            </p>
          </div>

          <div class="bg-gray-800/60 rounded-2xl p-6 border border-gray-700/60 space-y-3">
            <div class="w-12 h-12 rounded-xl bg-indigo-500/20 text-indigo-400 flex items-center justify-center text-xl font-bold">
              <i class="fa-solid fa-puzzle-piece"></i>
            </div>
            <h4 class="font-bold text-lg text-white">Shamir's Secret Sharing</h4>
            <p class="text-xs text-gray-400 leading-relaxed">
              Master legacy decryption keys are split into cryptographic shards, requiring quorum agreement among your trusted contacts before assembly.
            </p>
          </div>

          <div class="bg-gray-800/60 rounded-2xl p-6 border border-gray-700/60 space-y-3">
            <div class="w-12 h-12 rounded-xl bg-indigo-500/20 text-indigo-400 flex items-center justify-center text-xl font-bold">
              <i class="fa-solid fa-fingerprint"></i>
            </div>
            <h4 class="font-bold text-lg text-white">FIDO2 & WebAuthn</h4>
            <p class="text-xs text-gray-400 leading-relaxed">
              Hardware key support (YubiKey) and biometric passkeys (TouchID, Windows Hello, FaceID) to eliminate phishing vulnerabilities.
            </p>
          </div>

        </div>

        <div class="mt-12 text-center">
          <a href="security-privacy.html" class="inline-flex items-center gap-2 px-8 py-3.5 bg-white text-gray-900 hover:bg-gray-100 font-bold rounded-xl text-sm transition shadow-lg">
            <i class="fa-solid fa-shield-halved text-indigo-600"></i> Read Complete Security & Privacy Whitepaper
          </a>
        </div>

      </div>
    </section>

    <!-- SECTION 6: DEDICATED "RESOURCES / DIGITAL LEGACY GUIDE" SECTION -->
    <section class="py-20 lg:py-28 bg-white dark:bg-gray-900" id="resources-guide">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        <div class="text-center max-w-3xl mx-auto mb-16 space-y-4">
          <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-indigo-100 dark:bg-indigo-900/50 text-indigo-700 dark:text-indigo-300 text-xs font-bold">
            <i class="fa-solid fa-book-open"></i> Dedicated Solution 05
          </div>
          <h2 class="font-heading text-3xl sm:text-4xl lg:text-5xl font-bold tracking-tight text-gray-900 dark:text-white">
            Resources & Digital Legacy Guide
          </h2>
          <p class="text-gray-600 dark:text-gray-400 text-base sm:text-lg">
            Practical, attorney-reviewed guides, checklists, and templates to help you make informed decisions about your online assets and estate administration.
          </p>
        </div>

        <div class="grid md:grid-cols-3 gap-8">
          
          <div class="bg-gray-50 dark:bg-gray-800/40 rounded-2xl p-6 border border-gray-200 dark:border-gray-800 space-y-4 flex flex-col justify-between">
            <div class="space-y-3">
              <span class="text-xs font-bold uppercase tracking-wider text-indigo-600 dark:text-indigo-400">Comprehensive Handbook</span>
              <h3 class="font-bold text-xl text-gray-900 dark:text-white">The 2026 Digital Estate Guide</h3>
              <p class="text-sm text-gray-600 dark:text-gray-400 leading-relaxed">
                A 35-page complete breakdown on taking inventory of digital accounts, handling crypto inheritance, and drafting legal fiduciary clauses.
              </p>
            </div>
            <!-- CTA Button -->
            <a href="resources-guide.html" class="inline-flex items-center gap-2 text-sm font-bold text-indigo-600 dark:text-indigo-400 hover:text-indigo-700 pt-3">
              <span>Explore Digital Legacy Planning</span>
              <i class="fa-solid fa-arrow-right text-xs"></i>
            </a>
          </div>

          <div class="bg-gray-50 dark:bg-gray-800/40 rounded-2xl p-6 border border-gray-200 dark:border-gray-800 space-y-4 flex flex-col justify-between">
            <div class="space-y-3">
              <span class="text-xs font-bold uppercase tracking-wider text-indigo-600 dark:text-indigo-400">Downloadable Worksheet</span>
              <h3 class="font-bold text-xl text-gray-900 dark:text-white">Digital Asset Inventory Checklist</h3>
              <p class="text-sm text-gray-600 dark:text-gray-400 leading-relaxed">
                Printable and spreadsheet worksheets to organize financial accounts, subscription services, domain holdings, and cloud archives.
              </p>
            </div>
            <!-- CTA Button -->
            <a href="resources-guide.html#checklist" class="inline-flex items-center gap-2 text-sm font-bold text-indigo-600 dark:text-indigo-400 hover:text-indigo-700 pt-3">
              <span>Download Free Checklist</span>
              <i class="fa-solid fa-download text-xs"></i>
            </a>
          </div>

          <div class="bg-gray-50 dark:bg-gray-800/40 rounded-2xl p-6 border border-gray-200 dark:border-gray-800 space-y-4 flex flex-col justify-between">
            <div class="space-y-3">
              <span class="text-xs font-bold uppercase tracking-wider text-indigo-600 dark:text-indigo-400">Legal Reference</span>
              <h3 class="font-bold text-xl text-gray-900 dark:text-white">RUFADAA State-by-State Overview</h3>
              <p class="text-sm text-gray-600 dark:text-gray-400 leading-relaxed">
                Understand how the Revised Uniform Fiduciary Access to Digital Assets Act applies in your state and what terms of service trump wills.
              </p>
            </div>
            <!-- CTA Button -->
            <a href="resources-guide.html#legal" class="inline-flex items-center gap-2 text-sm font-bold text-indigo-600 dark:text-indigo-400 hover:text-indigo-700 pt-3">
              <span>Read Legal Breakdown</span>
              <i class="fa-solid fa-scale-balanced text-xs"></i>
            </a>
          </div>

        </div>

      </div>
    </section>

    <!-- SECTION 7: PROMINENT CLOSING CTA SECTION (WITH ALL 3 REQUIRED BUTTONS) -->
    <section class="py-20 lg:py-28 bg-gradient-to-tr from-indigo-700 via-indigo-600 to-blue-600 text-white relative overflow-hidden">
      <!-- Decorative circles -->
      <div class="absolute -top-24 -right-24 w-96 h-96 rounded-full bg-white/10 blur-3xl pointer-events-none"></div>
      <div class="absolute -bottom-24 -left-24 w-96 h-96 rounded-full bg-black/20 blur-3xl pointer-events-none"></div>

      <div class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10 text-center space-y-8">
        
        <span class="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-white/15 text-indigo-100 text-xs font-bold uppercase tracking-wider border border-white/20">
          <i class="fa-solid fa-shield-halved"></i> Peace of Mind in Under 10 Minutes
        </span>

        <h2 class="font-heading text-3xl sm:text-4xl lg:text-5xl font-extrabold tracking-tight text-white max-w-3xl mx-auto leading-tight">
          Never Leave Your Loved Ones Locked Out of Your Digital Life
        </h2>

        <p class="text-indigo-100 text-lg sm:text-xl max-w-2xl mx-auto leading-relaxed">
          Create your digital estate plan today. It takes just minutes to catalog your credentials and designate your trusted legacy contacts.
        </p>

        <!-- EXACT REQUIRED CTA BUTTONS -->
        <div class="flex flex-col sm:flex-row flex-wrap justify-center items-center gap-4 pt-4">
          <!-- CTA 1: Create Your Digital Will -->
          <a href="digital-estate-planning.html" class="w-full sm:w-auto px-6 py-3.5 bg-white text-indigo-700 hover:bg-gray-100 font-extrabold rounded-xl transition shadow-2xl text-base min-h-[50px] inline-flex items-center justify-center gap-2">
            <i class="fa-solid fa-file-signature text-indigo-600"></i>
            <span>Create Your Digital Will</span>
          </a>

          <!-- CTA 2: Get Started -->
          <a href="signup.html" class="w-full sm:w-auto px-6 py-3.5 bg-gray-950 hover:bg-black text-white font-bold rounded-xl transition shadow-xl text-base min-h-[50px] inline-flex items-center justify-center gap-2">
            <span>Get Started</span>
            <i class="fa-solid fa-arrow-right text-xs"></i>
          </a>

          <!-- CTA 3: Explore Digital Legacy Planning -->
          <a href="resources-guide.html" class="w-full sm:w-auto px-6 py-3.5 bg-indigo-500/30 hover:bg-indigo-500/40 text-white border-2 border-white/40 rounded-xl font-bold transition text-base min-h-[50px] inline-flex items-center justify-center gap-2">
            <i class="fa-solid fa-compass"></i>
            <span>Explore Digital Legacy Planning</span>
          </a>
        </div>

        <p class="text-xs text-indigo-200 pt-4 flex items-center justify-center gap-2">
          <i class="fa-solid fa-lock text-xs"></i> 256-bit End-to-End Encrypted &bull; No credit card required for standard account
        </p>

      </div>
    </section>
"""

# -------------------------------------------------------------
# 2. DEDICATED PAGE: DIGITAL ESTATE PLANNING
# -------------------------------------------------------------
digital_estate_content = """
    <!-- Page Hero -->
    <section class="relative py-16 lg:py-24 bg-gradient-to-b from-indigo-50/60 to-white dark:from-gray-950 dark:to-gray-900 border-b border-gray-200 dark:border-gray-800 overflow-hidden">
      <!-- Background Image: Bright, Crisp & High-Impact -->
      <div class="absolute inset-0 z-0 overflow-hidden pointer-events-none">
        <img src="images/hero-planning.jpg" alt="Digital Estate Planning Architecture" class="w-full h-full object-cover object-center opacity-95 dark:opacity-90 brightness-110 contrast-105 saturate-110 scale-105 transform">
        <div class="absolute inset-0 bg-gradient-to-b from-white/30 via-transparent to-white dark:from-gray-950/40 dark:via-transparent dark:to-gray-950"></div>
        <div class="absolute inset-0 opacity-15 dark:opacity-10 bg-[radial-gradient(#4f46e5_1px,transparent_1px)] [background-size:24px_24px]"></div>
      </div>
      <div class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <div class="text-center max-w-4xl mx-auto space-y-6 bg-white/85 dark:bg-gray-900/85 backdrop-blur-md p-8 sm:p-12 rounded-3xl border border-white/60 dark:border-gray-800 shadow-2xl">
        <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-indigo-100 dark:bg-indigo-900/40 text-indigo-700 dark:text-indigo-300 text-xs font-bold">
          <i class="fa-solid fa-file-signature"></i> Dedicated Page
        </div>
        <h1 class="font-heading text-4xl sm:text-5xl lg:text-6xl font-extrabold text-gray-900 dark:text-white tracking-tight">
          Digital Estate Planning
        </h1>
        <p class="text-lg sm:text-xl text-gray-600 dark:text-gray-300 leading-relaxed">
          Catalog, safeguard, and legally direct how your cryptocurrency, web properties, intellectual property, cloud drives, and social profiles will be managed or distributed.
        </p>
        <div class="flex flex-wrap justify-center gap-4 pt-2">
          <!-- Required CTA -->
          <a href="signup.html" class="px-6 py-3.5 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl font-bold text-base min-h-[50px] inline-flex items-center justify-center gap-2 transition shadow-lg shadow-indigo-600/30">
            <i class="fa-solid fa-file-signature"></i> Create Your Digital Will
          </a>
          <!-- Required CTA -->
          <a href="signup.html" class="px-6 py-3.5 bg-gray-900 dark:bg-white text-white dark:text-gray-900 font-bold rounded-xl text-sm transition">
            Get Started
          </a>
          <!-- Required CTA -->
          <a href="resources-guide.html" class="px-6 py-3.5 border border-gray-300 dark:border-gray-700 text-gray-700 dark:text-gray-300 hover:border-indigo-600 font-semibold rounded-xl text-sm transition flex items-center gap-2">
            <i class="fa-solid fa-compass text-indigo-600"></i> Explore Digital Legacy Planning
          </a>
        </div>
      </div>
    </div>
    </section>

    <!-- Main Content -->
    <section class="py-16 lg:py-24 bg-white dark:bg-gray-900">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-16">
        
        <div class="grid lg:grid-cols-3 gap-8">
          <div class="p-8 rounded-2xl bg-gray-50 dark:bg-gray-800/40 border border-gray-200 dark:border-gray-800 space-y-4">
            <div class="w-12 h-12 rounded-xl bg-indigo-600 text-white flex items-center justify-center text-xl font-bold">
              <i class="fa-solid fa-wallet"></i>
            </div>
            <h3 class="font-bold text-xl text-gray-900 dark:text-white">Cryptocurrency & NFTs</h3>
            <p class="text-sm text-gray-600 dark:text-gray-400 leading-relaxed">
              Store BIP39 seed phrases, hardware wallet PINs, and multi-sig instructions in separate encrypted shards so assets pass smoothly to named beneficiaries without relying on public registries.
            </p>
          </div>

          <div class="p-8 rounded-2xl bg-gray-50 dark:bg-gray-800/40 border border-gray-200 dark:border-gray-800 space-y-4">
            <div class="w-12 h-12 rounded-xl bg-indigo-600 text-white flex items-center justify-center text-xl font-bold">
              <i class="fa-solid fa-cloud-arrow-down"></i>
            </div>
            <h3 class="font-bold text-xl text-gray-900 dark:text-white">Cloud Archives & Photos</h3>
            <p class="text-sm text-gray-600 dark:text-gray-400 leading-relaxed">
              Designate who inherits family photography libraries, home videos, creative manuscripts, and genealogical databases before cloud providers purge inactive accounts.
            </p>
          </div>

          <div class="p-8 rounded-2xl bg-gray-50 dark:bg-gray-800/40 border border-gray-200 dark:border-gray-800 space-y-4">
            <div class="w-12 h-12 rounded-xl bg-indigo-600 text-white flex items-center justify-center text-xl font-bold">
              <i class="fa-solid fa-briefcase"></i>
            </div>
            <h3 class="font-bold text-xl text-gray-900 dark:text-white">Digital Business Continuity</h3>
            <p class="text-sm text-gray-600 dark:text-gray-400 leading-relaxed">
              Provide transition instructions for e-commerce stores, affiliate revenue streams, domain name portfolios, SaaS subscriptions, and server hosting access for your business partners.
            </p>
          </div>
        </div>

        <!-- Digital Will Builder Flow -->
        <div class="bg-gray-50 dark:bg-gray-950 p-8 sm:p-12 rounded-3xl border border-gray-200 dark:border-gray-800 space-y-8">
          <div class="max-w-2xl">
            <span class="text-xs font-bold text-indigo-600 dark:text-indigo-400 uppercase tracking-wider">Step-by-Step Blueprint</span>
            <h2 class="font-heading text-3xl font-bold text-gray-900 dark:text-white mt-1">How Your Digital Will Works</h2>
            <p class="text-sm text-gray-600 dark:text-gray-400 mt-2">
              Our platform walks you through building an enforceable digital asset codicil that integrates with your estate plan.
            </p>
          </div>

          <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
            <div class="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-2">
              <span class="text-xs font-bold text-indigo-600 dark:text-indigo-400">Step 1</span>
              <h4 class="font-bold text-base text-gray-900 dark:text-white">Discover & Catalog</h4>
              <p class="text-xs text-gray-500 dark:text-gray-400 leading-relaxed">Connect or manually inventory all digital accounts, financial hubs, and digital property.</p>
            </div>

            <div class="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-2">
              <span class="text-xs font-bold text-indigo-600 dark:text-indigo-400">Step 2</span>
              <h4 class="font-bold text-base text-gray-900 dark:text-white">Assign Directives</h4>
              <p class="text-xs text-gray-500 dark:text-gray-400 leading-relaxed">Specify exact actions: Transfer, Memorialize, Download, or Permanently Erase.</p>
            </div>

            <div class="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-2">
              <span class="text-xs font-bold text-indigo-600 dark:text-indigo-400">Step 3</span>
              <h4 class="font-bold text-base text-gray-900 dark:text-white">Authorize Contacts</h4>
              <p class="text-xs text-gray-500 dark:text-gray-400 leading-relaxed">Select who receives what. Set multi-contact verification consensus requirements.</p>
            </div>

            <div class="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-2">
              <span class="text-xs font-bold text-indigo-600 dark:text-indigo-400">Step 4</span>
              <h4 class="font-bold text-base text-gray-900 dark:text-white">Export RUFADAA Will</h4>
              <p class="text-xs text-gray-500 dark:text-gray-400 leading-relaxed">Download legally framed fiduciary language to attach to your primary legal will.</p>
            </div>
          </div>

          <div class="pt-4 flex justify-center">
            <a href="signup.html" class="px-6 py-3.5 bg-indigo-600 hover:bg-indigo-700 text-white font-bold rounded-xl shadow-lg shadow-indigo-600/30 text-base min-h-[50px] inline-flex items-center justify-center gap-2">
              <i class="fa-solid fa-file-signature"></i> Create Your Digital Will Now
            </a>
          </div>
        </div>

      </div>
    </section>

    <!-- SECTION 1: ASSET INVENTORY & VALUATION (WITH IMAGE) -->
    <section class="py-20 bg-gray-50 dark:bg-gray-950 border-t border-b border-gray-200 dark:border-gray-800">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        <div class="grid lg:grid-cols-12 gap-12 lg:gap-16 items-center">
          
          <!-- Image Column (5 cols) -->
          <div class="lg:col-span-5 relative group">
            <div class="relative rounded-3xl overflow-hidden shadow-2xl border border-gray-200/80 dark:border-gray-800 bg-gray-900">
              <img src="images/planning-asset-inventory.jpg" alt="Digital Asset Inventory Analytics Dashboard" class="w-full h-[420px] object-cover group-hover:scale-105 transition-transform duration-700">
              <div class="absolute inset-0 bg-gradient-to-t from-gray-950/90 via-gray-950/30 to-transparent"></div>
              
              <!-- Floating Live Ledger Badge -->
              <div class="absolute bottom-6 left-6 right-6 p-4 rounded-2xl bg-white/95 dark:bg-gray-900/95 backdrop-blur-md border border-gray-200/80 dark:border-gray-700/80 shadow-xl space-y-2">
                <div class="flex items-center justify-between text-xs">
                  <span class="font-bold text-gray-900 dark:text-white flex items-center gap-2">
                    <span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
                    Live Digital Asset Ledger
                  </span>
                  <span class="px-2 py-0.5 rounded bg-emerald-100 dark:bg-emerald-950/60 text-emerald-700 dark:text-emerald-400 font-bold text-[10px]">Real-Time Sync</span>
                </div>
                <div class="flex items-baseline justify-between pt-1">
                  <div>
                    <p class="text-[11px] text-gray-500 dark:text-gray-400">Total Cataloged Wealth</p>
                    <p class="text-lg font-extrabold text-indigo-600 dark:text-indigo-400 font-heading">$2,485,320.00</p>
                  </div>
                  <div class="text-right">
                    <p class="text-[11px] text-gray-500 dark:text-gray-400">Secured Endpoints</p>
                    <p class="text-xs font-bold text-gray-900 dark:text-white">48 Accounts & Wallets</p>
                  </div>
                </div>
              </div>
            </div>
            <!-- Decorative Glow -->
            <div class="absolute -bottom-6 -right-6 w-48 h-48 bg-indigo-500/10 rounded-full blur-2xl pointer-events-none"></div>
          </div>

          <!-- Content Column (7 cols) -->
          <div class="lg:col-span-7 space-y-6">
            <div class="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-indigo-100 dark:bg-indigo-900/40 text-indigo-700 dark:text-indigo-300 text-xs font-bold">
              <i class="fa-solid fa-chart-pie"></i> Section 01 • Portfolio Intelligence
            </div>
            <h2 class="font-heading text-3xl sm:text-4xl font-extrabold text-gray-900 dark:text-white tracking-tight">
              Real-Time Digital Asset Discovery & Unified Valuation
            </h2>
            <p class="text-base text-gray-600 dark:text-gray-300 leading-relaxed">
              Unlike traditional estates consisting only of physical real estate and paper bank deeds, your digital estate spans hardware wallets, cloud subscriptions, domain portfolios, and recurring royalties. Our intelligent discovery engine catalogs every digital asset without requiring plain-text passwords.
            </p>

            <div class="grid sm:grid-cols-2 gap-4 pt-2">
              <div class="p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-1.5 shadow-sm">
                <div class="flex items-center gap-2 text-indigo-600 dark:text-indigo-400 font-bold text-sm">
                  <i class="fa-solid fa-coins"></i>
                  <h4>Crypto & DeFi Protocols</h4>
                </div>
                <p class="text-xs text-gray-500 dark:text-gray-400">Track cold storage balances, staking validators, and liquidity pools across 25+ blockchains.</p>
              </div>

              <div class="p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-1.5 shadow-sm">
                <div class="flex items-center gap-2 text-indigo-600 dark:text-indigo-400 font-bold text-sm">
                  <i class="fa-solid fa-globe"></i>
                  <h4>Web Properties & Domains</h4>
                </div>
                <p class="text-xs text-gray-500 dark:text-gray-400">Auto-inventory DNS registrars, SaaS licenses, ad revenue pipelines, and intellectual property.</p>
              </div>

              <div class="p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-1.5 shadow-sm">
                <div class="flex items-center gap-2 text-indigo-600 dark:text-indigo-400 font-bold text-sm">
                  <i class="fa-solid fa-calculator"></i>
                  <h4>Automated Tax Basis Log</h4>
                </div>
                <p class="text-xs text-gray-500 dark:text-gray-400">Calculate stepped-up basis logs to prevent punitive capital gains taxes for heirs.</p>
              </div>

              <div class="p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-1.5 shadow-sm">
                <div class="flex items-center gap-2 text-indigo-600 dark:text-indigo-400 font-bold text-sm">
                  <i class="fa-solid fa-lock"></i>
                  <h4>Zero-Knowledge Sharding</h4>
                </div>
                <p class="text-xs text-gray-500 dark:text-gray-400">Credentials and seed phrases are split using Shamir's Secret Sharing (SLIP-0039).</p>
              </div>
            </div>

            <div class="pt-2">
              <a href="signup.html" class="inline-flex items-center gap-2 text-sm font-bold text-indigo-600 dark:text-indigo-400 hover:text-indigo-700 dark:hover:text-indigo-300">
                <span>Explore Asset Inventory Demo</span>
                <i class="fa-solid fa-arrow-right text-xs"></i>
              </a>
            </div>
          </div>

        </div>

      </div>
    </section>

    <!-- SECTION 2: LEGAL FIDUCIARY & RUFADAA COMPLIANCE (WITH IMAGE) -->
    <section class="py-20 bg-white dark:bg-gray-900">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        <div class="grid lg:grid-cols-12 gap-12 lg:gap-16 items-center">
          
          <!-- Content Column (7 cols) -->
          <div class="lg:col-span-7 space-y-6 order-2 lg:order-1">
            <div class="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-emerald-100 dark:bg-emerald-950/60 text-emerald-700 dark:text-emerald-300 text-xs font-bold border border-emerald-200 dark:border-emerald-800/60">
              <i class="fa-solid fa-scale-balanced"></i> Section 02 • Legal Architecture
            </div>
            <h2 class="font-heading text-3xl sm:text-4xl font-extrabold text-gray-900 dark:text-white tracking-tight">
              Court-Admissible RUFADAA Compliance & Fiduciary Authority
            </h2>
            <p class="text-base text-gray-600 dark:text-gray-300 leading-relaxed">
              Standard wills written before 2020 are systematically rejected by major tech corporations due to federal privacy statutes like the Stored Communications Act (SCA) and Computer Fraud and Abuse Act (CFAA). LegacyVault generates certified digital will codicils that explicitly grant statutory authority under the Revised Uniform Fiduciary Access to Digital Assets Act (RUFADAA).
            </p>

            <div class="space-y-3.5">
              <div class="flex items-start gap-3.5 p-3.5 rounded-xl bg-gray-50 dark:bg-gray-800/40 border border-gray-100 dark:border-gray-800">
                <div class="w-8 h-8 rounded-lg bg-indigo-600 text-white flex items-center justify-center font-bold text-xs flex-shrink-0 mt-0.5">
                  <i class="fa-solid fa-file-contract"></i>
                </div>
                <div>
                  <h4 class="font-bold text-sm text-gray-900 dark:text-white">State-by-State Statutory Language</h4>
                  <p class="text-xs text-gray-500 dark:text-gray-400 mt-0.5">Custom legal clauses tailored to all 50 US states, UK Digital Succession regulations, and EU GDPR Article 82 compliance.</p>
                </div>
              </div>

              <div class="flex items-start gap-3.5 p-3.5 rounded-xl bg-gray-50 dark:bg-gray-800/40 border border-gray-100 dark:border-gray-800">
                <div class="w-8 h-8 rounded-lg bg-indigo-600 text-white flex items-center justify-center font-bold text-xs flex-shrink-0 mt-0.5">
                  <i class="fa-solid fa-signature"></i>
                </div>
                <div>
                  <h4 class="font-bold text-sm text-gray-900 dark:text-white">RFC 3161 Cryptographic Timestamping</h4>
                  <p class="text-xs text-gray-500 dark:text-gray-400 mt-0.5">Every amendment or directive update receives an immutable cryptographic timestamp provable before any probate magistrate.</p>
                </div>
              </div>

              <div class="flex items-start gap-3.5 p-3.5 rounded-xl bg-gray-50 dark:bg-gray-800/40 border border-gray-100 dark:border-gray-800">
                <div class="w-8 h-8 rounded-lg bg-indigo-600 text-white flex items-center justify-center font-bold text-xs flex-shrink-0 mt-0.5">
                  <i class="fa-solid fa-user-shield"></i>
                </div>
                <div>
                  <h4 class="font-bold text-sm text-gray-900 dark:text-white">Designated Digital Executor Distinction</h4>
                  <p class="text-xs text-gray-500 dark:text-gray-400 mt-0.5">Separate your tech-savvy digital executor from your primary financial executor to streamline technical retrieval.</p>
                </div>
              </div>
            </div>

            <!-- Legal Notice Callout Box -->
            <div class="p-4 rounded-xl bg-amber-50 dark:bg-amber-950/30 border border-amber-200 dark:border-amber-800/50 flex items-center gap-3 text-xs text-amber-800 dark:text-amber-300">
              <i class="fa-solid fa-triangle-exclamation text-base flex-shrink-0"></i>
              <span>Over 89% of traditional estate wills fail to grant lawful access to cloud accounts. LegacyVault cures this legal loophole immediately.</span>
            </div>
          </div>

          <!-- Image Column (5 cols) -->
          <div class="lg:col-span-5 relative group order-1 lg:order-2">
            <div class="relative rounded-3xl overflow-hidden shadow-2xl border border-gray-200/80 dark:border-gray-800 bg-gray-900">
              <img src="images/planning-legal-fiduciary.jpg" alt="RUFADAA Fiduciary Legal Compliance" class="w-full h-[420px] object-cover group-hover:scale-105 transition-transform duration-700">
              <div class="absolute inset-0 bg-gradient-to-t from-gray-950/90 via-gray-950/30 to-transparent"></div>
              
              <!-- Floating Certified Badge -->
              <div class="absolute bottom-6 left-6 right-6 p-4 rounded-2xl bg-white/95 dark:bg-gray-900/95 backdrop-blur-md border border-gray-200/80 dark:border-gray-700/80 shadow-xl space-y-2">
                <div class="flex items-center gap-3">
                  <div class="w-10 h-10 rounded-xl bg-indigo-600 text-white flex items-center justify-center font-bold text-base shadow-md">
                    <i class="fa-solid fa-certificate"></i>
                  </div>
                  <div>
                    <h4 class="font-bold text-sm text-gray-900 dark:text-white">RUFADAA Statutory Compliance</h4>
                    <p class="text-[11px] text-gray-500">Court-Admissible Fiduciary Language</p>
                  </div>
                </div>
                <div class="pt-2 border-t border-gray-200 dark:border-gray-800 flex items-center justify-between text-[11px] text-gray-600 dark:text-gray-400">
                  <span class="flex items-center gap-1.5"><i class="fa-solid fa-check text-emerald-500"></i> Probate Validated</span>
                  <span class="flex items-center gap-1.5"><i class="fa-solid fa-check text-emerald-500"></i> Attorney Endorsed</span>
                </div>
              </div>
            </div>
            <!-- Decorative Glow -->
            <div class="absolute -top-6 -left-6 w-48 h-48 bg-indigo-500/10 rounded-full blur-2xl pointer-events-none"></div>
          </div>

        </div>

      </div>
    </section>

    <!-- SECTION 3: FAMILY LEGACY & GENERATIONAL MEMORIALIZATION (WITH IMAGE) -->
    <section class="py-20 bg-gray-50 dark:bg-gray-950 border-t border-gray-200 dark:border-gray-800">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-16">
        
        <div class="grid lg:grid-cols-12 gap-12 lg:gap-16 items-center">
          
          <!-- Image Column (5 cols) -->
          <div class="lg:col-span-5 relative group">
            <div class="relative rounded-3xl overflow-hidden shadow-2xl border border-gray-200/80 dark:border-gray-800 bg-gray-900">
              <img src="images/planning-family-legacy.jpg" alt="Generational Family Legacy & Memorialization" class="w-full h-[440px] object-cover group-hover:scale-105 transition-transform duration-700">
              <div class="absolute inset-0 bg-gradient-to-t from-gray-950/90 via-gray-950/30 to-transparent"></div>
              
              <!-- Floating Memory Capsule Badge -->
              <div class="absolute bottom-6 left-6 right-6 p-4 rounded-2xl bg-white/95 dark:bg-gray-900/95 backdrop-blur-md border border-gray-200/80 dark:border-gray-700/80 shadow-xl space-y-2">
                <div class="flex items-center justify-between">
                  <span class="text-xs font-bold text-gray-900 dark:text-white flex items-center gap-2">
                    <i class="fa-solid fa-heart text-rose-500"></i>
                    Encrypted Family Capsule
                  </span>
                  <span class="text-[10px] font-semibold px-2 py-0.5 rounded bg-indigo-100 dark:bg-indigo-950 text-indigo-600 dark:text-indigo-400">Milestone Timed</span>
                </div>
                <p class="text-[11px] text-gray-500 dark:text-gray-400">
                  "To my daughter on her wedding day — family recordings & recipes."
                </p>
                <div class="flex items-center gap-2 text-[10px] text-emerald-600 dark:text-emerald-400 font-semibold pt-1">
                  <i class="fa-solid fa-lock"></i> AES-256 Time-Locked Until Milestone Date
                </div>
              </div>
            </div>
            <!-- Decorative Glow -->
            <div class="absolute -bottom-6 -right-6 w-48 h-48 bg-rose-500/10 rounded-full blur-2xl pointer-events-none"></div>
          </div>

          <!-- Content Column (7 cols) -->
          <div class="lg:col-span-7 space-y-6">
            <div class="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-rose-100 dark:bg-rose-950/60 text-rose-700 dark:text-rose-300 text-xs font-bold border border-rose-200 dark:border-rose-800/60">
              <i class="fa-solid fa-envelope-open-text"></i> Section 03 • Generational Heritage
            </div>
            <h2 class="font-heading text-3xl sm:text-4xl font-extrabold text-gray-900 dark:text-white tracking-tight">
              Preserve What Truly Matters: Memories, Letters & Heirlooms
            </h2>
            <p class="text-base text-gray-600 dark:text-gray-300 leading-relaxed">
              True estate planning transcends bank balances and passwords. It is about gifting your voice, moral legacy, life lessons, and unexpressed love to the generations that follow. LegacyVault provides encrypted time-capsule storage for confidential letters, 4K video messages, and irreplaceable family photo albums.
            </p>

            <div class="grid sm:grid-cols-3 gap-4 pt-2">
              <div class="p-4 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-2 text-center sm:text-left">
                <div class="w-10 h-10 rounded-xl bg-indigo-100 dark:bg-indigo-900/40 text-indigo-600 dark:text-indigo-400 flex items-center justify-center font-bold text-base mx-auto sm:mx-0">
                  <i class="fa-solid fa-video"></i>
                </div>
                <h4 class="font-bold text-sm text-gray-900 dark:text-white">Video Capsules</h4>
                <p class="text-[11px] text-gray-500 dark:text-gray-400">Record high-definition video messages delivered to specific loved ones on future birthdays or graduations.</p>
              </div>

              <div class="p-4 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-2 text-center sm:text-left">
                <div class="w-10 h-10 rounded-xl bg-indigo-100 dark:bg-indigo-900/40 text-indigo-600 dark:text-indigo-400 flex items-center justify-center font-bold text-base mx-auto sm:mx-0">
                  <i class="fa-solid fa-images"></i>
                </div>
                <h4 class="font-bold text-sm text-gray-900 dark:text-white">Photo Archives</h4>
                <p class="text-[11px] text-gray-500 dark:text-gray-400">Consolidate decentralized iCloud, Google Photos, and hard drives into an enduring family heritage gallery.</p>
              </div>

              <div class="p-4 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-2 text-center sm:text-left">
                <div class="w-10 h-10 rounded-xl bg-indigo-100 dark:bg-indigo-900/40 text-indigo-600 dark:text-indigo-400 flex items-center justify-center font-bold text-base mx-auto sm:mx-0">
                  <i class="fa-solid fa-user-clock"></i>
                </div>
                <h4 class="font-bold text-sm text-gray-900 dark:text-white">Social Directives</h4>
                <p class="text-[11px] text-gray-500 dark:text-gray-400">Instruct executors to memorialize, download archives from, or permanently erase social accounts.</p>
              </div>
            </div>

            <div class="pt-2 flex flex-wrap gap-4 items-center">
              <a href="signup.html" class="px-6 py-3 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl text-sm font-bold shadow-md shadow-indigo-600/25 transition flex items-center gap-2">
                <span>Start Personal Legacy Vault</span>
                <i class="fa-solid fa-arrow-right text-xs"></i>
              </a>
              <a href="trusted-contacts.html" class="px-5 py-3 border border-gray-300 dark:border-gray-700 text-gray-700 dark:text-gray-300 hover:border-indigo-600 rounded-xl text-sm font-semibold transition">
                Configure Trusted Contacts
              </a>
            </div>
          </div>

        </div>

      </div>
    </section>

"""

# -------------------------------------------------------------
# 3. DEDICATED PAGE: PASSWORD & ACCOUNT MANAGEMENT
# -------------------------------------------------------------
password_content = """
    <!-- Page Hero -->
    <section class="relative py-16 lg:py-24 bg-gradient-to-b from-indigo-50/60 to-white dark:from-gray-950 dark:to-gray-900 border-b border-gray-200 dark:border-gray-800 overflow-hidden">
      <!-- Background Image: Bright, Crisp & High-Impact -->
      <div class="absolute inset-0 z-0 overflow-hidden pointer-events-none">
        <img src="images/hero-security.jpg" alt="Password Vault Security Architecture" class="w-full h-full object-cover object-center opacity-90 dark:opacity-85 brightness-115 contrast-105 saturate-110 scale-105 transform">
        <div class="absolute inset-0 bg-gradient-to-b from-white/30 via-transparent to-white dark:from-gray-950/40 dark:via-transparent dark:to-gray-950"></div>
        <div class="absolute inset-0 opacity-15 dark:opacity-10 bg-[radial-gradient(#4f46e5_1px,transparent_1px)] [background-size:24px_24px]"></div>
      </div>
      <div class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <div class="text-center max-w-4xl mx-auto space-y-6 bg-white/85 dark:bg-gray-900/85 backdrop-blur-md p-8 sm:p-12 rounded-3xl border border-white/60 dark:border-gray-800 shadow-2xl">
        <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-indigo-100 dark:bg-indigo-900/40 text-indigo-700 dark:text-indigo-300 text-xs font-bold">
          <i class="fa-solid fa-key"></i> Dedicated Page
        </div>
        <h1 class="font-heading text-4xl sm:text-5xl lg:text-6xl font-extrabold text-gray-900 dark:text-white tracking-tight">
          Password & Account Management
        </h1>
        <p class="text-lg sm:text-xl text-gray-600 dark:text-gray-300 leading-relaxed">
          Next-generation credential vault with built-in legacy inheritance protocols. Never leave critical subscriptions, banking logins, or 2FA authenticators inaccessible.
        </p>
        <div class="flex flex-wrap justify-center gap-4 pt-2">
          <!-- Required CTA -->
          <a href="signup.html" class="px-6 py-3.5 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl font-bold text-base min-h-[50px] inline-flex items-center justify-center gap-2 transition shadow-lg shadow-indigo-600/30">
            Get Started
          </a>
          <!-- Required CTA -->
          <a href="digital-estate-planning.html" class="px-6 py-3.5 border border-indigo-600 text-indigo-600 dark:text-indigo-400 hover:bg-indigo-50 font-bold rounded-xl text-sm transition flex items-center gap-2">
            <i class="fa-solid fa-file-signature"></i> Create Your Digital Will
          </a>
          <!-- Required CTA -->
          <a href="resources-guide.html" class="px-6 py-3.5 border border-gray-300 dark:border-gray-700 text-gray-700 dark:text-gray-300 hover:border-indigo-600 font-semibold rounded-xl text-sm transition flex items-center gap-2">
            <i class="fa-solid fa-compass"></i> Explore Digital Legacy Planning
          </a>
        </div>
      </div>
    </div>
    </section>

    <!-- Main Content -->
    <section class="py-16 lg:py-24 bg-white dark:bg-gray-900">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-16">
        
        <div class="grid lg:grid-cols-2 gap-12 items-center">
          <div class="space-y-6">
            <span class="text-xs font-bold text-indigo-600 dark:text-indigo-400 uppercase tracking-wider">Continuous Lifecycle Management</span>
            <h2 class="font-heading text-3xl sm:text-4xl font-bold text-gray-900 dark:text-white">
              Daily Convenience + Emergency Legacy Readiness
            </h2>
            <p class="text-gray-600 dark:text-gray-300 leading-relaxed">
              Unlike generic password managers that lock your account forever if you pass away, LegacyVault combines everyday secure autofill and password generation with legally compliant posthumous inheritance keys.
            </p>
            <div class="space-y-3 text-sm text-gray-600 dark:text-gray-400">
              <div class="flex items-start gap-3">
                <i class="fa-solid fa-circle-check text-emerald-500 mt-1"></i>
                <span><strong>Two-Factor Authenticator Backup:</strong> Save TOTP seed codes so heirs can generate 6-digit codes without physical access to your mobile phone.</span>
              </div>
              <div class="flex items-start gap-3">
                <i class="fa-solid fa-circle-check text-emerald-500 mt-1"></i>
                <span><strong>Secure File Enclaves:</strong> Encrypt PDF statements, house deeds, birth certificates, and recovery seed sheets alongside credentials.</span>
              </div>
              <div class="flex items-start gap-3">
                <i class="fa-solid fa-circle-check text-emerald-500 mt-1"></i>
                <span><strong>Self-Destruct for Private Records:</strong> Tag personal browsing logs, medical records, or confidential vaults for instant automated cryptographic erasure.</span>
              </div>
            </div>
          </div>

          <div class="bg-gray-50 dark:bg-gray-800/40 p-8 rounded-3xl border border-gray-200 dark:border-gray-800 space-y-6">
            <h3 class="font-bold text-xl text-gray-900 dark:text-white">Categorized Vault Architecture</h3>
            
            <div class="space-y-3 text-sm">
              <div class="p-3.5 bg-white dark:bg-gray-900 rounded-xl border border-gray-200 dark:border-gray-800 flex items-center justify-between">
                <span class="font-semibold text-gray-900 dark:text-white"><i class="fa-solid fa-landmark text-indigo-600 mr-2"></i> Financial & Banking</span>
                <span class="text-xs font-medium text-gray-500">Routing numbers & logins</span>
              </div>
              <div class="p-3.5 bg-white dark:bg-gray-900 rounded-xl border border-gray-200 dark:border-gray-800 flex items-center justify-between">
                <span class="font-semibold text-gray-900 dark:text-white"><i class="fa-solid fa-bolt text-indigo-600 mr-2"></i> Household Utilities</span>
                <span class="text-xs font-medium text-gray-500">Power, Water, Internet, Lease</span>
              </div>
              <div class="p-3.5 bg-white dark:bg-gray-900 rounded-xl border border-gray-200 dark:border-gray-800 flex items-center justify-between">
                <span class="font-semibold text-gray-900 dark:text-white"><i class="fa-solid fa-cloud text-indigo-600 mr-2"></i> Cloud Storage & Media</span>
                <span class="text-xs font-medium text-gray-500">Google Drive, Dropbox, iCloud</span>
              </div>
              <div class="p-3.5 bg-white dark:bg-gray-900 rounded-xl border border-gray-200 dark:border-gray-800 flex items-center justify-between">
                <span class="font-semibold text-gray-900 dark:text-white"><i class="fa-solid fa-share-nodes text-indigo-600 mr-2"></i> Social Media & Email</span>
                <span class="text-xs font-medium text-gray-500">Memorialization instructions</span>
              </div>
            </div>

            <a href="signup.html" class="block w-full py-3 text-center bg-indigo-600 hover:bg-indigo-700 text-white font-bold rounded-xl transition text-sm">
              Get Started with Your Password Vault
            </a>
          </div>
        </div>

      </div>
    </section>
"""

# -------------------------------------------------------------
# 4. DEDICATED PAGE: TRUSTED CONTACTS & LEGACY INSTRUCTIONS
# -------------------------------------------------------------
contacts_content = """
    <!-- Page Hero -->
    <section class="relative py-16 lg:py-24 bg-gradient-to-b from-indigo-50/60 to-white dark:from-gray-950 dark:to-gray-900 border-b border-gray-200 dark:border-gray-800 overflow-hidden">
      <!-- Background Image: Bright, Crisp & High-Impact -->
      <div class="absolute inset-0 z-0 overflow-hidden pointer-events-none">
        <img src="images/hero-legacy.jpg" alt="Trusted Contacts Legacy Architecture" class="w-full h-full object-cover object-center opacity-90 dark:opacity-85 brightness-110 contrast-105 saturate-110 scale-105 transform">
        <div class="absolute inset-0 bg-gradient-to-b from-white/30 via-transparent to-white dark:from-gray-950/40 dark:via-transparent dark:to-gray-950"></div>
        <div class="absolute inset-0 opacity-15 dark:opacity-10 bg-[radial-gradient(#4f46e5_1px,transparent_1px)] [background-size:24px_24px]"></div>
      </div>
      <div class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <div class="text-center max-w-4xl mx-auto space-y-6 bg-white/85 dark:bg-gray-900/85 backdrop-blur-md p-8 sm:p-12 rounded-3xl border border-white/60 dark:border-gray-800 shadow-2xl">
        <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-indigo-100 dark:bg-indigo-900/40 text-indigo-700 dark:text-indigo-300 text-xs font-bold">
          <i class="fa-solid fa-users"></i> Dedicated Page
        </div>
        <h1 class="font-heading text-4xl sm:text-5xl lg:text-6xl font-extrabold text-gray-900 dark:text-white tracking-tight">
          Trusted Contacts & Legacy Instructions
        </h1>
        <p class="text-lg sm:text-xl text-gray-600 dark:text-gray-300 leading-relaxed">
          Delegate who receives your digital inheritance, set multi-signature consensus rules, and write deeply personal, encrypted instructions for loved ones.
        </p>
        <div class="flex flex-wrap justify-center gap-4 pt-2">
          <!-- Required CTA -->
          <a href="signup.html" class="px-6 py-3.5 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl font-bold text-base min-h-[50px] inline-flex items-center justify-center gap-2 transition shadow-lg shadow-indigo-600/30">
            Get Started
          </a>
          <!-- Required CTA -->
          <a href="digital-estate-planning.html" class="px-6 py-3.5 border border-indigo-600 text-indigo-600 dark:text-indigo-400 hover:bg-indigo-50 font-bold rounded-xl text-sm transition flex items-center gap-2">
            <i class="fa-solid fa-file-signature"></i> Create Your Digital Will
          </a>
          <!-- Required CTA -->
          <a href="resources-guide.html" class="px-6 py-3.5 border border-gray-300 dark:border-gray-700 text-gray-700 dark:text-gray-300 hover:border-indigo-600 font-semibold rounded-xl text-sm transition flex items-center gap-2">
            <i class="fa-solid fa-compass"></i> Explore Digital Legacy Planning
          </a>
        </div>
      </div>
    </div>
    </section>

    <!-- Main Content -->
    <section class="py-16 lg:py-24 bg-white dark:bg-gray-900">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-16">
        
        <div class="grid lg:grid-cols-3 gap-8">
          <div class="bg-gray-50 dark:bg-gray-800/40 p-8 rounded-2xl border border-gray-200 dark:border-gray-800 space-y-4">
            <div class="w-12 h-12 rounded-xl bg-indigo-600 text-white flex items-center justify-center text-xl font-bold">
              <i class="fa-solid fa-user-lock"></i>
            </div>
            <h3 class="font-bold text-xl text-gray-900 dark:text-white">Role-Based Delegation</h3>
            <p class="text-sm text-gray-600 dark:text-gray-400 leading-relaxed">
              Assign specific roles (Primary Executor, Co-Executor, Beneficiary, Legal Counsel). A child might receive family photo drives, while an attorney receives legal contracts.
            </p>
          </div>

          <div class="bg-gray-50 dark:bg-gray-800/40 p-8 rounded-2xl border border-gray-200 dark:border-gray-800 space-y-4">
            <div class="w-12 h-12 rounded-xl bg-indigo-600 text-white flex items-center justify-center text-xl font-bold">
              <i class="fa-solid fa-shield-virus"></i>
            </div>
            <h3 class="font-bold text-xl text-gray-900 dark:text-white">Anti-Premature Release Guard</h3>
            <p class="text-sm text-gray-600 dark:text-gray-400 leading-relaxed">
              If a contact mistakenly or maliciously requests vault access, you receive immediate SMS, push, and email alerts with a customizable 14-to-60 day veto period.
            </p>
          </div>

          <div class="bg-gray-50 dark:bg-gray-800/40 p-8 rounded-2xl border border-gray-200 dark:border-gray-800 space-y-4">
            <div class="w-12 h-12 rounded-xl bg-indigo-600 text-white flex items-center justify-center text-xl font-bold">
              <i class="fa-solid fa-envelope-open-text"></i>
            </div>
            <h3 class="font-bold text-xl text-gray-900 dark:text-white">Personal Legacy Letters</h3>
            <p class="text-sm text-gray-600 dark:text-gray-400 leading-relaxed">
              Leave private farewell letters, unexpressed wisdom, or encrypted audio/video messages delivered exclusively to each designated individual upon verification.
            </p>
          </div>
        </div>

        <div class="bg-gradient-to-r from-indigo-900 to-gray-900 rounded-3xl p-8 sm:p-12 text-white shadow-xl flex flex-col md:flex-row items-center justify-between gap-8">
          <div class="space-y-3 max-w-xl">
            <h3 class="font-heading text-2xl sm:text-3xl font-bold">Ready to Designate Your Trusted Contacts?</h3>
            <p class="text-sm text-gray-300 leading-relaxed">
              Set up your legacy network in under 5 minutes. Your contacts receive an invitation and verify their identity with bank-grade multi-factor authentication.
            </p>
          </div>
          <div class="flex-shrink-0 flex gap-4">
            <a href="signup.html" class="px-6 py-3.5 bg-indigo-600 hover:bg-indigo-500 text-white font-bold rounded-xl text-sm transition shadow-lg">
              Get Started Now
            </a>
          </div>
        </div>

      </div>
    </section>


    <!-- SECTION: DIRECT CONTACT DETAILS & SUPPORT CHANNELS -->
    <section class="py-16 bg-gray-50 dark:bg-gray-950 border-t border-gray-200 dark:border-gray-800" id="contact-channels">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="text-center max-w-2xl mx-auto mb-12">
          <span class="text-xs font-bold text-indigo-600 dark:text-indigo-400 uppercase tracking-wider">Need Immediate Help?</span>
          <h2 class="font-heading text-2xl sm:text-3xl font-bold text-gray-900 dark:text-white mt-1">Direct Support & Contact Details</h2>
          <p class="text-sm text-gray-600 dark:text-gray-400 mt-2">
            Reach out to our dedicated estate specialists, legal fiduciaries, or 24/7 executor dispatch team.
          </p>
        </div>

        <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <div class="bg-white dark:bg-gray-900 p-6 rounded-2xl border border-gray-200 dark:border-gray-800 space-y-3 shadow-sm">
            <div class="w-10 h-10 rounded-xl bg-indigo-50 dark:bg-indigo-900/40 text-indigo-600 dark:text-indigo-400 flex items-center justify-center text-lg font-bold">
              <i class="fa-solid fa-envelope"></i>
            </div>
            <h4 class="font-bold text-gray-900 dark:text-white text-base">General Support</h4>
            <p class="text-xs text-gray-500 dark:text-gray-400">Account questions & onboarding.</p>
            <a href="mailto:support@legacyvault.com" class="text-sm font-semibold text-indigo-600 dark:text-indigo-400 hover:underline block break-all">support@legacyvault.com</a>
            <p class="text-[11px] text-gray-400">Mon–Fri: 8am–8pm EST</p>
          </div>

          <div class="bg-white dark:bg-gray-900 p-6 rounded-2xl border border-gray-200 dark:border-gray-800 space-y-3 shadow-sm">
            <div class="w-10 h-10 rounded-xl bg-rose-50 dark:bg-rose-900/40 text-rose-600 dark:text-rose-400 flex items-center justify-center text-lg font-bold">
              <i class="fa-solid fa-triangle-exclamation"></i>
            </div>
            <h4 class="font-bold text-gray-900 dark:text-white text-base">Emergency Desk</h4>
            <p class="text-xs text-gray-500 dark:text-gray-400">Executor verification & urgent release.</p>
            <a href="mailto:estate-emergency@legacyvault.com" class="text-sm font-semibold text-rose-600 dark:text-rose-400 hover:underline block break-all">estate-emergency@legacyvault.com</a>
            <p class="text-[11px] text-gray-400">24/7/365 Continuous</p>
          </div>

          <div class="bg-white dark:bg-gray-900 p-6 rounded-2xl border border-gray-200 dark:border-gray-800 space-y-3 shadow-sm">
            <div class="w-10 h-10 rounded-xl bg-indigo-50 dark:bg-indigo-900/40 text-indigo-600 dark:text-indigo-400 flex items-center justify-center text-lg font-bold">
              <i class="fa-solid fa-phone"></i>
            </div>
            <h4 class="font-bold text-gray-900 dark:text-white text-base">Toll-Free Phone</h4>
            <p class="text-xs text-gray-500 dark:text-gray-400">Direct voice assistance.</p>
            <a href="tel:+18005550199" class="text-sm font-semibold text-indigo-600 dark:text-indigo-400 hover:underline block">+1 (800) 555-0199</a>
            <p class="text-[11px] text-gray-400">Toll-Free USA & Canada</p>
          </div>

          <div class="bg-white dark:bg-gray-900 p-6 rounded-2xl border border-gray-200 dark:border-gray-800 space-y-3 shadow-sm">
            <div class="w-10 h-10 rounded-xl bg-indigo-50 dark:bg-indigo-900/40 text-indigo-600 dark:text-indigo-400 flex items-center justify-center text-lg font-bold">
              <i class="fa-solid fa-scale-balanced"></i>
            </div>
            <h4 class="font-bold text-gray-900 dark:text-white text-base">Legal Counsel</h4>
            <p class="text-xs text-gray-500 dark:text-gray-400">Probate attorneys & fiduciaries.</p>
            <a href="mailto:legal@legacyvault.com" class="text-sm font-semibold text-indigo-600 dark:text-indigo-400 hover:underline block break-all">legal@legacyvault.com</a>
            <p class="text-[11px] text-gray-400">Direct Counsel Inquiries</p>
          </div>
        </div>

        <div class="mt-8 text-center">
          <a href="contact.html" class="inline-flex items-center gap-2 px-6 py-3 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl text-sm font-bold shadow-md shadow-indigo-600/30 transition">
            <span>Open Dedicated Contact & Support Page</span>
            <i class="fa-solid fa-arrow-right text-xs"></i>
          </a>
        </div>
      </div>
    </section>

    <!-- SECTION: INTERACTIVE MAP -->
    <section class="w-full relative bg-gray-100 dark:bg-gray-800 border-t border-b border-gray-200 dark:border-gray-800">
      <div class="w-full h-[400px] relative z-0">
        <iframe 
          title="LegacyVault Global Headquarters Location"
          class="w-full h-full border-0 grayscale-[20%]"
          src="https://maps.google.com/maps?q=One%20World%20Trade%20Center,%20New%20York&t=&z=15&ie=UTF8&iwloc=&output=embed" 
          allowfullscreen="" 
          loading="lazy" 
          referrerpolicy="no-referrer-when-downgrade">
        </iframe>
      </div>
      <div class="absolute bottom-6 left-4 sm:left-8 z-10 max-w-sm w-full bg-white/95 dark:bg-gray-900/95 backdrop-blur-md p-5 rounded-2xl border border-gray-200/80 dark:border-gray-700/80 shadow-2xl space-y-2">
        <div class="flex items-center gap-3">
          <div class="w-8 h-8 rounded-lg bg-indigo-600 text-white flex items-center justify-center font-bold text-sm">
            <i class="fa-solid fa-location-dot"></i>
          </div>
          <div>
            <h4 class="font-bold text-sm text-gray-900 dark:text-white">LegacyVault Headquarters</h4>
            <p class="text-[11px] text-gray-500">One World Trade Center, Suite 4400, New York</p>
          </div>
        </div>
        <p class="text-xs text-gray-600 dark:text-gray-400">
          Global Operations & Secure Cold-Storage Facilities.
        </p>
      </div>
    </section>

    <!-- SECTION: FREQUENTLY ASKED QUESTIONS -->
    <section class="py-16 lg:py-24 bg-white dark:bg-gray-900" id="contacts-faq">
      <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 space-y-10">
        <div class="text-center space-y-3">
          <span class="text-xs font-bold text-indigo-600 dark:text-indigo-400 uppercase tracking-wider">Common Questions</span>
          <h2 class="font-heading text-3xl sm:text-4xl font-bold text-gray-900 dark:text-white">Contacts & Support FAQ</h2>
          <p class="text-sm text-gray-600 dark:text-gray-400">
            Answers to common questions regarding designating trusted contacts, emergency releases, and contacting our team.
          </p>
        </div>

        <div class="space-y-4">
          <details class="group bg-gray-50 dark:bg-gray-800/40 rounded-2xl border border-gray-200 dark:border-gray-800 overflow-hidden" open>
            <summary class="flex justify-between items-center p-6 cursor-pointer font-bold text-base text-gray-900 dark:text-white select-none">
              <span>What happens if a trusted contact initiates an access claim?</span>
              <span class="w-7 h-7 rounded-full bg-indigo-100 dark:bg-indigo-900/60 text-indigo-600 dark:text-indigo-400 flex items-center justify-center text-xs group-open:rotate-180 transition-transform">
                <i class="fa-solid fa-chevron-down"></i>
              </span>
            </summary>
            <div class="px-6 pb-6 text-sm text-gray-600 dark:text-gray-300 leading-relaxed border-t border-gray-200 dark:border-gray-700/60 pt-4">
              When a trusted contact claims vault access, our multi-channel verification protocol triggers immediately. We ping your registered phone, email, and emergency backup channels. A configurable veto window (typically 14 to 30 days) begins. If you cancel the request with one tap, access is aborted immediately.
            </div>
          </details>

          <details class="group bg-gray-50 dark:bg-gray-800/40 rounded-2xl border border-gray-200 dark:border-gray-800 overflow-hidden">
            <summary class="flex justify-between items-center p-6 cursor-pointer font-bold text-base text-gray-900 dark:text-white select-none">
              <span>Can my trusted contact see my passwords before I pass away?</span>
              <span class="w-7 h-7 rounded-full bg-indigo-100 dark:bg-indigo-900/60 text-indigo-600 dark:text-indigo-400 flex items-center justify-center text-xs group-open:rotate-180 transition-transform">
                <i class="fa-solid fa-chevron-down"></i>
              </span>
            </summary>
            <div class="px-6 pb-6 text-sm text-gray-600 dark:text-gray-300 leading-relaxed border-t border-gray-200 dark:border-gray-700/60 pt-4">
              Strictly no. All credentials remain encrypted with AES-256 zero-knowledge client keys. Decryption shards are only assembled after death certificates or multi-contact quorum signatures are validated and the grace period expires.
            </div>
          </details>

          <details class="group bg-gray-50 dark:bg-gray-800/40 rounded-2xl border border-gray-200 dark:border-gray-800 overflow-hidden">
            <summary class="flex justify-between items-center p-6 cursor-pointer font-bold text-base text-gray-900 dark:text-white select-none">
              <span>How do I contact customer support or get emergency assistance?</span>
              <span class="w-7 h-7 rounded-full bg-indigo-100 dark:bg-indigo-900/60 text-indigo-600 dark:text-indigo-400 flex items-center justify-center text-xs group-open:rotate-180 transition-transform">
                <i class="fa-solid fa-chevron-down"></i>
              </span>
            </summary>
            <div class="px-6 pb-6 text-sm text-gray-600 dark:text-gray-300 leading-relaxed border-t border-gray-200 dark:border-gray-700/60 pt-4">
              You can call our toll-free phone line at +1 (800) 555-0199, email support@legacyvault.com, or use the direct form on our <a href="contact.html" class="text-indigo-600 dark:text-indigo-400 underline font-semibold">Contact Page</a>. For executor emergencies, our 24/7 desk is always monitored at estate-emergency@legacyvault.com.
            </div>
          </details>
        </div>
      </div>
    </section>
"""

# -------------------------------------------------------------
# 5. DEDICATED PAGE: SECURITY & PRIVACY
# -------------------------------------------------------------
security_content = """
    <!-- Page Hero -->
    <section class="relative py-16 lg:py-24 bg-gray-950 text-white border-b border-gray-800 overflow-hidden">
      <!-- Background Image: Bright, Crisp & High-Impact -->
      <div class="absolute inset-0 z-0 overflow-hidden pointer-events-none">
        <img src="images/hero-security.jpg" alt="Zero-Knowledge Security Architecture" class="w-full h-full object-cover object-center opacity-90 dark:opacity-85 brightness-120 contrast-110 saturate-115 scale-105 transform">
        <div class="absolute inset-0 bg-gradient-to-b from-gray-950/40 via-transparent to-gray-950"></div>
        <div class="absolute inset-0 opacity-15 dark:opacity-10 bg-[radial-gradient(#4f46e5_1px,transparent_1px)] [background-size:24px_24px]"></div>
      </div>
      <div class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <div class="text-center max-w-4xl mx-auto space-y-6 bg-gray-900/80 backdrop-blur-md p-8 sm:p-12 rounded-3xl border border-gray-800 shadow-2xl">
        <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-indigo-500/20 text-indigo-300 text-xs font-bold border border-indigo-500/30">
          <i class="fa-solid fa-shield-halved"></i> Dedicated Page
        </div>
        <h1 class="font-heading text-4xl sm:text-5xl lg:text-6xl font-extrabold text-white tracking-tight">
          Security & Privacy Architecture
        </h1>
        <p class="text-lg sm:text-xl text-gray-300 leading-relaxed">
          Zero-knowledge cryptographic design where you retain absolute ownership. We cannot view, disclose, monetize, or decrypt your records.
        </p>
        <div class="flex flex-wrap justify-center gap-4 pt-2">
          <!-- Required CTA -->
          <a href="signup.html" class="px-6 py-3.5 bg-indigo-600 hover:bg-indigo-500 text-white rounded-xl font-bold text-base min-h-[50px] inline-flex items-center justify-center gap-2 transition shadow-lg shadow-indigo-600/30">
            Get Started
          </a>
          <!-- Required CTA -->
          <a href="digital-estate-planning.html" class="px-6 py-3.5 border border-indigo-400 text-indigo-300 hover:bg-indigo-950/60 font-bold rounded-xl text-sm transition flex items-center gap-2">
            <i class="fa-solid fa-file-signature"></i> Create Your Digital Will
          </a>
          <!-- Required CTA -->
          <a href="resources-guide.html" class="px-6 py-3.5 bg-white/10 hover:bg-white/20 text-white font-semibold rounded-xl text-sm transition flex items-center gap-2">
            <i class="fa-solid fa-compass"></i> Explore Digital Legacy Planning
          </a>
        </div>
      </div>
    </div>
    </section>

    <!-- Main Content -->
    <section class="py-16 lg:py-24 bg-white dark:bg-gray-900" id="encryption">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-16">
        
        <div class="grid lg:grid-cols-2 gap-12 items-center">
          <div class="space-y-6">
            <span class="text-xs font-bold text-indigo-600 dark:text-indigo-400 uppercase tracking-wider">Cryptographic Specification</span>
            <h2 class="font-heading text-3xl sm:text-4xl font-bold text-gray-900 dark:text-white">
              End-to-End Zero-Knowledge Encryption
            </h2>
            <p class="text-gray-600 dark:text-gray-300 leading-relaxed">
              When you enter credentials or documents into LegacyVault, your master password is never transmitted across the network. Using <strong>Argon2id</strong> key stretching (memory-hard algorithm resistant to GPU cracking), your browser derives a 256-bit AES master encryption key.
            </p>
            <div class="p-4 rounded-xl bg-gray-50 dark:bg-gray-800/50 border border-gray-200 dark:border-gray-700 text-xs text-gray-600 dark:text-gray-400 font-mono space-y-1">
              <div>MasterKey = Argon2id(Password, Salt, Memory=64MB, Iterations=4)</div>
              <div>Ciphertext = AES-256-GCM(Data, MasterKey, IV) + AuthTag</div>
            </div>
            <p class="text-sm text-gray-600 dark:text-gray-400 leading-relaxed">
              Only encrypted ciphertexts reach our cloud databases. Without your master password and your contact's shard, nobody—not hackers, cloud hosts, nor our team—can read a single byte.
            </p>
          </div>

          <div class="bg-gray-900 text-white p-8 rounded-3xl border border-gray-800 space-y-6 shadow-2xl">
            <h3 class="font-bold text-xl text-white flex items-center gap-2">
              <i class="fa-solid fa-circle-check text-emerald-400"></i> Independent Security Certifications
            </h3>
            
            <div class="space-y-4 text-sm">
              <div class="p-4 rounded-xl bg-gray-800/60 border border-gray-700/60">
                <h4 class="font-bold text-indigo-400">SOC 2 Type II Certified</h4>
                <p class="text-xs text-gray-300 mt-1">Audited annually by independent cybersecurity firms for data confidentiality, integrity, and availability.</p>
              </div>

              <div class="p-4 rounded-xl bg-gray-800/60 border border-gray-700/60">
                <h4 class="font-bold text-indigo-400">GDPR & CCPA Strict Privacy</h4>
                <p class="text-xs text-gray-300 mt-1">Full right-to-be-forgotten implementation, with zero telemetry or tracking cookies attached to your vault.</p>
              </div>

              <div class="p-4 rounded-xl bg-gray-800/60 border border-gray-700/60">
                <h4 class="font-bold text-indigo-400">RUFADAA Compliant</h4>
                <p class="text-xs text-gray-300 mt-1">Engineered to comply with statutory fiduciary standards under US digital estate legislation.</p>
              </div>
            </div>
          </div>
        </div>

      </div>
    </section>

    <!-- SECTION 2: MULTI-PARTY COMPUTATION & SHARD DISTRIBUTION (WITH IMAGE) -->
    <section class="py-20 bg-gray-50 dark:bg-gray-950 border-t border-b border-gray-200 dark:border-gray-800">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        <div class="grid lg:grid-cols-12 gap-12 lg:gap-16 items-center">
          
          <!-- Image Column (5 cols) -->
          <div class="lg:col-span-5 relative group">
            <div class="relative rounded-3xl overflow-hidden shadow-2xl border border-gray-200/80 dark:border-gray-800 bg-gray-900">
              <img src="images/security-mpc-cryptography.jpg" alt="Multi-Party Computation Threshold Cryptography" class="w-full h-[420px] object-cover group-hover:scale-105 transition-transform duration-700">
              <div class="absolute inset-0 bg-gradient-to-t from-gray-950/90 via-gray-950/30 to-transparent"></div>
              
              <!-- Floating MPC Telemetry Badge -->
              <div class="absolute bottom-6 left-6 right-6 p-4 rounded-2xl bg-white/95 dark:bg-gray-900/95 backdrop-blur-md border border-gray-200/80 dark:border-gray-700/80 shadow-xl space-y-2">
                <div class="flex items-center justify-between text-xs">
                  <span class="font-bold text-gray-900 dark:text-white flex items-center gap-2">
                    <span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
                    MPC Threshold Consensus
                  </span>
                  <span class="px-2 py-0.5 rounded bg-indigo-100 dark:bg-indigo-950/60 text-indigo-700 dark:text-indigo-400 font-bold text-[10px]">3-of-5 Shards</span>
                </div>
                <p class="text-[11px] text-gray-500 dark:text-gray-400">
                  Key fragments mathematically isolated across geographic hardware security modules.
                </p>
                <div class="pt-1 flex items-center justify-between text-[11px] text-emerald-600 dark:text-emerald-400 font-semibold">
                  <span><i class="fa-solid fa-lock text-xs mr-1"></i> Zero Full Keys in Memory</span>
                  <span>Shamir SLIP-0039</span>
                </div>
              </div>
            </div>
            <!-- Decorative Glow -->
            <div class="absolute -bottom-6 -right-6 w-48 h-48 bg-indigo-500/10 rounded-full blur-2xl pointer-events-none"></div>
          </div>

          <!-- Content Column (7 cols) -->
          <div class="lg:col-span-7 space-y-6">
            <div class="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-indigo-100 dark:bg-indigo-900/40 text-indigo-700 dark:text-indigo-300 text-xs font-bold">
              <i class="fa-solid fa-network-wired"></i> Section 02 • Threshold Cryptography
            </div>
            <h2 class="font-heading text-3xl sm:text-4xl font-extrabold text-gray-900 dark:text-white tracking-tight">
              Multi-Party Computation (MPC) & Cryptographic Shard Distribution
            </h2>
            <p class="text-base text-gray-600 dark:text-gray-300 leading-relaxed">
              In conventional systems, encryption keys represent a catastrophic single point of failure. If an attacker breaches the key server, everything is compromised. LegacyVault eliminates this vulnerability by implementing <strong>Multi-Party Computation (MPC)</strong> and <strong>Shamir's Secret Sharing (SLIP-0039)</strong>.
            </p>

            <div class="grid sm:grid-cols-2 gap-4 pt-2">
              <div class="p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-1.5 shadow-sm">
                <div class="flex items-center gap-2 text-indigo-600 dark:text-indigo-400 font-bold text-sm">
                  <i class="fa-solid fa-puzzle-piece"></i>
                  <h4>Mathematical Splitting</h4>
                </div>
                <p class="text-xs text-gray-500 dark:text-gray-400">Master keys are divided into encrypted shards. Any individual shard contains zero readable entropy.</p>
              </div>

              <div class="p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-1.5 shadow-sm">
                <div class="flex items-center gap-2 text-indigo-600 dark:text-indigo-400 font-bold text-sm">
                  <i class="fa-solid fa-users-gear"></i>
                  <h4>Quorum Verification</h4>
                </div>
                <p class="text-xs text-gray-500 dark:text-gray-400">Set flexible threshold policies (e.g., 2-of-3 executors or attorney + co-executor confirmation).</p>
              </div>

              <div class="p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-1.5 shadow-sm">
                <div class="flex items-center gap-2 text-indigo-600 dark:text-indigo-400 font-bold text-sm">
                  <i class="fa-solid fa-microchip"></i>
                  <h4>Air-Gapped HSM Nodes</h4>
                </div>
                <p class="text-xs text-gray-500 dark:text-gray-400">Decryption quorum operations execute inside FIPS 140-3 Level 4 hardware security modules.</p>
              </div>

              <div class="p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-1.5 shadow-sm">
                <div class="flex items-center gap-2 text-indigo-600 dark:text-indigo-400 font-bold text-sm">
                  <i class="fa-solid fa-bell-slash"></i>
                  <h4>Veto Override Window</h4>
                </div>
                <p class="text-xs text-gray-500 dark:text-gray-400">If any shard reconstruction is initiated, multi-channel alerts notify you with a configurable veto window.</p>
              </div>
            </div>

            <div class="pt-2">
              <a href="signup.html" class="inline-flex items-center gap-2 text-sm font-bold text-indigo-600 dark:text-indigo-400 hover:text-indigo-700 dark:hover:text-indigo-300">
                <span>View MPC Technical Whitepaper</span>
                <i class="fa-solid fa-arrow-right text-xs"></i>
              </a>
            </div>
          </div>

        </div>

      </div>
    </section>

    <!-- SECTION 3: CONTINUOUS AUDITING & COMPLIANCE (WITH IMAGE) -->
    <section class="py-20 bg-white dark:bg-gray-900">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        <div class="grid lg:grid-cols-12 gap-12 lg:gap-16 items-center">
          
          <!-- Content Column (7 cols) -->
          <div class="lg:col-span-7 space-y-6 order-2 lg:order-1">
            <div class="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-emerald-100 dark:bg-emerald-950/60 text-emerald-700 dark:text-emerald-300 text-xs font-bold border border-emerald-200 dark:border-emerald-800/60">
              <i class="fa-solid fa-shield-check"></i> Section 03 • Continuous Verification
            </div>
            <h2 class="font-heading text-3xl sm:text-4xl font-extrabold text-gray-900 dark:text-white tracking-tight">
              Continuous Penetration Testing & Global Compliance Certifications
            </h2>
            <p class="text-base text-gray-600 dark:text-gray-300 leading-relaxed">
              Security is not a static state—it is a continuous discipline. LegacyVault undergoes quarterly black-box penetration testing and rigorous formal code verification conducted by top-tier cryptographic security auditing firms.
            </p>

            <div class="space-y-3.5">
              <div class="flex items-start gap-3.5 p-3.5 rounded-xl bg-gray-50 dark:bg-gray-800/40 border border-gray-100 dark:border-gray-800">
                <div class="w-8 h-8 rounded-lg bg-emerald-600 text-white flex items-center justify-center font-bold text-xs flex-shrink-0 mt-0.5">
                  <i class="fa-solid fa-award"></i>
                </div>
                <div>
                  <h4 class="font-bold text-sm text-gray-900 dark:text-white">Annual SOC 2 Type II & ISO/IEC 27001</h4>
                  <p class="text-xs text-gray-500 dark:text-gray-400 mt-0.5">Comprehensive audit reports available under NDA for attorneys, family offices, and institutional fiduciaries.</p>
                </div>
              </div>

              <div class="flex items-start gap-3.5 p-3.5 rounded-xl bg-gray-50 dark:bg-gray-800/40 border border-gray-100 dark:border-gray-800">
                <div class="w-8 h-8 rounded-lg bg-emerald-600 text-white flex items-center justify-center font-bold text-xs flex-shrink-0 mt-0.5">
                  <i class="fa-solid fa-bug"></i>
                </div>
                <div>
                  <h4 class="font-bold text-sm text-gray-900 dark:text-white">Public Bug Bounty Program ($250k Max Payout)</h4>
                  <p class="text-xs text-gray-500 dark:text-gray-400 mt-0.5">Collaborating with global ethical security researchers on HackerOne to proactively identify edge vulnerabilities.</p>
                </div>
              </div>

              <div class="flex items-start gap-3.5 p-3.5 rounded-xl bg-gray-50 dark:bg-gray-800/40 border border-gray-100 dark:border-gray-800">
                <div class="w-8 h-8 rounded-lg bg-emerald-600 text-white flex items-center justify-center font-bold text-xs flex-shrink-0 mt-0.5">
                  <i class="fa-solid fa-code-compare"></i>
                </div>
                <div>
                  <h4 class="font-bold text-sm text-gray-900 dark:text-white">Open Source Client Decryption Verification</h4>
                  <p class="text-xs text-gray-500 dark:text-gray-400 mt-0.5">The client-side decryption engine is completely open-source and reproducible on GitHub for public inspection.</p>
                </div>
              </div>
            </div>

            <!-- Trust Badge Strip -->
            <div class="pt-2 flex flex-wrap gap-3 items-center text-xs text-gray-500 dark:text-gray-400">
              <span class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-gray-100 dark:bg-gray-800 font-semibold text-gray-700 dark:text-gray-300">
                <i class="fa-solid fa-circle-check text-emerald-500"></i> Zero-Knowledge Audited
              </span>
              <span class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-gray-100 dark:bg-gray-800 font-semibold text-gray-700 dark:text-gray-300">
                <i class="fa-solid fa-circle-check text-emerald-500"></i> HIPAA & GDPR Enforced
              </span>
              <span class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-gray-100 dark:bg-gray-800 font-semibold text-gray-700 dark:text-gray-300">
                <i class="fa-solid fa-circle-check text-emerald-500"></i> RUFADAA Verified
              </span>
            </div>
          </div>

          <!-- Image Column (5 cols) -->
          <div class="lg:col-span-5 relative group order-1 lg:order-2">
            <div class="relative rounded-3xl overflow-hidden shadow-2xl border border-gray-200/80 dark:border-gray-800 bg-gray-900">
              <img src="images/security-compliance-audit.jpg" alt="SOC2 and ISO Certification Security Audit" class="w-full h-[420px] object-cover group-hover:scale-105 transition-transform duration-700">
              <div class="absolute inset-0 bg-gradient-to-t from-gray-950/90 via-gray-950/30 to-transparent"></div>
              
              <!-- Floating Audit Badge -->
              <div class="absolute bottom-6 left-6 right-6 p-4 rounded-2xl bg-white/95 dark:bg-gray-900/95 backdrop-blur-md border border-gray-200/80 dark:border-gray-700/80 shadow-xl space-y-2">
                <div class="flex items-center gap-3">
                  <div class="w-10 h-10 rounded-xl bg-emerald-600 text-white flex items-center justify-center font-bold text-base shadow-md">
                    <i class="fa-solid fa-certificate"></i>
                  </div>
                  <div>
                    <h4 class="font-bold text-sm text-gray-900 dark:text-white">Third-Party Audit Passed</h4>
                    <p class="text-[11px] text-gray-500">SOC 2 Type II & ISO 27001 Certified</p>
                  </div>
                </div>
                <div class="pt-2 border-t border-gray-200 dark:border-gray-800 flex items-center justify-between text-[11px] text-gray-600 dark:text-gray-400">
                  <span class="flex items-center gap-1.5"><i class="fa-solid fa-check text-emerald-500"></i> Clean Opinion</span>
                  <span class="flex items-center gap-1.5"><i class="fa-solid fa-check text-emerald-500"></i> Continuous Monitoring</span>
                </div>
              </div>
            </div>
            <!-- Decorative Glow -->
            <div class="absolute -top-6 -left-6 w-48 h-48 bg-emerald-500/10 rounded-full blur-2xl pointer-events-none"></div>
          </div>

        </div>

      </div>
    </section>

    <!-- SECTION 4: OFFLINE ESCROW & AIR-GAPPED DISASTER RECOVERY (WITH IMAGE) -->
    <section class="py-20 bg-gray-50 dark:bg-gray-950 border-t border-gray-200 dark:border-gray-800">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-16">
        
        <div class="grid lg:grid-cols-12 gap-12 lg:gap-16 items-center">
          
          <!-- Image Column (5 cols) -->
          <div class="lg:col-span-5 relative group">
            <div class="relative rounded-3xl overflow-hidden shadow-2xl border border-gray-200/80 dark:border-gray-800 bg-gray-900">
              <img src="images/security-offline-escrow.jpg" alt="Air-Gapped Offline Recovery Escrow" class="w-full h-[440px] object-cover group-hover:scale-105 transition-transform duration-700">
              <div class="absolute inset-0 bg-gradient-to-t from-gray-950/90 via-gray-950/30 to-transparent"></div>
              
              <!-- Floating Disaster Kit Badge -->
              <div class="absolute bottom-6 left-6 right-6 p-4 rounded-2xl bg-white/95 dark:bg-gray-900/95 backdrop-blur-md border border-gray-200/80 dark:border-gray-700/80 shadow-xl space-y-2">
                <div class="flex items-center justify-between">
                  <span class="text-xs font-bold text-gray-900 dark:text-white flex items-center gap-2">
                    <i class="fa-solid fa-file-shield text-indigo-500"></i>
                    Air-Gapped Escrow Kit
                  </span>
                  <span class="text-[10px] font-semibold px-2 py-0.5 rounded bg-indigo-100 dark:bg-indigo-950 text-indigo-600 dark:text-indigo-400">100% Offline</span>
                </div>
                <p class="text-[11px] text-gray-500 dark:text-gray-400">
                  Zero external server dependencies. Decrypts locally in any modern offline web browser.
                </p>
                <div class="flex items-center gap-2 text-[10px] text-emerald-600 dark:text-emerald-400 font-semibold pt-1">
                  <i class="fa-solid fa-circle-check"></i> Sovereign Asset Independence Guarantee
                </div>
              </div>
            </div>
            <!-- Decorative Glow -->
            <div class="absolute -bottom-6 -right-6 w-48 h-48 bg-indigo-500/10 rounded-full blur-2xl pointer-events-none"></div>
          </div>

          <!-- Content Column (7 cols) -->
          <div class="lg:col-span-7 space-y-6">
            <div class="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-indigo-100 dark:bg-indigo-900/40 text-indigo-700 dark:text-indigo-300 text-xs font-bold">
              <i class="fa-solid fa-hard-drive"></i> Section 04 • Sovereign Independence
            </div>
            <h2 class="font-heading text-3xl sm:text-4xl font-extrabold text-gray-900 dark:text-white tracking-tight">
              Zero-Knowledge Offline Recovery & Disaster Escrow Protocol
            </h2>
            <p class="text-base text-gray-600 dark:text-gray-300 leading-relaxed">
              What happens if LegacyVault is ever acquired, goes offline, or is affected by an unprecedented global communications disruption? Our architecture guarantees that you are never held hostage by our servers. You always maintain complete sovereignty over your digital estate through our standalone <strong>Air-Gapped Escrow Protocol</strong>.
            </p>

            <div class="grid sm:grid-cols-3 gap-4 pt-2">
              <div class="p-4 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-2">
                <div class="w-10 h-10 rounded-xl bg-indigo-100 dark:bg-indigo-900/40 text-indigo-600 dark:text-indigo-400 flex items-center justify-center font-bold text-base">
                  <i class="fa-solid fa-download"></i>
                </div>
                <h4 class="font-bold text-sm text-gray-900 dark:text-white">Offline HTML Vault</h4>
                <p class="text-[11px] text-gray-500 dark:text-gray-400">Export a single, self-contained encrypted HTML/JS file containing your vault ciphertexts.</p>
              </div>

              <div class="p-4 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-2">
                <div class="w-10 h-10 rounded-xl bg-indigo-100 dark:bg-indigo-900/40 text-indigo-600 dark:text-indigo-400 flex items-center justify-center font-bold text-base">
                  <i class="fa-solid fa-key"></i>
                </div>
                <h4 class="font-bold text-sm text-gray-900 dark:text-white">Paper Emergency Key</h4>
                <p class="text-[11px] text-gray-500 dark:text-gray-400">Print an emergency recovery key sheet to lock in a safe deposit box or hand to your attorney.</p>
              </div>

              <div class="p-4 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-2">
                <div class="w-10 h-10 rounded-xl bg-indigo-100 dark:bg-indigo-900/40 text-indigo-600 dark:text-indigo-400 flex items-center justify-center font-bold text-base">
                  <i class="fa-solid fa-wifi-slash"></i>
                </div>
                <h4 class="font-bold text-sm text-gray-900 dark:text-white">Air-Gapped Decrypt</h4>
                <p class="text-[11px] text-gray-500 dark:text-gray-400">Run the decryption tool on a disconnected computer with zero network access required.</p>
              </div>
            </div>

            <div class="pt-2 flex flex-wrap gap-4 items-center">
              <a href="signup.html" class="px-6 py-3 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl text-sm font-bold shadow-md shadow-indigo-600/25 transition flex items-center gap-2">
                <span>Start Zero-Knowledge Vault</span>
                <i class="fa-solid fa-arrow-right text-xs"></i>
              </a>
              <a href="resources-guide.html" class="px-5 py-3 border border-gray-300 dark:border-gray-700 text-gray-700 dark:text-gray-300 hover:border-indigo-600 rounded-xl text-sm font-semibold transition">
                Read Encryption Architecture
              </a>
            </div>
          </div>

        </div>

      </div>
    </section>

"""

# -------------------------------------------------------------
# 6. DEDICATED PAGE: RESOURCES / DIGITAL LEGACY GUIDE
# -------------------------------------------------------------
resources_content = """
    <!-- Page Hero -->
    <section class="relative py-16 lg:py-24 bg-gradient-to-b from-indigo-50/60 to-white dark:from-gray-950 dark:to-gray-900 border-b border-gray-200 dark:border-gray-800 overflow-hidden">
      <!-- Background Image: Bright, Crisp & High-Impact -->
      <div class="absolute inset-0 z-0 overflow-hidden pointer-events-none">
        <img src="images/hero-legacy.jpg" alt="Resources & Guide Architecture" class="w-full h-full object-cover object-center opacity-90 dark:opacity-85 brightness-110 contrast-105 saturate-110 scale-105 transform">
        <div class="absolute inset-0 bg-gradient-to-b from-white/30 via-transparent to-white dark:from-gray-950/40 dark:via-transparent dark:to-gray-950"></div>
        <div class="absolute inset-0 opacity-15 dark:opacity-10 bg-[radial-gradient(#4f46e5_1px,transparent_1px)] [background-size:24px_24px]"></div>
      </div>
      <div class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <div class="text-center max-w-4xl mx-auto space-y-6 bg-white/85 dark:bg-gray-900/85 backdrop-blur-md p-8 sm:p-12 rounded-3xl border border-white/60 dark:border-gray-800 shadow-2xl">
        <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-indigo-100 dark:bg-indigo-900/40 text-indigo-700 dark:text-indigo-300 text-xs font-bold">
          <i class="fa-solid fa-book-open"></i> Dedicated Page
        </div>
        <h1 class="font-heading text-4xl sm:text-5xl lg:text-6xl font-extrabold text-gray-900 dark:text-white tracking-tight">
          Resources & Digital Legacy Guide
        </h1>
        <p class="text-lg sm:text-xl text-gray-600 dark:text-gray-300 leading-relaxed">
          The ultimate reference library for navigating digital estate laws, executor duties, account memorialization, and cryptocurrency succession.
        </p>
        <div class="flex flex-wrap justify-center gap-4 pt-2">
          <!-- Required CTA -->
          <a href="digital-estate-planning.html" class="px-6 py-3.5 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl font-bold text-base min-h-[50px] inline-flex items-center justify-center gap-2 transition shadow-lg shadow-indigo-600/30">
            <i class="fa-solid fa-file-signature"></i> Create Your Digital Will
          </a>
          <!-- Required CTA -->
          <a href="signup.html" class="px-6 py-3.5 bg-gray-900 dark:bg-white text-white dark:text-gray-900 font-bold rounded-xl text-sm transition">
            Get Started
          </a>
          <!-- Required CTA -->
          <a href="#guide-chapters" class="px-6 py-3.5 border border-indigo-600 text-indigo-600 dark:text-indigo-400 hover:bg-indigo-50 font-bold rounded-xl text-sm transition flex items-center gap-2">
            <i class="fa-solid fa-compass"></i> Explore Digital Legacy Planning
          </a>
        </div>
      </div>
    </div>
    </section>

    <!-- Main Content & Chapters -->
    <section class="py-16 lg:py-24 bg-white dark:bg-gray-900" id="guide-chapters">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-16">
        
        <!-- Checklist Section -->
        <div class="bg-gray-50 dark:bg-gray-950 p-8 sm:p-12 rounded-3xl border border-gray-200 dark:border-gray-800" id="checklist">
          <div class="max-w-3xl space-y-4 mb-8">
            <span class="text-xs font-bold text-indigo-600 dark:text-indigo-400 uppercase tracking-wider">Free Practical Tool</span>
            <h2 class="font-heading text-3xl font-bold text-gray-900 dark:text-white">The Comprehensive Digital Asset Checklist</h2>
            <p class="text-gray-600 dark:text-gray-400 text-sm">
              Use this checklist to ensure no category of your modern digital life is overlooked.
            </p>
          </div>

          <div class="grid md:grid-cols-2 lg:grid-cols-3 gap-6 text-sm">
            <div class="p-6 bg-white dark:bg-gray-900 rounded-2xl border border-gray-200 dark:border-gray-800 space-y-3">
              <h4 class="font-bold text-gray-900 dark:text-white flex items-center gap-2"><i class="fa-solid fa-landmark text-indigo-600"></i> Financial & Banking</h4>
              <ul class="text-xs text-gray-600 dark:text-gray-400 space-y-2">
                <li>&bull; Primary Checking & Savings Portals</li>
                <li>&bull; Brokerages (Vanguard, Robinhood, Schwab)</li>
                <li>&bull; Health Savings Accounts (HSA)</li>
                <li>&bull; PayPal, Venmo, CashApp Balances</li>
              </ul>
            </div>

            <div class="p-6 bg-white dark:bg-gray-900 rounded-2xl border border-gray-200 dark:border-gray-800 space-y-3">
              <h4 class="font-bold text-gray-900 dark:text-white flex items-center gap-2"><i class="fa-brands fa-bitcoin text-amber-500"></i> Crypto & Web3</h4>
              <ul class="text-xs text-gray-600 dark:text-gray-400 space-y-2">
                <li>&bull; Centralized Exchanges (Coinbase, Kraken)</li>
                <li>&bull; Non-Custodial Hardware Wallets (Ledger, Trezor)</li>
                <li>&bull; Seed Phrase Recovery Protocol</li>
                <li>&bull; ENS Domains & Smart Contract Assets</li>
              </ul>
            </div>

            <div class="p-6 bg-white dark:bg-gray-900 rounded-2xl border border-gray-200 dark:border-gray-800 space-y-3">
              <h4 class="font-bold text-gray-900 dark:text-white flex items-center gap-2"><i class="fa-solid fa-cloud text-blue-500"></i> Media & Archives</h4>
              <ul class="text-xs text-gray-600 dark:text-gray-400 space-y-2">
                <li>&bull; Apple iCloud & Google Photos Archives</li>
                <li>&bull; Dropbox / OneDrive Personal Files</li>
                <li>&bull; Video & Audio Family Recordings</li>
                <li>&bull; Personal Blogs & Digital Writing</li>
              </ul>
            </div>
          </div>
        </div>

        <!-- Legal Explainer Section -->
        <div class="grid lg:grid-cols-2 gap-12 items-center" id="legal">
          <div class="space-y-6">
            <span class="text-xs font-bold text-indigo-600 dark:text-indigo-400 uppercase tracking-wider">Statutory Framework</span>
            <h2 class="font-heading text-3xl font-bold text-gray-900 dark:text-white">
              Understanding RUFADAA & Your Rights
            </h2>
            <p class="text-gray-600 dark:text-gray-400 text-sm leading-relaxed">
              The Revised Uniform Fiduciary Access to Digital Assets Act (RUFADAA) has been enacted in nearly all 50 US states. Under RUFADAA, an online tool (like LegacyVault) takes <strong>first legal priority</strong> over general language in a traditional paper will.
            </p>
            <p class="text-gray-600 dark:text-gray-400 text-sm leading-relaxed">
              If your will simply says "I leave all my property to my spouse," tech providers can legally refuse to disclose emails or account contents under federal privacy laws (SCA 18 U.S.C. 2701). Using LegacyVault establishes explicit, legally recognized consent.
            </p>
            <div class="pt-2">
              <a href="digital-estate-planning.html" class="inline-flex items-center gap-2 px-6 py-3 bg-indigo-600 hover:bg-indigo-700 text-white font-bold rounded-xl text-xs transition">
                <i class="fa-solid fa-file-signature"></i> Create Your Digital Will
              </a>
            </div>
          </div>

          <div class="bg-gray-50 dark:bg-gray-800/40 p-8 rounded-3xl border border-gray-200 dark:border-gray-800 space-y-4" id="executor">
            <h3 class="font-bold text-xl text-gray-900 dark:text-white">The Digital Executor's Playbook</h3>
            <p class="text-xs text-gray-600 dark:text-gray-400 leading-relaxed">
              A 5-point checklist for named executors administering digital accounts:
            </p>
            <ol class="text-xs text-gray-600 dark:text-gray-400 space-y-3 list-decimal list-inside">
              <li><strong>Do not guess passwords:</strong> Multiple failed attempts can permanently wipe devices or trigger fraud lockouts.</li>
              <li><strong>Preserve physical devices:</strong> Keep smartphones and hardware security keys charged and safe.</li>
              <li><strong>Verify RUFADAA Authority:</strong> Present LegacyVault digital directives alongside the court appointment letters.</li>
              <li><strong>Halt Recurring Charges:</strong> Use credential access to cancel active auto-renewing subscriptions immediately.</li>
              <li><strong>Execute Memorialization:</strong> Convert eligible accounts (Facebook, Instagram) to memorial status per instructions.</li>
            </ol>
          </div>
        </div>

      </div>
    </section>

    <!-- SECTION 2: DIGITAL EXECUTOR PLAYBOOK (WITH IMAGE) -->
    <section class="py-20 bg-gray-50 dark:bg-gray-950 border-t border-b border-gray-200 dark:border-gray-800" id="executor-playbook">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        <div class="grid lg:grid-cols-12 gap-12 lg:gap-16 items-center">
          
          <!-- Image Column (5 cols) -->
          <div class="lg:col-span-5 relative group">
            <div class="relative rounded-3xl overflow-hidden shadow-2xl border border-gray-200/80 dark:border-gray-800 bg-gray-900">
              <img src="images/resource-executor-playbook.jpg" alt="Digital Executor Playbook and Legal Roadmap" class="w-full h-[420px] object-cover group-hover:scale-105 transition-transform duration-700">
              <div class="absolute inset-0 bg-gradient-to-t from-gray-950/90 via-gray-950/30 to-transparent"></div>
              
              <!-- Floating Executor Badge -->
              <div class="absolute bottom-6 left-6 right-6 p-4 rounded-2xl bg-white/95 dark:bg-gray-900/95 backdrop-blur-md border border-gray-200/80 dark:border-gray-700/80 shadow-xl space-y-2">
                <div class="flex items-center justify-between text-xs">
                  <span class="font-bold text-gray-900 dark:text-white flex items-center gap-2">
                    <i class="fa-solid fa-book-bookmark text-indigo-500"></i>
                    Executor Field Playbook
                  </span>
                  <span class="px-2 py-0.5 rounded bg-indigo-100 dark:bg-indigo-950/60 text-indigo-700 dark:text-indigo-400 font-bold text-[10px]">Edition 2026</span>
                </div>
                <p class="text-[11px] text-gray-500 dark:text-gray-400">
                  Step-by-step fiduciary roadmap for probate, asset release, and account memorialization.
                </p>
                <div class="pt-1 flex items-center justify-between text-[11px] text-emerald-600 dark:text-emerald-400 font-semibold">
                  <span><i class="fa-solid fa-circle-check text-xs mr-1"></i> CFAA Protected Protocol</span>
                  <span>Probate Ready</span>
                </div>
              </div>
            </div>
            <!-- Decorative Glow -->
            <div class="absolute -bottom-6 -right-6 w-48 h-48 bg-indigo-500/10 rounded-full blur-2xl pointer-events-none"></div>
          </div>

          <!-- Content Column (7 cols) -->
          <div class="lg:col-span-7 space-y-6">
            <div class="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-indigo-100 dark:bg-indigo-900/40 text-indigo-700 dark:text-indigo-300 text-xs font-bold">
              <i class="fa-solid fa-gavel"></i> Resource 01 • Fiduciary Procedures
            </div>
            <h2 class="font-heading text-3xl sm:text-4xl font-extrabold text-gray-900 dark:text-white tracking-tight">
              The Digital Executor Playbook: Post-Mortem Procedural Roadmap
            </h2>
            <p class="text-base text-gray-600 dark:text-gray-300 leading-relaxed">
              When an individual passes away, traditional executors often face a bewildering digital maze. Attempting to log into a deceased person's accounts without explicit statutory authority can violate federal anti-hacking laws (CFAA). This playbook details the precise 4-stage post-mortem roadmap.
            </p>

            <div class="grid sm:grid-cols-2 gap-4 pt-2">
              <div class="p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-1.5 shadow-sm">
                <div class="flex items-center gap-2 text-indigo-600 dark:text-indigo-400 font-bold text-sm">
                  <i class="fa-solid fa-file-medical"></i>
                  <h4>Stage 1: Verification Protocol</h4>
                </div>
                <p class="text-xs text-gray-500 dark:text-gray-400">Submit certified death certificates or trigger quorum consensus without exposing raw credentials.</p>
              </div>

              <div class="p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-1.5 shadow-sm">
                <div class="flex items-center gap-2 text-indigo-600 dark:text-indigo-400 font-bold text-sm">
                  <i class="fa-solid fa-hourglass-half"></i>
                  <h4>Stage 2: Veto Grace Period</h4>
                </div>
                <p class="text-xs text-gray-500 dark:text-gray-400">A mandatory 14-to-30 day dispute window ensures anti-premature release protections are respected.</p>
              </div>

              <div class="p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-1.5 shadow-sm">
                <div class="flex items-center gap-2 text-indigo-600 dark:text-indigo-400 font-bold text-sm">
                  <i class="fa-solid fa-key"></i>
                  <h4>Stage 3: Shard Decryption</h4>
                </div>
                <p class="text-xs text-gray-500 dark:text-gray-400">Assemble assigned cryptographic shards to access only the specific digital items designated to each heir.</p>
              </div>

              <div class="p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-1.5 shadow-sm">
                <div class="flex items-center gap-2 text-indigo-600 dark:text-indigo-400 font-bold text-sm">
                  <i class="fa-solid fa-box-archive"></i>
                  <h4>Stage 4: Account Sunset</h4>
                </div>
                <p class="text-xs text-gray-500 dark:text-gray-400">Execute instructions: formal account memorialization, archival download, or permanent zero-trace deletion.</p>
              </div>
            </div>

            <div class="pt-2">
              <a href="signup.html" class="inline-flex items-center gap-2 text-sm font-bold text-indigo-600 dark:text-indigo-400 hover:text-indigo-700 dark:hover:text-indigo-300">
                <span>Download Printable Executor Checklist (PDF)</span>
                <i class="fa-solid fa-download text-xs"></i>
              </a>
            </div>
          </div>

        </div>

      </div>
    </section>

    <!-- SECTION 3: BIG TECH INACTIVITY POLICIES (WITH IMAGE) -->
    <section class="py-20 bg-white dark:bg-gray-900" id="tech-policies">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        <div class="grid lg:grid-cols-12 gap-12 lg:gap-16 items-center">
          
          <!-- Content Column (7 cols) -->
          <div class="lg:col-span-7 space-y-6 order-2 lg:order-1">
            <div class="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-blue-100 dark:bg-blue-950/60 text-blue-700 dark:text-blue-300 text-xs font-bold border border-blue-200 dark:border-blue-800/60">
              <i class="fa-solid fa-cloud-bolt"></i> Resource 02 • Cloud Provider Matrix
            </div>
            <h2 class="font-heading text-3xl sm:text-4xl font-extrabold text-gray-900 dark:text-white tracking-tight">
              Global Cloud Inactivity Policies: Google, Apple, Microsoft & Meta
            </h2>
            <p class="text-base text-gray-600 dark:text-gray-300 leading-relaxed">
              Every major technology ecosystem enforces vastly different terms of service regarding deceased user data. Without centralized instructions, providers will purge cloud photos, cancel email domains, or lock family members out permanently.
            </p>

            <div class="space-y-3.5">
              <div class="flex items-start gap-3.5 p-3.5 rounded-xl bg-gray-50 dark:bg-gray-800/40 border border-gray-100 dark:border-gray-800">
                <div class="w-8 h-8 rounded-lg bg-blue-600 text-white flex items-center justify-center font-bold text-xs flex-shrink-0 mt-0.5">
                  <i class="fa-brands fa-google"></i>
                </div>
                <div>
                  <h4 class="font-bold text-sm text-gray-900 dark:text-white">Google Inactive Account Manager (IAM)</h4>
                  <p class="text-xs text-gray-500 dark:text-gray-400 mt-0.5">Triggers after 3–18 months of inactivity. Shares selected Gmail, Drive, and Photos data with up to 10 contacts before complete deletion.</p>
                </div>
              </div>

              <div class="flex items-start gap-3.5 p-3.5 rounded-xl bg-gray-50 dark:bg-gray-800/40 border border-gray-100 dark:border-gray-800">
                <div class="w-8 h-8 rounded-lg bg-gray-900 dark:bg-white text-white dark:text-gray-900 flex items-center justify-center font-bold text-xs flex-shrink-0 mt-0.5">
                  <i class="fa-brands fa-apple"></i>
                </div>
                <div>
                  <h4 class="font-bold text-sm text-gray-900 dark:text-white">Apple Digital Legacy Contact Key</h4>
                  <p class="text-xs text-gray-500 dark:text-gray-400 mt-0.5">Requires a physical cryptographic QR key and death certificate. Grants access to iCloud backups, photos, and messages for 3 years.</p>
                </div>
              </div>

              <div class="flex items-start gap-3.5 p-3.5 rounded-xl bg-gray-50 dark:bg-gray-800/40 border border-gray-100 dark:border-gray-800">
                <div class="w-8 h-8 rounded-lg bg-sky-600 text-white flex items-center justify-center font-bold text-xs flex-shrink-0 mt-0.5">
                  <i class="fa-brands fa-microsoft"></i>
                </div>
                <div>
                  <h4 class="font-bold text-sm text-gray-900 dark:text-white">Microsoft Next of Kin Process</h4>
                  <p class="text-xs text-gray-500 dark:text-gray-400 mt-0.5">No automated tool. Requires formal legal subpoena or court order to release Outlook, OneDrive, and Xbox accounts.</p>
                </div>
              </div>
            </div>

            <!-- Notice Callout -->
            <div class="p-4 rounded-xl bg-indigo-50 dark:bg-indigo-950/40 border border-indigo-200 dark:border-indigo-800/60 text-xs text-indigo-800 dark:text-indigo-300 flex items-center gap-3">
              <i class="fa-solid fa-lightbulb text-base text-indigo-600 dark:text-indigo-400 flex-shrink-0"></i>
              <span>LegacyVault acts as your central meta-controller, organizing all platform keys and recovery tokens in one encrypted codicil.</span>
            </div>
          </div>

          <!-- Image Column (5 cols) -->
          <div class="lg:col-span-5 relative group order-1 lg:order-2">
            <div class="relative rounded-3xl overflow-hidden shadow-2xl border border-gray-200/80 dark:border-gray-800 bg-gray-900">
              <img src="images/resource-cloud-policies.jpg" alt="Global Cloud Inactivity Policies and Data Centers" class="w-full h-[420px] object-cover group-hover:scale-105 transition-transform duration-700">
              <div class="absolute inset-0 bg-gradient-to-t from-gray-950/90 via-gray-950/30 to-transparent"></div>
              
              <!-- Floating Cloud Matrix Badge -->
              <div class="absolute bottom-6 left-6 right-6 p-4 rounded-2xl bg-white/95 dark:bg-gray-900/95 backdrop-blur-md border border-gray-200/80 dark:border-gray-700/80 shadow-xl space-y-2">
                <div class="flex items-center gap-3">
                  <div class="w-10 h-10 rounded-xl bg-blue-600 text-white flex items-center justify-center font-bold text-base shadow-md">
                    <i class="fa-solid fa-cloud"></i>
                  </div>
                  <div>
                    <h4 class="font-bold text-sm text-gray-900 dark:text-white">Centralized Cloud Sync</h4>
                    <p class="text-[11px] text-gray-500">Apple, Google, Microsoft, Meta Unified</p>
                  </div>
                </div>
                <div class="pt-2 border-t border-gray-200 dark:border-gray-800 flex items-center justify-between text-[11px] text-gray-600 dark:text-gray-400">
                  <span class="flex items-center gap-1.5"><i class="fa-solid fa-check text-emerald-500"></i> No Data Loss</span>
                  <span class="flex items-center gap-1.5"><i class="fa-solid fa-check text-emerald-500"></i> Automatic Codicils</span>
                </div>
              </div>
            </div>
            <!-- Decorative Glow -->
            <div class="absolute -top-6 -left-6 w-48 h-48 bg-blue-500/10 rounded-full blur-2xl pointer-events-none"></div>
          </div>

        </div>

      </div>
    </section>

    <!-- SECTION 4: CRYPTOCURRENCY & HARDWARE WALLET SUCCESSION (WITH IMAGE) -->
    <section class="py-20 bg-gray-50 dark:bg-gray-950 border-t border-gray-200 dark:border-gray-800" id="crypto-succession">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-16">
        
        <div class="grid lg:grid-cols-12 gap-12 lg:gap-16 items-center">
          
          <!-- Image Column (5 cols) -->
          <div class="lg:col-span-5 relative group">
            <div class="relative rounded-3xl overflow-hidden shadow-2xl border border-gray-200/80 dark:border-gray-800 bg-gray-900">
              <img src="images/resource-crypto-succession.jpg" alt="Cryptocurrency and Hardware Wallet Succession Guide" class="w-full h-[440px] object-cover group-hover:scale-105 transition-transform duration-700">
              <div class="absolute inset-0 bg-gradient-to-t from-gray-950/90 via-gray-950/30 to-transparent"></div>
              
              <!-- Floating Crypto Safeguard Badge -->
              <div class="absolute bottom-6 left-6 right-6 p-4 rounded-2xl bg-white/95 dark:bg-gray-900/95 backdrop-blur-md border border-gray-200/80 dark:border-gray-700/80 shadow-xl space-y-2">
                <div class="flex items-center justify-between">
                  <span class="text-xs font-bold text-gray-900 dark:text-white flex items-center gap-2">
                    <i class="fa-brands fa-bitcoin text-amber-500"></i>
                    Web3 Inheritance Protocol
                  </span>
                  <span class="text-[10px] font-semibold px-2 py-0.5 rounded bg-amber-100 dark:bg-amber-950 text-amber-700 dark:text-amber-400">Zero Public Leak</span>
                </div>
                <p class="text-[11px] text-gray-500 dark:text-gray-400">
                  Hardware wallet PINs and BIP39 seed phrases sharded across trusted multi-sig contacts.
                </p>
                <div class="flex items-center gap-2 text-[10px] text-emerald-600 dark:text-emerald-400 font-semibold pt-1">
                  <i class="fa-solid fa-shield-halved"></i> Ledger & Trezor Verified Compatible
                </div>
              </div>
            </div>
            <!-- Decorative Glow -->
            <div class="absolute -bottom-6 -right-6 w-48 h-48 bg-amber-500/10 rounded-full blur-2xl pointer-events-none"></div>
          </div>

          <!-- Content Column (7 cols) -->
          <div class="lg:col-span-7 space-y-6">
            <div class="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-amber-100 dark:bg-amber-950/60 text-amber-700 dark:text-amber-300 text-xs font-bold border border-amber-200 dark:border-amber-800/60">
              <i class="fa-solid fa-coins"></i> Resource 03 • Web3 Succession
            </div>
            <h2 class="font-heading text-3xl sm:text-4xl font-extrabold text-gray-900 dark:text-white tracking-tight">
              Cryptocurrency & Hardware Wallet Succession Guide
            </h2>
            <p class="text-base text-gray-600 dark:text-gray-300 leading-relaxed">
              An estimated 4 million Bitcoins (over $250 billion) are permanently lost because deceased holders took private keys to the grave without leaving an accessible cryptographic path for heirs. This guide explains how to pass on Web3 wealth securely.
            </p>

            <div class="grid sm:grid-cols-3 gap-4 pt-2">
              <div class="p-4 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-2">
                <div class="w-10 h-10 rounded-xl bg-amber-100 dark:bg-amber-900/40 text-amber-600 dark:text-amber-400 flex items-center justify-center font-bold text-base">
                  <i class="fa-solid fa-key"></i>
                </div>
                <h4 class="font-bold text-sm text-gray-900 dark:text-white">Seed Splitting</h4>
                <p class="text-[11px] text-gray-500 dark:text-gray-400">Never write full 12/24 words in an unencrypted will. Use 2-of-3 Shamir threshold distribution.</p>
              </div>

              <div class="p-4 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-2">
                <div class="w-10 h-10 rounded-xl bg-amber-100 dark:bg-amber-900/40 text-amber-600 dark:text-amber-400 flex items-center justify-center font-bold text-base">
                  <i class="fa-solid fa-microchip"></i>
                </div>
                <h4 class="font-bold text-sm text-gray-900 dark:text-white">Hardware Walkthrough</h4>
                <p class="text-[11px] text-gray-500 dark:text-gray-400">Step-by-step video tutorials left for non-technical family members to safely connect Ledger or Trezor devices.</p>
              </div>

              <div class="p-4 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 space-y-2">
                <div class="w-10 h-10 rounded-xl bg-amber-100 dark:bg-amber-900/40 text-amber-600 dark:text-amber-400 flex items-center justify-center font-bold text-base">
                  <i class="fa-solid fa-building-columns"></i>
                </div>
                <h4 class="font-bold text-sm text-gray-900 dark:text-white">Exchange Codicils</h4>
                <p class="text-[11px] text-gray-500 dark:text-gray-400">Prepare formal estate claims for Coinbase, Kraken, and Binance custody accounts with designated beneficiary forms.</p>
              </div>
            </div>

            <div class="pt-2 flex flex-wrap gap-4 items-center">
              <a href="signup.html" class="px-6 py-3 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl text-sm font-bold shadow-md shadow-indigo-600/25 transition flex items-center gap-2">
                <span>Secure Crypto Inheritance Vault</span>
                <i class="fa-solid fa-arrow-right text-xs"></i>
              </a>
              <a href="digital-estate-planning.html" class="px-5 py-3 border border-gray-300 dark:border-gray-700 text-gray-700 dark:text-gray-300 hover:border-indigo-600 rounded-xl text-sm font-semibold transition">
                Create Digital Asset Codicil
              </a>
            </div>
          </div>

        </div>

      </div>
    </section>

"""

# Dictionary of all pages to write

# Contact Page Full Content
contact_main_content = """
    <!-- Contact Hero -->
    <section class="relative py-20 lg:py-28 bg-gradient-to-b from-indigo-50/70 via-white to-white dark:from-gray-950 dark:via-gray-900 dark:to-gray-900 border-b border-gray-200 dark:border-gray-800 overflow-hidden">
      <!-- Background Image: Bright, Crisp & High-Impact -->
      <div class="absolute inset-0 z-0 overflow-hidden pointer-events-none">
        <img src="images/hero-main.jpg" alt="LegacyVault Global Network" class="w-full h-full object-cover object-center opacity-90 dark:opacity-85 brightness-110 contrast-105 saturate-110 scale-105 transform">
        <div class="absolute inset-0 bg-gradient-to-b from-white/30 via-transparent to-white dark:from-gray-950/40 dark:via-transparent dark:to-gray-950"></div>
        <div class="absolute inset-0 opacity-15 dark:opacity-10 bg-[radial-gradient(#4f46e5_1px,transparent_1px)] [background-size:24px_24px]"></div>
      </div>
      <div class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <div class="text-center max-w-4xl mx-auto space-y-6 bg-white/85 dark:bg-gray-900/85 backdrop-blur-md p-8 sm:p-12 rounded-3xl border border-white/60 dark:border-gray-800 shadow-2xl">
        <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-indigo-100 dark:bg-indigo-900/40 text-indigo-700 dark:text-indigo-300 text-xs font-bold border border-indigo-200 dark:border-indigo-800/60">
          <span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
          <i class="fa-solid fa-headset text-xs"></i> 24/7 Estate Support & Legal Inquiries
        </div>
        
        <h1 class="font-heading text-4xl sm:text-5xl lg:text-6xl font-extrabold text-gray-900 dark:text-white tracking-tight leading-tight">
          Get in Touch with Our <span class="text-transparent bg-clip-text bg-gradient-to-r from-indigo-600 to-blue-500 dark:from-indigo-400 dark:to-blue-400">Legacy Specialists</span>
        </h1>
        
        <p class="text-lg sm:text-xl text-gray-600 dark:text-gray-300 max-w-3xl mx-auto leading-relaxed">
          Whether you're organizing your first digital estate plan, setting up multi-contact consensus keys, or need emergency assistance administering a loved one's vault, we are here to help.
        </p>

        <div class="flex flex-wrap justify-center gap-4 pt-2 text-xs font-semibold text-gray-500 dark:text-gray-400">
          <span class="flex items-center gap-1.5"><i class="fa-solid fa-clock text-indigo-500"></i> Average response: &lt;15 minutes</span>
          <span class="hidden sm:inline">&bull;</span>
          <span class="flex items-center gap-1.5"><i class="fa-solid fa-shield-halved text-emerald-500"></i> Encrypted communications</span>
          <span class="hidden sm:inline">&bull;</span>
          <span class="flex items-center gap-1.5"><i class="fa-solid fa-scale-balanced text-indigo-500"></i> Fiduciary & legal counsel team</span>
        </div>
      </div>
    </div>
    </section>

    <!-- SECTION 1: DETAILED CONTACT CARDS -->
    <section class="py-16 bg-white dark:bg-gray-900 border-b border-gray-100 dark:border-gray-800">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        <div class="text-center max-w-2xl mx-auto mb-12">
          <span class="text-xs font-bold text-indigo-600 dark:text-indigo-400 uppercase tracking-wider">Direct Access Channels</span>
          <h2 class="font-heading text-2xl sm:text-3xl font-bold text-gray-900 dark:text-white mt-1">Dedicated Support Departments</h2>
        </div>

        <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
          
          <!-- Card 1 -->
          <div class="bg-gray-50 dark:bg-gray-800/40 p-6 rounded-2xl border border-gray-200 dark:border-gray-800 space-y-4 hover:border-indigo-500 dark:hover:border-indigo-500 transition group">
            <div class="w-12 h-12 rounded-xl bg-indigo-600/10 text-indigo-600 dark:text-indigo-400 flex items-center justify-center text-xl font-bold group-hover:bg-indigo-600 group-hover:text-white transition">
              <i class="fa-solid fa-envelope"></i>
            </div>
            <div>
              <h3 class="font-bold text-lg text-gray-900 dark:text-white">General Inquiries</h3>
              <p class="text-xs text-gray-500 dark:text-gray-400 mt-1">Vault setup, features, billing and personal family plans.</p>
            </div>
            <div class="pt-2 border-t border-gray-200 dark:border-gray-700/60 text-sm">
              <a href="mailto:support@legacyvault.com" class="font-semibold text-indigo-600 dark:text-indigo-400 hover:underline break-all">support@legacyvault.com</a>
              <p class="text-[11px] text-gray-500 mt-0.5">Mon–Fri: 8:00 AM – 8:00 PM EST</p>
            </div>
          </div>

          <!-- Card 2 -->
          <div class="bg-gray-50 dark:bg-gray-800/40 p-6 rounded-2xl border border-gray-200 dark:border-gray-800 space-y-4 hover:border-indigo-500 dark:hover:border-indigo-500 transition group">
            <div class="w-12 h-12 rounded-xl bg-rose-600/10 text-rose-600 dark:text-rose-400 flex items-center justify-center text-xl font-bold group-hover:bg-rose-600 group-hover:text-white transition">
              <i class="fa-solid fa-triangle-exclamation"></i>
            </div>
            <div>
              <h3 class="font-bold text-lg text-gray-900 dark:text-white">Emergency Estate Desk</h3>
              <p class="text-xs text-gray-500 dark:text-gray-400 mt-1">Executor authorization, death verification, and access claims.</p>
            </div>
            <div class="pt-2 border-t border-gray-200 dark:border-gray-700/60 text-sm">
              <a href="mailto:estate-emergency@legacyvault.com" class="font-semibold text-rose-600 dark:text-rose-400 hover:underline break-all">estate-emergency@legacyvault.com</a>
              <p class="text-[11px] text-gray-500 mt-0.5">24/7/365 Continuous Monitoring</p>
            </div>
          </div>

          <!-- Card 3 -->
          <div class="bg-gray-50 dark:bg-gray-800/40 p-6 rounded-2xl border border-gray-200 dark:border-gray-800 space-y-4 hover:border-indigo-500 dark:hover:border-indigo-500 transition group">
            <div class="w-12 h-12 rounded-xl bg-indigo-600/10 text-indigo-600 dark:text-indigo-400 flex items-center justify-center text-xl font-bold group-hover:bg-indigo-600 group-hover:text-white transition">
              <i class="fa-solid fa-phone"></i>
            </div>
            <div>
              <h3 class="font-bold text-lg text-gray-900 dark:text-white">Telephone Concierge</h3>
              <p class="text-xs text-gray-500 dark:text-gray-400 mt-1">Direct voice assistance with our estate specialists.</p>
            </div>
            <div class="pt-2 border-t border-gray-200 dark:border-gray-700/60 text-sm">
              <a href="tel:+18005550199" class="font-semibold text-indigo-600 dark:text-indigo-400 hover:underline">+1 (800) 555-0199</a>
              <p class="text-[11px] text-gray-500 mt-0.5">Toll-Free USA & Canada</p>
            </div>
          </div>

          <!-- Card 4 -->
          <div class="bg-gray-50 dark:bg-gray-800/40 p-6 rounded-2xl border border-gray-200 dark:border-gray-800 space-y-4 hover:border-indigo-500 dark:hover:border-indigo-500 transition group">
            <div class="w-12 h-12 rounded-xl bg-indigo-600/10 text-indigo-600 dark:text-indigo-400 flex items-center justify-center text-xl font-bold group-hover:bg-indigo-600 group-hover:text-white transition">
              <i class="fa-solid fa-scale-balanced"></i>
            </div>
            <div>
              <h3 class="font-bold text-lg text-gray-900 dark:text-white">Legal & Attorney Team</h3>
              <p class="text-xs text-gray-500 dark:text-gray-400 mt-1">Probate attorneys, RUFADAA integration, and fiduciary partnerships.</p>
            </div>
            <div class="pt-2 border-t border-gray-200 dark:border-gray-700/60 text-sm">
              <a href="mailto:legal@legacyvault.com" class="font-semibold text-indigo-600 dark:text-indigo-400 hover:underline break-all">legal@legacyvault.com</a>
              <p class="text-[11px] text-gray-500 mt-0.5">Direct Counsel Inquiries</p>
            </div>
          </div>

        </div>

      </div>
    </section>

    <!-- SECTION 2: INTERACTIVE CONTACT FORM & GLOBAL LOCATIONS -->
    <section class="py-16 lg:py-24 bg-gray-50 dark:bg-gray-950">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        <div class="grid lg:grid-cols-12 gap-12 items-start">
          
          <!-- Contact Form (7 cols) -->
          <div class="lg:col-span-7 bg-white dark:bg-gray-900 p-8 sm:p-10 rounded-3xl border border-gray-200 dark:border-gray-800 shadow-xl space-y-6">
            <div>
              <span class="text-xs font-bold text-indigo-600 dark:text-indigo-400 uppercase tracking-wider">Send a Secure Message</span>
              <h2 class="font-heading text-2xl sm:text-3xl font-bold text-gray-900 dark:text-white mt-1">Contact Our Advisory Team</h2>
              <p class="text-sm text-gray-600 dark:text-gray-400 mt-1">
                Fill out the form below and an estate specialist will reach out within 1 business day.
              </p>
            </div>

            <form class="space-y-5" onsubmit="event.preventDefault(); const btn=this.querySelector('button[type=submit]'); btn.innerHTML='<i class=\"fa-solid fa-circle-check mr-2\"></i> Message Sent Successfully!'; btn.classList.remove('bg-indigo-600'); btn.classList.add('bg-emerald-600'); setTimeout(() => { btn.innerHTML='Send Message'; btn.classList.remove('bg-emerald-600'); btn.classList.add('bg-indigo-600'); this.reset(); }, 4000);">
              
              <div class="grid sm:grid-cols-2 gap-5">
                <div>
                  <label class="block text-xs font-bold text-gray-700 dark:text-gray-300 uppercase tracking-wider mb-2">Your Name *</label>
                  <input type="text" required placeholder="Alexander Vance" class="w-full px-4 py-3 rounded-xl border border-gray-300 dark:border-gray-700 bg-gray-50 dark:bg-gray-800 text-gray-900 dark:text-white focus:ring-2 focus:ring-indigo-500 focus:bg-white dark:focus:bg-gray-900 outline-none text-sm transition">
                </div>
                <div>
                  <label class="block text-xs font-bold text-gray-700 dark:text-gray-300 uppercase tracking-wider mb-2">Email Address *</label>
                  <input type="email" required placeholder="alexander@example.com" class="w-full px-4 py-3 rounded-xl border border-gray-300 dark:border-gray-700 bg-gray-50 dark:bg-gray-800 text-gray-900 dark:text-white focus:ring-2 focus:ring-indigo-500 focus:bg-white dark:focus:bg-gray-900 outline-none text-sm transition">
                </div>
              </div>

              <div class="grid sm:grid-cols-2 gap-5">
                <div>
                  <label class="block text-xs font-bold text-gray-700 dark:text-gray-300 uppercase tracking-wider mb-2">Phone Number</label>
                  <input type="tel" placeholder="+1 (555) 012-3456" class="w-full px-4 py-3 rounded-xl border border-gray-300 dark:border-gray-700 bg-gray-50 dark:bg-gray-800 text-gray-900 dark:text-white focus:ring-2 focus:ring-indigo-500 focus:bg-white dark:focus:bg-gray-900 outline-none text-sm transition">
                </div>
                <div>
                  <label class="block text-xs font-bold text-gray-700 dark:text-gray-300 uppercase tracking-wider mb-2">Inquiry Department *</label>
                  <select required class="w-full px-4 py-3 rounded-xl border border-gray-300 dark:border-gray-700 bg-gray-50 dark:bg-gray-800 text-gray-900 dark:text-white focus:ring-2 focus:ring-indigo-500 focus:bg-white dark:focus:bg-gray-900 outline-none text-sm transition">
                    <option value="planning">Digital Estate Planning Guidance</option>
                    <option value="vault">Password & Account Management Vault</option>
                    <option value="trusted">Trusted Contacts & Verification Grace Period</option>
                    <option value="executor">Emergency Executor Access Request</option>
                    <option value="legal">Attorney & Legal Partner Program</option>
                    <option value="other">General Technical Support</option>
                  </select>
                </div>
              </div>

              <div>
                <label class="block text-xs font-bold text-gray-700 dark:text-gray-300 uppercase tracking-wider mb-2">Subject *</label>
                <input type="text" required placeholder="Question about designating a secondary digital executor..." class="w-full px-4 py-3 rounded-xl border border-gray-300 dark:border-gray-700 bg-gray-50 dark:bg-gray-800 text-gray-900 dark:text-white focus:ring-2 focus:ring-indigo-500 focus:bg-white dark:focus:bg-gray-900 outline-none text-sm transition">
              </div>

              <div>
                <label class="block text-xs font-bold text-gray-700 dark:text-gray-300 uppercase tracking-wider mb-2">Message Details *</label>
                <textarea rows="5" required placeholder="Please provide any details about your estate planning questions, timeline, or specific digital assets..." class="w-full px-4 py-3 rounded-xl border border-gray-300 dark:border-gray-700 bg-gray-50 dark:bg-gray-800 text-gray-900 dark:text-white focus:ring-2 focus:ring-indigo-500 focus:bg-white dark:focus:bg-gray-900 outline-none text-sm transition"></textarea>
              </div>

              <div class="flex items-start gap-3 pt-1">
                <input type="checkbox" id="privacy-consent" required class="mt-1 rounded text-indigo-600 focus:ring-indigo-500">
                <label for="privacy-consent" class="text-xs text-gray-500 dark:text-gray-400 leading-relaxed">
                  I agree to have my inquiry processed under LegacyVault's strict Zero-Knowledge privacy principles and confidential client-fiduciary standards.
                </label>
              </div>

              <button type="submit" class="w-full py-4 bg-indigo-600 hover:bg-indigo-700 text-white font-bold rounded-xl transition shadow-lg shadow-indigo-600/30 text-base flex items-center justify-center gap-2">
                <span>Send Message</span>
                <i class="fa-solid fa-paper-plane text-sm"></i>
              </button>
            </form>
          </div>

          <!-- Office Details & Trust Info (5 cols) -->
          <div class="lg:col-span-5 space-y-6">
            
            <!-- Global HQ Card -->
            <div class="bg-white dark:bg-gray-900 p-6 sm:p-8 rounded-3xl border border-gray-200 dark:border-gray-800 shadow-md space-y-4">
              <div class="flex items-center gap-3 border-b border-gray-100 dark:border-gray-800 pb-4">
                <div class="w-10 h-10 rounded-xl bg-indigo-50 dark:bg-indigo-950 text-indigo-600 dark:text-indigo-400 flex items-center justify-center font-bold">
                  <i class="fa-solid fa-building-columns"></i>
                </div>
                <div>
                  <h3 class="font-bold text-lg text-gray-900 dark:text-white">Global Headquarters</h3>
                  <p class="text-xs text-gray-500">Financial District, New York</p>
                </div>
              </div>

              <div class="space-y-3 text-sm text-gray-600 dark:text-gray-300">
                <div class="flex items-start gap-3">
                  <i class="fa-solid fa-location-dot text-indigo-500 mt-1 flex-shrink-0"></i>
                  <span>One World Trade Center, Suite 4400<br>New York, NY 10007, United States</span>
                </div>
                <div class="flex items-center gap-3">
                  <i class="fa-solid fa-phone text-indigo-500 flex-shrink-0"></i>
                  <a href="tel:+18005550199" class="hover:text-indigo-600 font-semibold">+1 (800) 555-0199</a>
                </div>
                <div class="flex items-center gap-3">
                  <i class="fa-solid fa-envelope text-indigo-500 flex-shrink-0"></i>
                  <a href="mailto:ny-hq@legacyvault.com" class="hover:text-indigo-600">ny-hq@legacyvault.com</a>
                </div>
                <div class="flex items-center gap-3">
                  <i class="fa-solid fa-shield-halved text-emerald-500 flex-shrink-0"></i>
                  <span class="text-xs text-gray-500">Physical security clearance required for in-person consultations</span>
                </div>
              </div>
            </div>

            <!-- European Office Card -->
            <div class="bg-white dark:bg-gray-900 p-6 sm:p-8 rounded-3xl border border-gray-200 dark:border-gray-800 shadow-md space-y-4">
              <div class="flex items-center gap-3 border-b border-gray-100 dark:border-gray-800 pb-4">
                <div class="w-10 h-10 rounded-xl bg-indigo-50 dark:bg-indigo-950 text-indigo-600 dark:text-indigo-400 flex items-center justify-center font-bold">
                  <i class="fa-solid fa-landmark-flag"></i>
                </div>
                <div>
                  <h3 class="font-bold text-lg text-gray-900 dark:text-white">European Regulatory Office</h3>
                  <p class="text-xs text-gray-500">GDPR Compliance Hub, Brussels</p>
                </div>
              </div>

              <div class="space-y-3 text-sm text-gray-600 dark:text-gray-300">
                <div class="flex items-start gap-3">
                  <i class="fa-solid fa-location-dot text-indigo-500 mt-1 flex-shrink-0"></i>
                  <span>Boulevard du Jardin Botanique 20<br>1000 Brussels, Belgium</span>
                </div>
                <div class="flex items-center gap-3">
                  <i class="fa-solid fa-phone text-indigo-500 flex-shrink-0"></i>
                  <a href="tel:+442079460912" class="hover:text-indigo-600 font-semibold">+44 20 7946 0912</a>
                </div>
                <div class="flex items-center gap-3">
                  <i class="fa-solid fa-envelope text-indigo-500 flex-shrink-0"></i>
                  <a href="mailto:eu-privacy@legacyvault.com" class="hover:text-indigo-600">eu-privacy@legacyvault.com</a>
                </div>
              </div>
            </div>

            <!-- Emergency Dispatch Alert Box -->
            <div class="bg-gradient-to-tr from-indigo-900 to-gray-900 p-6 rounded-3xl text-white space-y-3 border border-indigo-800/60 shadow-xl">
              <div class="flex items-center gap-2.5 text-amber-400 font-bold text-sm">
                <i class="fa-solid fa-triangle-exclamation"></i>
                <span>Are You a Designated Executor?</span>
              </div>
              <p class="text-xs text-gray-300 leading-relaxed">
                If you are a designated trusted contact or court-appointed fiduciary requesting urgent release of an encrypted vault, please visit the emergency verification portal.
              </p>
              <a href="signup.html" class="inline-flex items-center gap-2 text-xs font-bold text-indigo-300 hover:text-white transition">
                <span>Access Executor Verification Center</span>
                <i class="fa-solid fa-arrow-right text-[10px]"></i>
              </a>
            </div>

          </div>

        </div>

      </div>
    </section>

    <!-- SECTION 3: INTERACTIVE MAP WITH OVERLAY -->
    <section class="w-full relative bg-gray-100 dark:bg-gray-800 border-t border-b border-gray-200 dark:border-gray-800">
      
      <!-- Interactive Google Map Embed -->
      <div class="w-full h-[450px] lg:h-[550px] relative z-0">
        <iframe 
          title="LegacyVault Global Headquarters Location"
          class="w-full h-full border-0 grayscale-[25%] contrast-[105%]"
          src="https://maps.google.com/maps?q=One%20World%20Trade%20Center,%20New%20York&t=&z=15&ie=UTF8&iwloc=&output=embed" 
          allowfullscreen="" 
          loading="lazy" 
          referrerpolicy="no-referrer-when-downgrade">
        </iframe>
      </div>

      <!-- Floating Map Info Badge -->
      <div class="absolute bottom-6 left-4 sm:left-8 z-10 max-w-sm w-full bg-white/95 dark:bg-gray-900/95 backdrop-blur-md p-6 rounded-2xl border border-gray-200/80 dark:border-gray-700/80 shadow-2xl space-y-3">
        <div class="flex items-center gap-3">
          <div class="w-9 h-9 rounded-xl bg-indigo-600 text-white flex items-center justify-center font-bold text-sm">
            <i class="fa-solid fa-location-dot"></i>
          </div>
          <div>
            <h4 class="font-bold text-sm text-gray-900 dark:text-white">LegacyVault Headquarters</h4>
            <p class="text-[11px] text-gray-500">One World Trade Center, Suite 4400</p>
          </div>
        </div>
        <p class="text-xs text-gray-600 dark:text-gray-400 leading-relaxed">
          Conveniently located near the World Trade Center Transportation Hub. Visitor check-in requires photo identification at Security Desk A.
        </p>
        <div class="pt-1 flex items-center justify-between">
          <a href="https://maps.google.com/?q=One+World+Trade+Center+New+York" target="_blank" rel="noopener noreferrer" class="text-xs font-bold text-indigo-600 dark:text-indigo-400 hover:underline flex items-center gap-1">
            <span>Get Directions in Google Maps</span>
            <i class="fa-solid fa-arrow-up-right-from-square text-[10px]"></i>
          </a>
          <span class="text-[10px] bg-emerald-100 dark:bg-emerald-950 text-emerald-700 dark:text-emerald-400 px-2 py-0.5 rounded font-semibold">Open Mon-Fri</span>
        </div>
      </div>

    </section>

    <!-- SECTION 4: EXPANDED, COMPREHENSIVE FAQ SECTION -->
    <section class="py-20 lg:py-28 bg-white dark:bg-gray-900" id="faq">
      <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 space-y-12">
        
        <div class="text-center space-y-3">
          <span class="text-xs font-bold text-indigo-600 dark:text-indigo-400 uppercase tracking-wider">Frequently Asked Questions</span>
          <h2 class="font-heading text-3xl sm:text-4xl font-bold text-gray-900 dark:text-white">
            Everything You Need to Know
          </h2>
          <p class="text-gray-600 dark:text-gray-400 text-sm sm:text-base">
            Detailed answers regarding our security architecture, trusted contact protocols, and digital estate administration.
          </p>
        </div>

        <!-- FAQ Accordion Items -->
        <div class="space-y-4">
          
          <!-- FAQ 1 -->
          <details class="group bg-gray-50 dark:bg-gray-800/40 p-6 rounded-2xl border border-gray-200 dark:border-gray-800 transition open:bg-indigo-50/40 dark:open:bg-indigo-950/20 open:border-indigo-200 dark:open:border-indigo-800">
            <summary class="w-full flex justify-between items-center gap-4 text-left cursor-pointer list-none [&::-webkit-details-marker]:hidden">
              <span class="font-bold text-base sm:text-lg text-gray-900 dark:text-white flex items-center gap-3">
                <i class="fa-solid fa-shield-halved text-indigo-600 dark:text-indigo-400 text-base"></i>
                <span>How does Zero-Knowledge Encryption protect my passwords & digital assets?</span>
              </span>
              <i class="fa-solid fa-chevron-down text-sm text-gray-400 group-hover:text-indigo-600 transition group-open:rotate-180 flex-shrink-0"></i>
            </summary>
            <div class="mt-4 text-sm text-gray-600 dark:text-gray-300 leading-relaxed border-t border-gray-200 dark:border-gray-700/60 pt-4 space-y-2">
              <p>
                Zero-Knowledge architecture means that your master password is never transmitted across the network or stored on our servers. Your browser uses the <strong>Argon2id</strong> algorithm to generate a 256-bit AES encryption key locally on your device.
              </p>
              <p>
                All data is encrypted before it leaves your machine. Even if our cloud database were compromised or subpoenaed, attackers and third parties would only obtain mathematically indecipherable ciphertexts.
              </p>
            </div>
          </details>

          <!-- FAQ 2 -->
          <details class="group bg-gray-50 dark:bg-gray-800/40 p-6 rounded-2xl border border-gray-200 dark:border-gray-800 transition open:bg-indigo-50/40 dark:open:bg-indigo-950/20 open:border-indigo-200 dark:open:border-indigo-800">
            <summary class="w-full flex justify-between items-center gap-4 text-left cursor-pointer list-none [&::-webkit-details-marker]:hidden">
              <span class="font-bold text-base sm:text-lg text-gray-900 dark:text-white flex items-center gap-3">
                <i class="fa-solid fa-heart-pulse text-indigo-600 dark:text-indigo-400 text-base"></i>
                <span>How does the Dead Man's Switch / Inactivity Heartbeat prevent false alarms?</span>
              </span>
              <i class="fa-solid fa-chevron-down text-sm text-gray-400 group-hover:text-indigo-600 transition group-open:rotate-180 flex-shrink-0"></i>
            </summary>
            <div class="mt-4 text-sm text-gray-600 dark:text-gray-300 leading-relaxed border-t border-gray-200 dark:border-gray-700/60 pt-4 space-y-2">
              <p>
                Our protocol is designed with strict anti-premature release safeguards. If a periodic check-in goes unanswered or an access claim is initiated by a contact, a <strong>mandatory safety grace period</strong> (customizable from 14 to 60 days) begins immediately.
              </p>
              <p>
                During this grace period, multiple redundant notifications are sent via SMS, automated voice call, email, and push notifications to all your registered devices. You can abort the access request with a single tap if it is a false alarm.
              </p>
            </div>
          </details>

          <!-- FAQ 3 -->
          <details class="group bg-gray-50 dark:bg-gray-800/40 p-6 rounded-2xl border border-gray-200 dark:border-gray-800 transition open:bg-indigo-50/40 dark:open:bg-indigo-950/20 open:border-indigo-200 dark:open:border-indigo-800">
            <summary class="w-full flex justify-between items-center gap-4 text-left cursor-pointer list-none [&::-webkit-details-marker]:hidden">
              <span class="font-bold text-base sm:text-lg text-gray-900 dark:text-white flex items-center gap-3">
                <i class="fa-solid fa-scale-balanced text-indigo-600 dark:text-indigo-400 text-base"></i>
                <span>Is a Digital Will on LegacyVault legally valid under US & International Law?</span>
              </span>
              <i class="fa-solid fa-chevron-down text-sm text-gray-400 group-hover:text-indigo-600 transition group-open:rotate-180 flex-shrink-0"></i>
            </summary>
            <div class="mt-4 text-sm text-gray-600 dark:text-gray-300 leading-relaxed border-t border-gray-200 dark:border-gray-700/60 pt-4 space-y-2">
              <p>
                Yes. LegacyVault is engineered around the <strong>Revised Uniform Fiduciary Access to Digital Assets Act (RUFADAA)</strong>, enacted in nearly all 50 US states. Under RUFADAA Section 4, online estate tools hold the highest statutory legal priority—superseding general clauses in paper wills and overriding restrictive service provider terms of service.
              </p>
              <p>
                We provide an attorney-ready digital annex that can be physically appended to your Last Will & Testament or Living Trust.
              </p>
            </div>
          </details>

          <!-- FAQ 4 -->
          <details class="group bg-gray-50 dark:bg-gray-800/40 p-6 rounded-2xl border border-gray-200 dark:border-gray-800 transition open:bg-indigo-50/40 dark:open:bg-indigo-950/20 open:border-indigo-200 dark:open:border-indigo-800">
            <summary class="w-full flex justify-between items-center gap-4 text-left cursor-pointer list-none [&::-webkit-details-marker]:hidden">
              <span class="font-bold text-base sm:text-lg text-gray-900 dark:text-white flex items-center gap-3">
                <i class="fa-solid fa-users text-indigo-600 dark:text-indigo-400 text-base"></i>
                <span>Can I give different family members access to different accounts?</span>
              </span>
              <i class="fa-solid fa-chevron-down text-sm text-gray-400 group-hover:text-indigo-600 transition group-open:rotate-180 flex-shrink-0"></i>
            </summary>
            <div class="mt-4 text-sm text-gray-600 dark:text-gray-300 leading-relaxed border-t border-gray-200 dark:border-gray-700/60 pt-4 space-y-2">
              <p>
                Absolutely. You have total granular control. You can assign your spouse access to household utility and banking accounts, give your children access to family photo archives and personal video letters, while designating your attorney exclusively for tax portals and corporate contracts.
              </p>
              <p>
                Contacts only receive decryption keys for the specific items you have allocated to them.
              </p>
            </div>
          </details>

          <!-- FAQ 5 -->
          <details class="group bg-gray-50 dark:bg-gray-800/40 p-6 rounded-2xl border border-gray-200 dark:border-gray-800 transition open:bg-indigo-50/40 dark:open:bg-indigo-950/20 open:border-indigo-200 dark:open:border-indigo-800">
            <summary class="w-full flex justify-between items-center gap-4 text-left cursor-pointer list-none [&::-webkit-details-marker]:hidden">
              <span class="font-bold text-base sm:text-lg text-gray-900 dark:text-white flex items-center gap-3">
                <i class="fa-brands fa-bitcoin text-indigo-600 dark:text-indigo-400 text-base"></i>
                <span>How are cryptocurrency seed phrases and hardware wallets handled?</span>
              </span>
              <i class="fa-solid fa-chevron-down text-sm text-gray-400 group-hover:text-indigo-600 transition group-open:rotate-180 flex-shrink-0"></i>
            </summary>
            <div class="mt-4 text-sm text-gray-600 dark:text-gray-300 leading-relaxed border-t border-gray-200 dark:border-gray-700/60 pt-4 space-y-2">
              <p>
                We utilize <strong>Shamir's Secret Sharing (SSS)</strong>. A 12 or 24-word recovery seed can be cryptographically split into 3 mathematical shards with a 2-of-3 threshold requirement.
              </p>
              <p>
                One shard is held by your primary heir, one by your family attorney, and one in your encrypted LegacyVault. No single party can reconstruct your wallet seeds without quorum cooperation.
              </p>
            </div>
          </details>

          <!-- FAQ 6 -->
          <details class="group bg-gray-50 dark:bg-gray-800/40 p-6 rounded-2xl border border-gray-200 dark:border-gray-800 transition open:bg-indigo-50/40 dark:open:bg-indigo-950/20 open:border-indigo-200 dark:open:border-indigo-800">
            <summary class="w-full flex justify-between items-center gap-4 text-left cursor-pointer list-none [&::-webkit-details-marker]:hidden">
              <span class="font-bold text-base sm:text-lg text-gray-900 dark:text-white flex items-center gap-3">
                <i class="fa-solid fa-download text-indigo-600 dark:text-indigo-400 text-base"></i>
                <span>What happens if LegacyVault ever goes out of business?</span>
              </span>
              <i class="fa-solid fa-chevron-down text-sm text-gray-400 group-hover:text-indigo-600 transition group-open:rotate-180 flex-shrink-0"></i>
            </summary>
            <div class="mt-4 text-sm text-gray-600 dark:text-gray-300 leading-relaxed border-t border-gray-200 dark:border-gray-700/60 pt-4 space-y-2">
              <p>
                You are never locked into our cloud. At any time, you can export an offline encrypted JSON container accompanied by our open-source, client-side decryption tool (LegacyVault Escrow Kit).
              </p>
              <p>
                This standalone utility can run offline in any web browser without needing an internet connection or our backend servers.
              </p>
            </div>
          </details>

        </div>

        <!-- Still have questions footer banner -->
        <div class="bg-gray-50 dark:bg-gray-800/50 p-8 rounded-2xl border border-gray-200 dark:border-gray-800 text-center space-y-3">
          <h4 class="font-bold text-lg text-gray-900 dark:text-white">Still have questions about your digital estate?</h4>
          <p class="text-xs sm:text-sm text-gray-600 dark:text-gray-400 max-w-xl mx-auto">
            Our estate specialists are available for confidential consultations. Call toll-free or book an introductory video call.
          </p>
          <div class="pt-2 flex flex-wrap justify-center gap-3">
            <a href="tel:+18005550199" class="px-5 py-2.5 bg-indigo-600 hover:bg-indigo-700 text-white font-bold rounded-xl text-xs transition flex items-center gap-2">
              <i class="fa-solid fa-phone"></i> Call +1 (800) 555-0199
            </a>
            <a href="resources-guide.html" class="px-5 py-2.5 bg-white dark:bg-gray-900 border border-gray-300 dark:border-gray-700 hover:border-indigo-600 text-gray-700 dark:text-gray-300 font-semibold rounded-xl text-xs transition flex items-center gap-2">
              <i class="fa-solid fa-book-open text-indigo-600"></i> Read Digital Legacy Guide
            </a>
          </div>
        </div>

      </div>
    </section>
"""

pages_dict = {
    "index.html": ("Home", index_content),
    "contact.html": ("Contact & Support", contact_main_content),
    "digital-estate-planning.html": ("Digital Estate Planning", digital_estate_content),
    "password-account-management.html": ("Password & Account Management", password_content),
    "trusted-contacts.html": ("Trusted Contacts & Legacy Instructions", contacts_content),
    "security-privacy.html": ("Security & Privacy Architecture", security_content),
    "resources-guide.html": ("Resources & Digital Legacy Guide", resources_content)
}

for filename, (title, content) in pages_dict.items():
    full_html = wrap_html(title, content, filename)
    file_path = os.path.join(out_dir, filename)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Generated {filename}")

# Also update about.html, blog.html, contact.html, home2.html with the new header and footer
supporting_pages = ["about.html", "blog.html", "home2.html"]

for p in supporting_pages:
    f_path = os.path.join(out_dir, p)
    if os.path.exists(f_path):
        with open(f_path, "r", encoding="utf-8") as f:
            c = f.read()
        
        # Extract main content
        main_match = re.search(r'<main[^>]*>(.*?)</main>', c, re.DOTALL)
        if main_match:
            main_inner = main_match.group(1).strip()
            # determine page title
            title_match = re.search(r'<title>(.*?) \|', c)
            p_title = title_match.group(1) if title_match else p.replace(".html", "").capitalize()
            updated_html = wrap_html(p_title, main_inner, p)
            with open(f_path, "w", encoding="utf-8") as f:
                f.write(updated_html)
            print(f"Updated header and footer in {p}")

def generate_standalone_page(filename, title, content_html, is_overflow_hidden=False):
    overflow_class = "overflow-hidden" if is_overflow_hidden else ""
    return f"""<!DOCTYPE html>
<html lang="en" class="scroll-smooth" dir="ltr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | LegacyVault - Digital Estate & Password Legacy Service</title>
  <meta name="description" content="Secure, catalog, and legally transfer passwords, digital assets, and legacy instructions with LegacyVault.">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 512 512'%3E%3Crect width='512' height='512' rx='100' fill='%234f46e5' /%3E%3Cg transform='translate(128, 128) scale(0.5)' fill='%23ffffff'%3E%3Cpath d='M256 0c-14.7 0-28.7 6-39 16.7L42.5 197.3C15.3 225 0 263.6 0 304v96c0 61.9 50.1 112 112 112h144V0z' /%3E%3Cpath opacity='0.75' d='M256 0v512h144c61.9 0 112-50.1 112-112v-96c0-40.4-15.3-79-42.5-106.7L295 16.7C284.7 6 270.7 0 256 0z' /%3E%3C/g%3E%3C/svg%3E" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Outfit:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {{
      darkMode: 'class',
      theme: {{
        extend: {{
          fontFamily: {{
            sans: ['Inter', 'sans-serif'],
            heading: ['Outfit', 'sans-serif'],
          }},
          colors: {{
            indigo: {{
              50: '#eef2ff',
              100: '#e0e7ff',
              200: '#c7d2fe',
              300: '#a5b4fc',
              400: '#818cf8',
              500: '#6366f1',
              600: '#4f46e5',
              700: '#4338ca',
              800: '#3730a3',
              900: '#312e81',
              950: '#1e1b4b',
            }}
          }}
        }}
      }}
    }}
  </script>
  <link rel="stylesheet" href="styles.css">
</head>
<body class="bg-white dark:bg-gray-900 text-gray-900 dark:text-gray-100 font-sans min-h-screen transition-colors duration-300 {overflow_class}">
{content_html}
<script src="script.js"></script>
</body>
</html>"""

# Generate standalone pages without navbar and footers: login, signup, dashboard
try:
    with open(os.path.join(out_dir, "build.js"), "r", encoding="utf-8") as f:
        build_js = f.read()

    # Login
    login_m = re.search(r"'login\.html':\s*\{\s*title:\s*'Login',\s*hasHeaderFooter:\s*false,\s*content:\s*`(.*?)`\n\s*\},", build_js, re.DOTALL)
    if login_m:
        login_html = generate_standalone_page("login.html", "Login", login_m.group(1))
        with open(os.path.join(out_dir, "login.html"), "w", encoding="utf-8") as f:
            f.write(login_html)
        print("Generated login.html without navbar or footers")

    # Signup
    signup_m = re.search(r"'signup\.html':\s*\{\s*title:\s*'Signup',\s*hasHeaderFooter:\s*false,\s*content:\s*`(.*?)`\n\s*\},", build_js, re.DOTALL)
    if signup_m:
        signup_html = generate_standalone_page("signup.html", "Sign Up", signup_m.group(1))
        with open(os.path.join(out_dir, "signup.html"), "w", encoding="utf-8") as f:
            f.write(signup_html)
        print("Generated signup.html without navbar or footers")

    # Dashboard
    dash_m = re.search(r"'dashboard\.html':\s*\{\s*title:\s*'Dashboard',\s*hasHeaderFooter:\s*false,\s*content:\s*`(.*?)`\n\s*\}\n\};", build_js, re.DOTALL)
    if dash_m:
        dash_html = generate_standalone_page("dashboard.html", "Dashboard", dash_m.group(1), is_overflow_hidden=True)
        with open(os.path.join(out_dir, "dashboard.html"), "w", encoding="utf-8") as f:
            f.write(dash_html)
        print("Generated dashboard.html without navbar or footers")

except Exception as e:
    print(f"Error updating standalone pages: {e}")

print("Site generation complete!")
