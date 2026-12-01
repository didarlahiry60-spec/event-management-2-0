with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update Stats Bar (from CS 3-tier demo speak to real national impact numbers)
old_stats = """  <div class="stats">
    <div class="container">
      <div class="stat-grid">
        <div class="stat"><strong>০১</strong><span>কেন্দ্রীয় প্ল্যাটফর্ম</span></div>
        <div class="stat"><strong>০৩</strong><span>প্রধান স্তর (Public, Trainee, Admin)</span></div>
        <div class="stat"><strong>১০০%</strong><span>স্বয়ংক্রিয় স্ক্রিনিং</span></div>
        <div class="stat"><strong>২৪/৭</strong><span>ফলো-আপ ও লাইভ ফিড</span></div>
      </div>
    </div>
  </div>"""

new_stats = """  <div class="stats">
    <div class="container">
      <div class="stat-grid">
        <div class="stat"><strong>৪র্থ</strong><span>চলমান জাতীয় প্রশিক্ষণ ব্যাচ</span></div>
        <div class="stat"><strong>৬৪</strong><span>জেলায় সক্রিয় ইমাম নেটওয়ার্ক</span></div>
        <div class="stat"><strong>১০০%</strong><span>মেধাভিত্তিক স্বয়ংক্রিয় স্ক্রিনিং</span></div>
        <div class="stat"><strong>২৪/৭</strong><span>মাঠপর্যায়ের মনিটরিং ও ফলো-আপ</span></div>
      </div>
    </div>
  </div>"""

html = html.replace(old_stats, new_stats)

# 2. Remove Admin button from public navbar right area
old_nav_public = """    area.innerHTML = `
      <button class="btn btn-primary btn-sm" onclick="navigate('portal')">প্রশিক্ষণার্থী পোর্টাল ↗</button>
      <button class="btn btn-outline btn-sm" onclick="navigate('admin')" title="অ্যাডমিন কনসোল">🛡️ অ্যাডমিন</button>
      <button class="hamb" id="hamb" onclick="document.getElementById('navlinks').classList.toggle('open')" aria-label="মেনু খুলুন">☰</button>
    `;"""

new_nav_public = """    area.innerHTML = `
      <button class="btn btn-primary btn-sm" onclick="navigate('portal')">প্রশিক্ষণার্থী পোর্টাল ↗</button>
      <button class="hamb" id="hamb" onclick="document.getElementById('navlinks').classList.toggle('open')" aria-label="মেনু খুলুন">☰</button>
    `;"""

html = html.replace(old_nav_public, new_nav_public)

# 3. Replace all English Uppercase Kickers with pure, dignified Bengali
kicker_replacements = [
    ("pageBanner('EVENTS & WORKSHOPS'", "pageBanner('প্রশিক্ষণ ও কর্মশালা কর্মসূচি'"),
    ("pageBanner('EVENT APPLICATION & SCREENING'", "pageBanner('অনলাইন আবেদন ও মেধা মূল্যায়ন'"),
    ("pageBanner('APPLICATION & ADMIT PASS'", "pageBanner('আবেদন ট্র্যাকিং ও প্রবেশপত্র'"),
    ("pageBanner('TRAINEE PORTAL'", "pageBanner('প্রশিক্ষণার্থী ডিজিটাল পোর্টাল'"),
    ("pageBanner('PORTAL ACCESS'", "pageBanner('নিরাপদ পোর্টাল প্রবেশ'"),
    ("pageBanner('OPERATIONS DASHBOARD'", "pageBanner('কেন্দ্রীয় প্রশাসনিক কনসোল'"),
    ("pageBanner('KNOWLEDGE & INSIGHTS'", "pageBanner('ইসলামিক প্রবন্ধ ও দিকনির্দেশনা'"),
    ("pageBanner('MEDIA ARCHIVE'", "pageBanner('চিত্র ও ভিডিও আর্কাইভ'"),
    ("pageBanner('GET IN TOUCH'", "pageBanner('যোগাযোগ ও অনুসন্ধান'"),
    ("pageBanner('NOTICE BOARD'", "pageBanner('দাপ্তরিক বিজ্ঞপ্তি ও নোটিশ'"),
    ("pageBanner('KNOWLEDGE HUB'", "pageBanner('জ্ঞান ও প্রশিক্ষণ রিসোর্স'"),
    ("pageBanner('ABOUT THE PROJECT'", "pageBanner('আমাদের রূপকল্প ও পরিচিতি'"),
    ('<span class="kicker">FEATURED WORKSHOP & ADMISSIONS</span>', '<span class="kicker">চলমান বিশেষ কর্মশালা ও ভর্তি</span>'),
    ('<span class="kicker">EXPLORE EVENTS</span>', '<span class="kicker">প্রশিক্ষণ ও কর্মশালা কর্মসূচি</span>'),
    ('<span class="kicker">OUR PLATFORM</span>', '<span class="kicker">সমন্বিত ডিজিটাল সুবিধা</span>'),
    ('<span class="kicker">KNOWLEDGE & ARTICLES</span>', '<span class="kicker">শিক্ষণীয় ব্লগ ও চিন্তাধারা</span>'),
    ('<span class="kicker">MEDIA & UPDATES</span>', '<span class="kicker">মিডিয়া গ্যালারি ও ঘোষণা</span>'),
    ('<span class="kicker">TRAINEE ACCESS</span>', '<span class="kicker">প্রশিক্ষণার্থী পোর্টাল সেবা</span>'),
    ('<span class="kicker">PROJECT VISION & MISSION</span>', '<span class="kicker">আমাদের লক্ষ্য ও প্রাতিষ্ঠানিক ভিশন</span>'),
]

for old_k, new_k in kicker_replacements:
    html = html.replace(old_k, new_k)

# 4. Refine the Featured Candidate Pass Card into an authentic system preview with interactive search
old_pass_button = """                <button class="btn btn-light" style="width:100%; justify-content:center; margin-top:14px; background:#f3eee3; color:var(--forest); font-weight:700;" onclick="navigate('status', 'ASF-78601')">
                  প্রবেশপত্র ও সনদপত্র দেখুন ↗
                </button>"""

new_pass_button = """                <form onsubmit="navigate('status', (document.getElementById('homeQuickTrack')?.value || 'ASF-78601')); return false;" style="margin-top:14px;display:flex;gap:8px">
                  <input class="field" id="homeQuickTrack" placeholder="আবেদন নম্বর (যেমন: ASF-78601)" style="flex:1;font-size:13px;padding:8px 12px;background:rgba(255,255,255,0.92);border:1px solid #bdd7c4" value="ASF-78601">
                  <button class="btn btn-primary btn-sm" type="submit" style="white-space:nowrap;padding:8px 14px">যাচাই ↗</button>
                </form>"""

html = html.replace(old_pass_button, new_pass_button)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Demo vibe elimination pass applied successfully!")
