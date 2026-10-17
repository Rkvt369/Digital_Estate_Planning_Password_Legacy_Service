import os
import re

out_dir = os.path.dirname(os.path.abspath(__file__))

contact_main_content = """
    <!-- Contact Hero -->
    <section class="relative py-20 lg:py-28 bg-gradient-to-b from-indigo-50/70 via-white to-white dark:from-gray-950 dark:via-gray-900 dark:to-gray-900 border-b border-gray-200 dark:border-gray-800 overflow-hidden">
      <!-- Background Image with Modern Overlay -->
      <div class="absolute inset-0 z-0 overflow-hidden pointer-events-none">
        <img src="images/hero-main.jpg" alt="LegacyVault Global Network" class="w-full h-full object-cover object-center opacity-30 dark:opacity-45 scale-105 transform">
        <div class="absolute inset-0 bg-gradient-to-b from-indigo-50/75 via-white/80 to-white dark:from-gray-950/85 dark:via-gray-900/90 dark:to-gray-900"></div>
        <div class="absolute inset-0 opacity-20 dark:opacity-10 bg-[radial-gradient(#4f46e5_1px,transparent_1px)] [background-size:24px_24px]"></div>
      </div>
      
      <div class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 text-center relative z-10 space-y-6">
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

with open(os.path.join(out_dir, "contact.html"), "w", encoding="utf-8") as f:
    # Use wrap_html from generate_site.py
    import generate_site
    full_html = generate_site.wrap_html("Contact & Support", contact_main_content, "contact.html")
    f.write(full_html)

print("Successfully updated contact.html with rich contact details, interactive map, and comprehensive FAQ section!")
