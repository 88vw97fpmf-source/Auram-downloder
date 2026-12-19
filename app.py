<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>AURUM DL — Luxury Media Downloader</title>

  <!-- Tailwind CSS -->
  <script src="https://cdn.tailwindcss.com"></script>

  <!-- Google Fonts: Playfair Display & Plus Jakarta Sans -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap" rel="stylesheet" />

  <script>
    tailwind.config = {
      theme: {
        extend: {
          colors: {
            obsidian: '#09090b',
            onyx: '#0d0d0f',
            gold: {
              light: '#F5D77F',
              DEFAULT: '#D4AF37',
              dark: '#AA7C11',
            },
          },
          fontFamily: {
            serif: ['"Playfair Display"', 'Georgia', 'serif'],
            sans: ['"Plus Jakarta Sans"', 'system-ui', 'sans-serif'],
          },
          animation: {
            'pulse-slow': 'pulse 5s cubic-bezier(0.4, 0, 0.6, 1) infinite',
            'shimmer': 'shimmer 2.8s linear infinite',
          },
          keyframes: {
            shimmer: {
              '0%': { backgroundPosition: '-200% 0' },
              '100%': { backgroundPosition: '200% 0' },
            },
          },
        },
      },
    };
  </script>

  <style>
    /* Base Luxury Obsidian Styling */
    body {
      background-color: #09090b;
      color: #f4f4f5;
      font-family: 'Plus Jakarta Sans', system-ui, sans-serif;
      overflow-x: hidden;
    }

    /* Subtle Ambient Gold Background Glows */
    .ambient-glow {
      background:
        radial-gradient(circle at 50% -10%, rgba(212, 175, 55, 0.16), transparent 55%),
        radial-gradient(circle at 85% 35%, rgba(245, 215, 127, 0.06), transparent 45%),
        radial-gradient(circle at 15% 70%, rgba(170, 124, 17, 0.08), transparent 45%);
    }

    /* Metallic Gold Text Gradient */
    .text-gold-gradient {
      background: linear-gradient(135deg, #F5D77F 0%, #D4AF37 50%, #AA7C11 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
    }

    /* Metallic Gold Button Gradient */
    .btn-gold {
      background: linear-gradient(135deg, #F5D77F 0%, #D4AF37 50%, #AA7C11 100%);
      color: #09090b;
      box-shadow: 0 4px 20px -4px rgba(212, 175, 55, 0.45);
      transition: all 0.25s cubic-bezier(0.25, 0.46, 0.45, 0.94);
    }

    .btn-gold:hover {
      filter: brightness(1.08);
      box-shadow: 0 6px 28px -2px rgba(212, 175, 55, 0.65);
      transform: translateY(-1px);
    }

    .btn-gold:active {
      transform: translateY(0px) scale(0.98);
    }

    /* Dark Glassmorphism Card */
    .glass-card {
      background: linear-gradient(180deg, rgba(20, 20, 24, 0.78) 0%, rgba(13, 13, 15, 0.88) 100%);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      border: 1px solid rgba(212, 175, 55, 0.22);
      box-shadow: 0 20px 50px -20px rgba(0, 0, 0, 0.85), inset 0 1px 0 rgba(245, 215, 127, 0.12);
    }

    /* Input Focus Gold Glow */
    .input-glow:focus-within {
      border-color: rgba(245, 215, 127, 0.75);
      box-shadow: 0 0 0 3px rgba(212, 175, 55, 0.18), 0 0 35px -8px rgba(212, 175, 55, 0.45);
    }

    /* Active Platform Badge */
    .platform-active {
      border-color: rgba(245, 215, 127, 0.85) !important;
      background: rgba(212, 175, 55, 0.14) !important;
      color: #F5D77F !important;
      box-shadow: 0 0 20px -5px rgba(212, 175, 55, 0.5);
    }

    /* Custom Toggle Switch */
    .toggle-checkbox:checked + .toggle-label {
      background: linear-gradient(135deg, #F5D77F 0%, #D4AF37 60%, #AA7C11 100%);
      border-color: rgba(245, 215, 127, 0.8);
    }

    .toggle-checkbox:checked + .toggle-label .toggle-dot {
      transform: translateX(22px);
      background-color: #09090b;
    }

    /* Smooth Progress Bar Shimmer */
    .progress-shimmer {
      background: linear-gradient(90deg, #AA7C11 0%, #F5D77F 45%, #D4AF37 70%, #AA7C11 100%);
      background-size: 200% 100%;
      animation: shimmer 1.8s linear infinite;
    }
  </style>
</head>
<body class="ambient-glow min-h-screen flex flex-col selection:bg-gold/30 selection:text-gold-light">

  <!-- Toast Notification Container -->
  <div id="toast-container" class="fixed bottom-5 right-5 z-50 flex flex-col gap-3 pointer-events-none max-w-sm w-[calc(100%-2.5rem)]"></div>

  <!-- 1. HEADER -->
  <header class="sticky top-0 z-40 border-b border-gold/15 bg-obsidian/75 backdrop-blur-xl">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 h-20 flex items-center justify-between">
      <!-- Luxury Crown/Play SVG Brand Emblem -->
      <a href="#" class="flex items-center gap-3 group">
        <div class="relative w-11 h-11 rounded-xl bg-gradient-to-br from-gold-light/20 via-gold/10 to-transparent border border-gold/40 flex items-center justify-center shadow-lg shadow-gold/10 group-hover:border-gold-light/80 transition-all duration-300">
          <svg class="w-6 h-6" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <linearGradient id="aurumLogoGrad" x1="0" y1="0" x2="32" y2="32" gradientUnits="userSpaceOnUse">
                <stop stop-color="#F5D77F"/>
                <stop offset="0.5" stop-color="#D4AF37"/>
                <stop offset="1" stop-color="#AA7C11"/>
              </linearGradient>
            </defs>
            <!-- Crown Silhouette -->
            <path d="M5 11L10.5 15L16 7L21.5 15L27 11L24.5 23H7.5L5 11Z" stroke="url(#aurumLogoGrad)" stroke-width="1.8" stroke-linejoin="round" fill="url(#aurumLogoGrad)" fill-opacity="0.14"/>
            <!-- Embedded Play Triangle -->
            <path d="M14 15.5L20 18.5L14 21.5V15.5Z" fill="url(#aurumLogoGrad)"/>
            <!-- Crown Base Line -->
            <path d="M8 26H24" stroke="url(#aurumLogoGrad)" stroke-width="1.8" stroke-linecap="round"/>
          </svg>
        </div>
        <div class="flex flex-col leading-none">
          <span class="font-serif text-xl sm:text-2xl font-semibold tracking-wider text-gold-gradient">AURUM DL</span>
          <span class="text-[10px] tracking-[0.28em] uppercase text-zinc-400 mt-1">Signature Media</span>
        </div>
      </a>

      <!-- Navigation Links -->
      <nav class="hidden md:flex items-center gap-8 text-sm font-medium text-zinc-300">
        <a href="#downloader" class="hover:text-gold-light transition-colors">Downloader</a>
        <a href="#features" class="hover:text-gold-light transition-colors">Features</a>
        <a href="#developer-note" class="hover:text-gold-light transition-colors">API Guide</a>
      </nav>

      <!-- Subtle CTA / Status Pill -->
      <div class="flex items-center gap-2.5 px-3.5 py-1.5 rounded-full border border-gold/25 bg-gold/5 text-xs text-gold-light">
        <span class="w-2 h-2 rounded-full bg-gold animate-pulse"></span>
        <span class="hidden sm:inline font-medium tracking-wide">4K Engine Ready</span>
        <span class="sm:hidden font-medium">Preview</span>
      </div>
    </div>
  </header>

  <!-- MAIN CONTENT -->
  <main class="flex-1">

    <!-- 2. HERO SECTION -->
    <section id="downloader" class="pt-12 sm:pt-20 pb-14 px-4 sm:px-6 lg:px-8">
      <div class="max-w-4xl mx-auto text-center">
        <!-- Eyebrow Badge -->
        <div class="inline-flex items-center gap-2 px-4 py-1.5 rounded-full border border-gold/30 bg-gold/5 text-gold-light text-xs font-medium tracking-[0.2em] uppercase mb-6">
          <span>✦</span> No Watermark • 4K Ultra HD
        </div>

        <!-- Headline -->
        <h1 class="font-serif text-4xl sm:text-5xl lg:text-6xl font-semibold tracking-tight leading-[1.12] text-white">
          Download Videos in <br class="hidden sm:block" />
          <span class="text-gold-gradient italic">Pure Luxury Quality</span>
        </h1>

        <!-- Subtitle -->
        <p class="mt-5 text-base sm:text-lg text-zinc-400 max-w-2xl mx-auto font-light leading-relaxed">
          Paste any link from <span class="text-zinc-200 font-medium">YouTube</span>, <span class="text-zinc-200 font-medium">TikTok</span>, or <span class="text-zinc-200 font-medium">Instagram</span> to fetch pristine, watermark-free video or studio-grade MP3 audio in seconds.
        </p>

        <!-- Glowing Gold-Bordered Link Input Box -->
        <form id="fetch-form" class="mt-10 glass-card input-glow rounded-2xl p-2 sm:p-2.5 transition-all duration-300 border border-gold/30">
          <div class="flex flex-col sm:flex-row items-stretch sm:items-center gap-2.5">
            <!-- Link Icon + Input -->
            <div class="flex-1 flex items-center gap-3 px-3 sm:px-4 py-2.5 sm:py-0">
              <svg class="w-5 h-5 text-gold shrink-0" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M13.19 8.688a4.5 4.5 0 011.242 7.244l-4.5 4.5a4.5 4.5 0 01-6.364-6.364l1.757-1.757m13.35-.622l1.757-1.757a4.5 4.5 0 00-6.364-6.364l-4.5 4.5a4.5 4.5 0 001.242 7.244" />
              </svg>
              <input
                id="video-url-input"
                type="url"
                placeholder="Paste YouTube, TikTok, or Instagram link here..."
                autocomplete="off"
                class="w-full bg-transparent text-zinc-100 placeholder-zinc-500 text-sm sm:text-base focus:outline-none py-1.5"
              />
              <!-- Clear Button (hidden when empty) -->
              <button
                type="button"
                id="clear-btn"
                title="Clear link"
                class="hidden text-zinc-500 hover:text-zinc-200 transition-colors p-1"
              >
                <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12" />
                </svg>
              </button>
            </div>

            <!-- Action Buttons -->
            <div class="flex items-center gap-2">
              <button
                type="button"
                id="paste-btn"
                class="flex-1 sm:flex-none inline-flex items-center justify-center gap-1.5 px-4 py-3 rounded-xl border border-gold/30 bg-white/5 hover:bg-gold/10 text-gold-light text-sm font-medium transition-all cursor-pointer"
              >
                <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M15.666 3.888A2.25 2.25 0 0013.5 2.25h-3c-1.03 0-1.9.693-2.166 1.638m7.332 0c.055.194.084.4.084.612v0a.75.75 0 01-.75.75H9a.75.75 0 01-.75-.75v0c0-.212.03-.418.084-.612m7.332 0c.646.049 1.288.11 1.927.184 1.1.128 1.907 1.077 1.907 2.185V19.5a2.25 2.25 0 01-2.25 2.25H6.75A2.25 2.25 0 014.5 19.5V6.257c0-1.108.806-2.057 1.907-2.185a48.208 48.208 0 011.927-.184" />
                </svg>
                <span>Paste</span>
              </button>

              <button
                type="submit"
                id="fetch-btn"
                class="flex-1 sm:flex-none btn-gold inline-flex items-center justify-center gap-2 px-6 py-3 rounded-xl text-sm font-semibold tracking-wide cursor-pointer"
              >
                <span id="fetch-btn-text">Fetch Video</span>
                <svg id="fetch-btn-icon" class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M13.5 4.5L21 12m0 0l-7.5 7.5M21 12H3" />
                </svg>
                <svg id="fetch-spinner" class="hidden w-4 h-4 animate-spin" viewBox="0 0 24 24" fill="none">
                  <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="3"></circle>
                  <path class="opacity-90" fill="currentColor" d="M4 12a8 8 0 018-8v4a4 4 0 00-4 4H4z"></path>
                </svg>
              </button>
            </div>
          </div>
        </form>

        <!-- 3. SUPPORTED PLATFORM BADGES (Auto-highlight on URL paste) -->
        <div class="mt-6 flex flex-wrap items-center justify-center gap-3">
          <button type="button" data-sample="youtube" id="badge-youtube" class="platform-badge inline-flex items-center gap-2 px-4 py-2 rounded-full border border-zinc-800 bg-zinc-900/60 text-zinc-400 text-xs font-medium transition-all duration-300 hover:border-gold/40 hover:text-zinc-200 cursor-pointer">
            <svg class="w-4 h-4" viewBox="0 0 24 24" fill="currentColor">
              <path d="M23.5 6.2a3.02 3.02 0 00-2.12-2.14C19.52 3.55 12 3.55 12 3.55s-7.52 0-9.38.51A3.02 3.02 0 00.5 6.2C0 8.07 0 12 0 12s0 3.93.5 5.8a3.02 3.02 0 002.12 2.14c1.86.51 9.38.51 9.38.51s7.52 0 9.38-.51a3.02 3.02 0 002.12-2.14c.5-1.87.5-5.8.5-5.8s0-3.93-.5-5.8zM9.6 15.6V8.4l6.24 3.6-6.24 3.6z"/>
            </svg>
            <span>YouTube</span>
          </button>

          <button type="button" data-sample="tiktok" id="badge-tiktok" class="platform-badge inline-flex items-center gap-2 px-4 py-2 rounded-full border border-zinc-800 bg-zinc-900/60 text-zinc-400 text-xs font-medium transition-all duration-300 hover:border-gold/40 hover:text-zinc-200 cursor-pointer">
            <svg class="w-4 h-4" viewBox="0 0 24 24" fill="currentColor">
              <path d="M19.59 6.69a4.83 4.83 0 01-3.77-4.25V2h-3.45v13.67a2.89 2.89 0 01-5.2 1.74 2.89 2.89 0 012.31-4.64 2.93 2.93 0 01.88.13V9.4a6.84 6.84 0 00-1-.05A6.33 6.33 0 005 20.1a6.34 6.34 0 0010.86-4.43v-7a8.16 8.16 0 004.77 1.52v-3.4a4.85 4.85 0 01-1-.1z"/>
            </svg>
            <span>TikTok</span>
          </button>

          <button type="button" data-sample="instagram" id="badge-instagram" class="platform-badge inline-flex items-center gap-2 px-4 py-2 rounded-full border border-zinc-800 bg-zinc-900/60 text-zinc-400 text-xs font-medium transition-all duration-300 hover:border-gold/40 hover:text-zinc-200 cursor-pointer">
            <svg class="w-4 h-4" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zM12 0C8.741 0 8.333.014 7.053.072 2.695.272.273 2.69.073 7.052.014 8.333 0 8.741 0 12c0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98C8.333 23.986 8.741 24 12 24c3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98C15.668.014 15.259 0 12 0zm0 5.838a6.162 6.162 0 100 12.324 6.162 6.162 0 000-12.324zM12 16a4 4 0 110-8 4 4 0 010 8zm6.406-11.845a1.44 1.44 0 100 2.881 1.44 1.44 0 000-2.881z"/>
            </svg>
            <span>Instagram</span>
          </button>
        </div>

        <p class="mt-3 text-[11px] text-zinc-500">
          Tip: Click any platform badge above to load a sample preview URL.
        </p>
      </div>
    </section>

    <!-- 4. INTERACTIVE RESULT CARD (Preview / Simulated Mode) -->
    <section id="result-section" class="hidden px-4 sm:px-6 lg:px-8 pb-16">
      <div class="max-w-4xl mx-auto">
        <div class="glass-card rounded-3xl overflow-hidden border border-gold/30 p-5 sm:p-7 transition-all duration-500">
          <!-- Preview Mode Banner -->
          <div class="mb-5 flex items-center justify-between gap-3 px-3.5 py-2 rounded-xl bg-gold/10 border border-gold/25 text-xs text-gold-light">
            <div class="flex items-center gap-2">
              <svg class="w-4 h-4 shrink-0" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M11.25 11.25l.041-.02a.75.75 0 011.063.852l-.708 2.836a.75.75 0 001.063.853l.041-.021M21 12a9 9 0 11-18 0 9 9 0 0118 0zm-9-3.75h.008v.008H12V8.25z" />
              </svg>
              <span><strong>Preview Mode:</strong> Connect a live backend API (<code class="text-gold">yt-dlp</code> or <code class="text-gold">RapidAPI</code>) for real video extraction.</span>
            </div>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
            <!-- Thumbnail Preview -->
            <div class="md:col-span-5 relative rounded-2xl overflow-hidden border border-gold/25 bg-zinc-950 aspect-video group">
              <img
                id="result-thumb"
                src="https://placehold.co/640x360/121215/D4AF37?text=AURUM+PREVIEW"
                onerror="this.src='https://placehold.co/640x360/121215/D4AF37?text=AURUM+PREVIEW'"
                alt="Video Thumbnail"
                class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
              />
              <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-transparent to-black/20"></div>
              <!-- Platform Badge Overlay -->
              <span id="result-platform" class="absolute top-3 left-3 px-2.5 py-1 rounded-full bg-obsidian/80 backdrop-blur-md border border-gold/40 text-gold-light text-[11px] font-semibold tracking-wider uppercase">
                YouTube
              </span>
              <!-- Duration Overlay -->
              <span id="result-duration" class="absolute bottom-3 right-3 px-2 py-0.5 rounded-md bg-obsidian/85 text-zinc-100 text-xs font-medium">
                03:42
              </span>
            </div>

            <!-- Controls & Metadata -->
            <div class="md:col-span-7 flex flex-col gap-4">
              <div>
                <h2 id="result-title" class="font-serif text-xl sm:text-2xl font-semibold text-white leading-snug">
                  Midnight Monaco — Supercars & Champagne Gold
                </h2>
                <p id="result-author" class="text-xs text-zinc-400 mt-1">
                  Detected Source • Ready for lossless processing
                </p>
              </div>

              <!-- Quality Selector -->
              <div>
                <label class="block text-xs font-medium text-gold-light uppercase tracking-wider mb-2">
                  Select Quality
                </label>
                <div class="grid grid-cols-2 sm:grid-cols-4 gap-2" id="quality-selector">
                  <button type="button" data-quality="4K Ultra HD" data-size="148 MB" class="quality-btn px-3 py-2.5 rounded-xl border border-gold bg-gold/15 text-gold-light text-xs font-semibold transition-all cursor-pointer">
                    4K Ultra HD
                    <span class="block text-[10px] font-normal text-gold-light/70 mt-0.5">148 MB</span>
                  </button>
                  <button type="button" data-quality="1080p Full HD" data-size="64 MB" class="quality-btn px-3 py-2.5 rounded-xl border border-zinc-800 bg-zinc-900/70 text-zinc-300 text-xs font-semibold hover:border-gold/40 transition-all cursor-pointer">
                    1080p FHD
                    <span class="block text-[10px] font-normal text-zinc-500 mt-0.5">64 MB</span>
                  </button>
                  <button type="button" data-quality="720p HD" data-size="31 MB" class="quality-btn px-3 py-2.5 rounded-xl border border-zinc-800 bg-zinc-900/70 text-zinc-300 text-xs font-semibold hover:border-gold/40 transition-all cursor-pointer">
                    720p HD
                    <span class="block text-[10px] font-normal text-zinc-500 mt-0.5">31 MB</span>
                  </button>
                  <button type="button" data-quality="MP3 Audio" data-size="8.4 MB" class="quality-btn px-3 py-2.5 rounded-xl border border-zinc-800 bg-zinc-900/70 text-zinc-300 text-xs font-semibold hover:border-gold/40 transition-all cursor-pointer">
                    MP3 Audio
                    <span class="block text-[10px] font-normal text-zinc-500 mt-0.5">320 kbps</span>
                  </button>
                </div>
              </div>

              <!-- Without Watermark Toggle Switch -->
              <div class="flex items-center justify-between px-4 py-3 rounded-xl bg-obsidian/70 border border-zinc-800">
                <div>
                  <div class="text-sm font-medium text-zinc-100 flex items-center gap-2">
                    <span>Without Watermark</span>
                    <span class="px-1.5 py-0.5 rounded bg-gold/15 text-gold-light text-[10px] font-semibold">PRO</span>
                  </div>
                  <p class="text-[11px] text-zinc-500">Clean original video stream with zero logo overlay</p>
                </div>
                <div class="relative inline-flex items-center">
                  <input type="checkbox" id="watermark-toggle" class="toggle-checkbox sr-only" checked />
                  <label for="watermark-toggle" class="toggle-label w-12 h-6 rounded-full bg-zinc-800 border border-zinc-700 cursor-pointer transition-all duration-300 relative block">
                    <span class="toggle-dot w-4 h-4 rounded-full bg-zinc-300 absolute top-[3px] left-[3px] transition-transform duration-300"></span>
                  </label>
                </div>
              </div>

              <!-- 5. DOWNLOAD BUTTON + PROGRESS BAR -->
              <div class="pt-1">
                <button
                  type="button"
                  id="download-btn"
                  class="w-full btn-gold py-3.5 px-6 rounded-xl text-sm font-bold tracking-wide flex items-center justify-center gap-2 cursor-pointer"
                >
                  <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" d="M3 16.5v2.25A2.25 2.25 0 005.25 21h13.5A2.25 2.25 0 0021 18.75V16.5M16.5 12L12 16.5m0 0L7.5 12m4.5 4.5V3" />
                  </svg>
                  <span id="download-btn-text">Download 4K Ultra HD (No Watermark)</span>
                </button>

                <!-- Animated Progress Bar -->
                <div id="progress-wrapper" class="hidden mt-3">
                  <div class="flex items-center justify-between text-xs mb-1.5">
                    <span id="progress-status" class="text-gold-light font-medium">Preparing clean stream...</span>
                    <span id="progress-percent" class="text-zinc-300 font-semibold">0%</span>
                  </div>
                  <div class="w-full h-2.5 rounded-full bg-zinc-900 border border-gold/20 overflow-hidden">
                    <div id="progress-bar" class="h-full w-0 rounded-full progress-shimmer transition-all duration-150"></div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 6. FEATURES SECTION (4-Column Luxury Grid) -->
    <section id="features" class="py-16 px-4 sm:px-6 lg:px-8 border-t border-gold/10">
      <div class="max-w-6xl mx-auto">
        <div class="text-center mb-12">
          <p class="text-xs tracking-[0.26em] uppercase text-gold font-semibold">The Aurum Standard</p>
          <h2 class="font-serif text-3xl sm:text-4xl font-semibold text-white mt-2">
            Crafted for <span class="text-gold-gradient italic">Perfection</span>
          </h2>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
          <!-- Card 1 -->
          <div class="glass-card rounded-2xl p-6 hover:border-gold/50 transition-all duration-300 group">
            <div class="w-12 h-12 rounded-xl bg-gold/10 border border-gold/30 flex items-center justify-center text-gold-light mb-5 group-hover:scale-105 transition-transform">
              <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M9.813 15.904L9 18.75l-.813-2.846a4.5 4.5 0 00-3.09-3.09L2.25 12l2.846-.813a4.5 4.5 0 003.09-3.09L9 5.25l.813 2.846a4.5 4.5 0 003.09 3.09L15.75 12l-2.846.813a4.5 4.5 0 00-3.09 3.09z" />
              </svg>
            </div>
            <h3 class="font-serif text-lg font-semibold text-white">No Watermark</h3>
            <p class="text-sm text-zinc-400 mt-2 leading-relaxed">
              Automatically removes TikTok & Instagram watermarks for crystal-clear original playback.
            </p>
          </div>

          <!-- Card 2 -->
          <div class="glass-card rounded-2xl p-6 hover:border-gold/50 transition-all duration-300 group">
            <div class="w-12 h-12 rounded-xl bg-gold/10 border border-gold/30 flex items-center justify-center text-gold-light mb-5 group-hover:scale-105 transition-transform">
              <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M3.75 13.5l10.5-11.25L12 10.5h8.25L9.75 21.75 12 13.5H3.75z" />
              </svg>
            </div>
            <h3 class="font-serif text-lg font-semibold text-white">Ultra Fast</h3>
            <p class="text-sm text-zinc-400 mt-2 leading-relaxed">
              Optimized pipeline interface designed for rapid link detection and instant format selection.
            </p>
          </div>

          <!-- Card 3 -->
          <div class="glass-card rounded-2xl p-6 hover:border-gold/50 transition-all duration-300 group">
            <div class="w-12 h-12 rounded-xl bg-gold/10 border border-gold/30 flex items-center justify-center text-gold-light mb-5 group-hover:scale-105 transition-transform">
              <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M3.75 6A2.25 2.25 0 016 3.75h2.25A2.25 2.25 0 0110.5 6v2.25a2.25 2.25 0 01-2.25 2.25H6a2.25 2.25 0 01-2.25-2.25V6zM3.75 15.75A2.25 2.25 0 016 13.5h2.25a2.25 2.25 0 012.25 2.25V18a2.25 2.25 0 01-2.25 2.25H6A2.25 2.25 0 013.75 18v-2.25zM13.5 6a2.25 2.25 0 012.25-2.25H18A2.25 2.25 0 0120.25 6v2.25A2.25 2.25 0 0118 10.5h-2.25a2.25 2.25 0 01-2.25-2.25V6zM13.5 15.75a2.25 2.25 0 012.25-2.25H18a2.25 2.25 0 012.25 2.25V18A2.25 2.25 0 0118 20.25h-2.25A2.25 2.25 0 0113.5 18v-2.25z" />
              </svg>
            </div>
            <h3 class="font-serif text-lg font-semibold text-white">Multi-Platform</h3>
            <p class="text-sm text-zinc-400 mt-2 leading-relaxed">
              Seamless support for YouTube Videos & Shorts, TikTok clips, and Instagram Reels.
            </p>
          </div>

          <!-- Card 4 -->
          <div class="glass-card rounded-2xl p-6 hover:border-gold/50 transition-all duration-300 group">
            <div class="w-12 h-12 rounded-xl bg-gold/10 border border-gold/30 flex items-center justify-center text-gold-light mb-5 group-hover:scale-105 transition-transform">
              <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M9 12.75L11.25 15 15 9.75m-3-7.036A11.959 11.959 0 013.598 6 11.99 11.99 0 003 9.749c0 5.592 3.824 10.29 9 11.623 5.176-1.332 9-6.03 9-11.622 0-1.31-.21-2.571-.598-3.751h-.152c-3.196 0-6.1-1.248-8.25-3.285z" />
              </svg>
            </div>
            <h3 class="font-serif text-lg font-semibold text-white">Secure & Private</h3>
            <p class="text-sm text-zinc-400 mt-2 leading-relaxed">
              No account registration required. Your pasted URLs are handled cleanly with zero tracking.
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- 8. DEVELOPER API NOTE -->
    <section id="developer-note" class="pb-16 px-4 sm:px-6 lg:px-8">
      <div class="max-w-4xl mx-auto">
        <div class="glass-card rounded-2xl p-6 border border-gold/20">
          <div class="flex items-start gap-4">
            <div class="w-10 h-10 rounded-xl bg-gold/10 border border-gold/30 flex items-center justify-center text-gold shrink-0">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M17.25 6.75L22.5 12l-5.25 5.25m-10.5 0L1.5 12l5.25-5.25m7.5-3l-4.5 16.5" />
              </svg>
            </div>
            <div class="min-w-0 flex-1">
              <h3 class="font-serif text-lg font-semibold text-gold-light">Developer Integration Note</h3>
              <p class="text-sm text-zinc-400 mt-1.5 leading-relaxed">
                This frontend runs in <span class="text-zinc-200 font-medium">Preview / Simulation Mode</span>. To enable live downloads, replace the mock handler in <code class="px-1.5 py-0.5 rounded bg-zinc-900 text-gold-light text-xs">fetchVideoMetadata()</code> with a call to your backend endpoint (e.g., Node.js/Python server using <code class="text-zinc-200">yt-dlp</code> or a licensed RapidAPI service):
              </p>
              <pre class="mt-3 p-4 rounded-xl bg-obsidian border border-zinc-800 text-xs text-zinc-300 overflow-x-auto"><code>// Example backend API hook:
const res = await fetch('/api/extract', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ url, watermarkFree: isNoWatermark })
});
const data = await res.json(); // { title, thumbnail, duration, formats }</code></pre>
            </div>
          </div>
        </div>
      </div>
    </section>
  </main>

  <!-- FOOTER -->
  <footer class="border-t border-gold/15 bg-obsidian/90 py-8 px-4">
    <div class="max-w-6xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-zinc-500">
      <div class="flex items-center gap-2">
        <span class="font-serif text-sm text-gold-gradient font-semibold tracking-wider">AURUM DL</span>
        <span>•</span>
        <span>Luxury Video Downloader UI</span>
      </div>
      <p>Use responsibly & respect content creators' copyrights.</p>
    </div>
  </footer>

  <!-- INTERACTIVE JAVASCRIPT -->
  <script>
    (function () {
      const urlInput = document.getElementById('video-url-input');
      const clearBtn = document.getElementById('clear-btn');
      const pasteBtn = document.getElementById('paste-btn');
      const fetchForm = document.getElementById('fetch-form');
      const fetchBtn = document.getElementById('fetch-btn');
      const fetchBtnText = document.getElementById('fetch-btn-text');
      const fetchBtnIcon = document.getElementById('fetch-btn-icon');
      const fetchSpinner = document.getElementById('fetch-spinner');

      const badgeYouTube = document.getElementById('badge-youtube');
      const badgeTikTok = document.getElementById('badge-tiktok');
      const badgeInstagram = document.getElementById('badge-instagram');

      const resultSection = document.getElementById('result-section');
      const resultThumb = document.getElementById('result-thumb');
      const resultPlatform = document.getElementById('result-platform');
      const resultDuration = document.getElementById('result-duration');
      const resultTitle = document.getElementById('result-title');
      const resultAuthor = document.getElementById('result-author');

      const qualityButtons = document.querySelectorAll('.quality-btn');
      const watermarkToggle = document.getElementById('watermark-toggle');
      const downloadBtn = document.getElementById('download-btn');
      const downloadBtnText = document.getElementById('download-btn-text');
      const progressWrapper = document.getElementById('progress-wrapper');
      const progressBar = document.getElementById('progress-bar');
      const progressPercent = document.getElementById('progress-percent');
      const progressStatus = document.getElementById('progress-status');

      let selectedQuality = '4K Ultra HD';
      let isDownloading = false;

      const sampleData = {
        youtube: {
          url: 'https://www.youtube.com/watch?v=dQw4w9WgXcQ',
          platform: 'YouTube',
          title: 'Midnight Monaco — Supercars & Champagne Gold (4K HDR)',
          author: 'Aurum Cinema • 2.4M views',
          duration: '03:42',
          thumb: 'https://placehold.co/640x360/121215/D4AF37?text=YOUTUBE+4K+PREVIEW'
        },
        tiktok: {
          url: 'https://www.tiktok.com/@luxury/video/728391029384',
          platform: 'TikTok',
          title: 'Obsidian Watch Craftsmanship — Macro Edition',
          author: '@aurum.timepieces • HD Reel',
          duration: '00:58',
          thumb: 'https://placehold.co/640x360/121215/F5D77F?text=TIKTOK+NO+WATERMARK'
        },
        instagram: {
          url: 'https://www.instagram.com/reel/Cx92L8pAbCd/',
          platform: 'Instagram',
          title: 'Golden Hour Over Dubai Marina — Reels Cut',
          author: '@luxesave.studio • Reels',
          duration: '00:34',
          thumb: 'https://placehold.co/640x360/121215/D4AF37?text=INSTAGRAM+REEL+HD'
        }
      };

      // Toast Notification Utility
      function showToast(message, type = 'gold') {
        const container = document.getElementById('toast-container');
        const toast = document.createElement('div');
        const borderClass = type === 'error' ? 'border-red-500/50 text-red-200' : 'border-gold/50 text-gold-light';
        toast.className = `pointer-events-auto glass-card ${borderClass} rounded-xl px-4 py-3 text-sm font-medium shadow-2xl flex items-center gap-2.5 transform translate-y-4 opacity-0 transition-all duration-300`;
        toast.innerHTML = `
          <span class="w-2 h-2 rounded-full ${type === 'error' ? 'bg-red-400' : 'bg-gold'} shrink-0"></span>
          <span>${message}</span>
        `;
        container.appendChild(toast);
        requestAnimationFrame(() => {
          toast.classList.remove('translate-y-4', 'opacity-0');
        });
        setTimeout(() => {
          toast.classList.add('translate-y-2', 'opacity-0');
          setTimeout(() => toast.remove(), 300);
        }, 3400);
      }

      // Detect platform from URL and highlight badge
      function detectPlatform(url) {
        const lower = (url || '').toLowerCase();
        [badgeYouTube, badgeTikTok, badgeInstagram].forEach(b => b.classList.remove('platform-active'));

        if (lower.includes('youtube.com') || lower.includes('youtu.be')) {
          badgeYouTube.classList.add('platform-active');
          return 'youtube';
        }
        if (lower.includes('tiktok.com')) {
          badgeTikTok.classList.add('platform-active');
          return 'tiktok';
        }
        if (lower.includes('instagram.com')) {
          badgeInstagram.classList.add('platform-active');
          return 'instagram';
        }
        return null;
      }

      function updateDownloadLabel() {
        const wmText = watermarkToggle.checked ? ' (No Watermark)' : ' (Standard)';
        downloadBtnText.textContent = selectedQuality === 'MP3 Audio'
          ? 'Download MP3 Audio (320 kbps)'
          : `Download ${selectedQuality}${wmText}`;
      }

      // URL input listener
      urlInput.addEventListener('input', () => {
        clearBtn.classList.toggle('hidden', !urlInput.value.trim());
        detectPlatform(urlInput.value);
      });

      clearBtn.addEventListener('click', () => {
        urlInput.value = '';
        clearBtn.classList.add('hidden');
        detectPlatform('');
        urlInput.focus();
      });

      // Clipboard Paste button
      pasteBtn.addEventListener('click', async () => {
        try {
          if (navigator.clipboard && navigator.clipboard.readText) {
            const text = await navigator.clipboard.readText();
            if (text) {
              urlInput.value = text.trim();
              clearBtn.classList.remove('hidden');
              const detected = detectPlatform(urlInput.value);
              showToast(detected ? `Detected ${detected.toUpperCase()} link!` : 'Link pasted from clipboard.');
              return;
            }
          }
          showToast('Please paste the link manually using Ctrl+V / Cmd+V.', 'error');
        } catch (err) {
          showToast('Clipboard access blocked. Use Ctrl+V to paste.', 'error');
        }
      });

      // Sample platform badge clicks
      document.querySelectorAll('.platform-badge').forEach(btn => {
        btn.addEventListener('click', () => {
          const key = btn.getAttribute('data-sample');
          if (sampleData[key]) {
            urlInput.value = sampleData[key].url;
            clearBtn.classList.remove('hidden');
            detectPlatform(urlInput.value);
            showToast(`Loaded sample ${sampleData[key].platform} link.`);
          }
        });
      });

      // Fetch Video Metadata (Simulated Preview Mode)
      fetchForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const url = urlInput.value.trim();
        if (!url) {
          showToast('Please paste a YouTube, TikTok, or Instagram link first.', 'error');
          urlInput.focus();
          return;
        }

        const platformKey = detectPlatform(url) || 'youtube';
        const meta = sampleData[platformKey];

        // Loading state
        fetchBtn.disabled = true;
        fetchBtnText.textContent = 'Analyzing...';
        fetchBtnIcon.classList.add('hidden');
        fetchSpinner.classList.remove('hidden');

        setTimeout(() => {
          fetchBtn.disabled = false;
          fetchBtnText.textContent = 'Fetch Video';
          fetchBtnIcon.classList.remove('hidden');
          fetchSpinner.classList.add('hidden');

          // Populate Result Card
          resultPlatform.textContent = meta.platform;
          resultTitle.textContent = meta.title;
          resultAuthor.textContent = meta.author;
          resultDuration.textContent = meta.duration;
          resultThumb.src = meta.thumb;

          // Reset progress bar
          progressWrapper.classList.add('hidden');
          progressBar.style.width = '0%';
          progressPercent.textContent = '0%';
          updateDownloadLabel();

          resultSection.classList.remove('hidden');
          resultSection.scrollIntoView({ behavior: 'smooth', block: 'center' });
          showToast(`${meta.platform} preview ready for download.`);
        }, 750);
      });

      // Quality selector buttons
      qualityButtons.forEach(btn => {
        btn.addEventListener('click', () => {
          qualityButtons.forEach(b => {
            b.classList.remove('border-gold', 'bg-gold/15', 'text-gold-light');
            b.classList.add('border-zinc-800', 'bg-zinc-900/70', 'text-zinc-300');
          });
          btn.classList.add('border-gold', 'bg-gold/15', 'text-gold-light');
          btn.classList.remove('border-zinc-800', 'bg-zinc-900/70', 'text-zinc-300');
          selectedQuality = btn.getAttribute('data-quality');
          updateDownloadLabel();
        });
      });

      // Watermark toggle switch
      watermarkToggle.addEventListener('change', updateDownloadLabel);

      // Download Button with animated progress bar
      downloadBtn.addEventListener('click', () => {
        if (isDownloading) return;
        isDownloading = true;
        downloadBtn.disabled = true;
        progressWrapper.classList.remove('hidden');

        let progress = 0;
        const statusSteps = [
          'Connecting to extraction engine...',
          'Stripping watermark metadata...',
          `Encoding ${selectedQuality}...`,
          'Finalizing lossless stream...'
        ];

        const interval = setInterval(() => {
          progress += Math.floor(Math.random() * 14) + 6;
          if (progress >= 100) {
            progress = 100;
            clearInterval(interval);
            progressBar.style.width = '100%';
            progressPercent.textContent = '100%';
            progressStatus.textContent = 'Complete! (Preview simulation)';
            isDownloading = false;
            downloadBtn.disabled = false;
            showToast(`Preview download finished: ${selectedQuality}!`);
          } else {
            progressBar.style.width = `${progress}%`;
            progressPercent.textContent = `${progress}%`;
            const stepIndex = Math.min(Math.floor(progress / 28), statusSteps.length - 1);
            progressStatus.textContent = statusSteps[stepIndex];
          }
        }, 180);
      });
    })();
  </script>
</body>
</html>
