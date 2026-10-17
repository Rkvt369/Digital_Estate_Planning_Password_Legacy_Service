import os
import re

out_dir = os.path.dirname(os.path.abspath(__file__))

# Read build.js to get the clean dashboard code
with open(os.path.join(out_dir, "build.js"), "r", encoding="utf-8") as f:
    build_js = f.read()

# Extract dashboard content
dashboard_match = re.search(r"'dashboard\.html':\s*\{\s*title:\s*'Dashboard',\s*hasHeaderFooter:\s*false,\s*content:\s*`(.*?)`\n\s*\}\n\};", build_js, re.DOTALL)

if not dashboard_match:
    print("Could not find dashboard.html in build.js")
    exit(1)

dashboard_content = dashboard_match.group(1)

dashboard_html = f"""<!DOCTYPE html>
<html lang="en" class="scroll-smooth" dir="ltr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Dashboard | LegacyVault - Digital Estate & Password Legacy Service</title>
  <meta name="description" content="Manage your protected credentials, digital wills, assets, and designated legacy contacts in your LegacyVault dashboard.">
  
  <!-- Favicon -->
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 512 512'%3E%3Crect width='512' height='512' rx='100' fill='%234f46e5' /%3E%3Cg transform='translate(128, 128) scale(0.5)' fill='%23ffffff'%3E%3Cpath d='M256 0c-14.7 0-28.7 6-39 16.7L42.5 197.3C15.3 225 0 263.6 0 304v96c0 61.9 50.1 112 112 112h144V0z' /%3E%3Cpath opacity='0.75' d='M256 0v512h144c61.9 0 112-50.1 112-112v-96c0-40.4-15.3-79-42.5-106.7L295 16.7C284.7 6 270.7 0 256 0z' /%3E%3C/g%3E%3C/svg%3E" type="image/svg+xml">

  <!-- Google Fonts: Inter & Outfit -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Outfit:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  
  <!-- FontAwesome -->
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  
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
<body class="bg-white dark:bg-gray-900 text-gray-900 dark:text-gray-100 font-sans min-h-screen transition-colors duration-300 overflow-hidden">

{dashboard_content}

<script src="script.js"></script>
</body>
</html>"""

with open(os.path.join(out_dir, "dashboard.html"), "w", encoding="utf-8") as f:
    f.write(dashboard_html)

print("Successfully updated dashboard.html without navigation bar and footer!")
