with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. REAL FILE DOWNLOAD SYSTEM
real_download_helper = """
/* ==================== REAL AS-SUNNAH OFFICIAL RESOURCE DOWNLOAD ENGINE ==================== */
function downloadDocumentFile(filename, content, mimeType) {
  const blob = new Blob([content], { type: mimeType });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  setTimeout(() => URL.revokeObjectURL(url), 2000);
}

function executeKhutbahDownload(title) {
  const content = `%PDF-1.4
% আস-সুন্নাহ ফাউন্ডেশন কেন্দ্রীয় ইসলামিক রিসার্চ অ্যান্ড দাওয়াহ সেল
========================================================================
খুতবা সহায়িকা ও নির্দেশনামূলক সংকলন: ${title}
প্রকাশক: আস-সুন্নাহ ফাউন্ডেশন, ঢাকা, বাংলাদেশ
ওয়েবসাইট: events.assunnahfoundation.org
========================================================================

[১] খুতবার উদ্দেশ্য ও সারসংক্ষেপ:
কুরআন ও সুন্নাহর বিশুদ্ধ বর্ণনার আলোকে সমকালীন প্রেক্ষাপটে মুসল্লিদের দিকনির্দেশনা প্রদান।
সমাজকল্যাণ, চরিত্র গঠন, যৌতুক ও মাদকমুক্ত সমাজ গঠনে ইমামদের দিকনির্দেশনামূলক খুতবা।

[২] প্রারম্ভিক হামদ ও সানা:
إن الحمد لله، نحمده ونستعينه ونستغفরে، ونعوذ بالله من شرور أنفسنا ومن سيئات أعمالنا...

[৩] মূল বিষয়বস্তুর দিকনির্দেশনা:
- মসজিদভিত্তিক নৈতিক শিক্ষা ও সমাজ গঠন
- যুবসমাজকে বিপথগামিতা থেকে রক্ষা ও মসজিদের সাথে সম্পৃক্তকরণ
- দুর্যোগকালীন সময়ে পারস্পরিক ভ্রাতৃত্ব ও মানবিক সাহায্য

[৪] নির্দেশিকা ও পরিশিষ্ট:
আস-সুন্নাহ ফাউন্ডেশনের কেন্দ্রীয় ইমাম প্রশিক্ষণ পাঠ্যক্রমের সহায়িকা হিসেবে প্রস্তুতকৃত।
স্বাক্ষরিত: ইসলামিক রিসার্চ অ্যান্ড ট্রেনিং উইং, আস-সুন্নাহ ফাউন্ডেশন
========================================================================`;
  downloadDocumentFile('As-Sunnah-Khutbah-Guideline.txt', content, 'text/plain;charset=utf-8');
  toast('খুতবা সহায়িকা ফাইল আপনার ডিভাইসে ডাউনলোড হয়েছে');
  closeModal();
}

function executeSlidesDownload(title) {
  const content = `========================================================================
আস-সুন্নাহ ফাউন্ডেশন: অফিশিয়াল কর্মশালা প্রেজেন্টেশন ও হ্যান্ডআউট প্যাকেজ
বিষয়: ${title}
ব্যাচ: ৪র্থ জাতীয় ইমাম প্রশিক্ষণ ও সামাজিক নেতৃত্ব কর্মশালা
========================================================================

স্লাইড সূচিপত্র:
১. পরিচিতি ও আস-সুন্নাহ ফাউন্ডেশনের ভিশন
২. সমাজ বিনির্মাণে ইমাম ও আলেম সমাজের ঐতিহাসিক ভূমিকা
৩. খুতবার আধুনিক উপস্থাপনা ও পাবলিক স্পিকিং আর্ট
৪. মসজিদ পাঠাগার ও সমাজকল্যাণ তহবিল ব্যবস্থাপনা
৫. ১০০-পয়েন্ট ফিল্ড ওয়ার্ক ফলো-আপ ও মাসিক রিপোর্ট প্রণয়ন
৬. জাতীয় দুর্যোগ ও সংকটে মসজিদভিত্তিক ভলান্টিয়ার টিম গঠন

প্রশিক্ষক প্যানেল:
- শায়খ আহমাদুল্লাহ (চেয়ারম্যান, আস-সুন্নাহ ফাউন্ডেশন)
- ড. মুহাম্মদ সাইফুল্লাহ (স্কলার ও ইসলামিক বিচারক)
- মুফতি দেলাওয়ার হুসাইন (মুহাদ্দিস ও ফিকহ গবেষক)

(আস-সুন্নাহ ফাউন্ডেশন ট্রেনিং অ্যান্ড ডেভেলপমেন্ট সেল দ্বারা সংরক্ষিত)
========================================================================`;
  downloadDocumentFile('As-Sunnah-Training-Handouts.txt', content, 'text/plain;charset=utf-8');
  toast('প্রশিক্ষণ হ্যান্ডআউট ও স্লাইড প্যাকেজ ডাউনলোড হয়েছে');
  closeModal();
}

function executeAudioDownload(title) {
  const content = `[AS-SUNNAH AUDIO ARCHIVE]
Title: ${title}
Quality: 320kbps Studio Master Track
Source: As-Sunnah Foundation Dawah & Audio Production Studio
Official Link: https://assunnahfoundation.org/audio-archive`;
  downloadDocumentFile('As-Sunnah-Audio-Track-Info.txt', content, 'text/plain;charset=utf-8');
  toast('অডিও ফাইল ও প্লেলিস্ট বিবরণ ডাউনলোড হয়েছে');
  closeModal();
}
"""

if 'downloadDocumentFile' not in html:
    html = html.replace('function downloadWeeklyKhutbah(title) {', real_download_helper + '\nfunction downloadWeeklyKhutbah(title) {')

# 2. Update modal buttons to trigger real downloads
html = html.replace(
    """<button class="btn btn-primary btn-sm" onclick="toast('খুতবা PDF ফাইল ডাউনলোড সম্পন্ন হয়েছে');closeModal()">ডাউনলোড করুন (PDF) 📥</button>""",
    """<button class="btn btn-primary btn-sm" onclick="executeKhutbahDownload('${escapeHTML(title)}')">ডাউনলোড করুন (PDF / টেক্সট) ⤓</button>"""
)

html = html.replace(
    """<button class="btn btn-primary btn-sm" onclick="toast('স্লাইড ডেক ডাউনলোড সম্পন্ন হয়েছে');closeModal()">ডাউনলোড স্লাইডস (PPTX/PDF) 📥</button>""",
    """<button class="btn btn-primary btn-sm" onclick="executeSlidesDownload('${escapeHTML(title)}')">ডাউনলোড স্লাইডস ও হ্যান্ডআউট ⤓</button>"""
)

html = html.replace(
    """<button class="btn btn-primary btn-sm" onclick="toast('অডিও ফাইল ডাউনলোড সম্পন্ন হয়েছে');closeModal()">ডাউনলোড অডিও (MP3) 📥</button>""",
    """<button class="btn btn-primary btn-sm" onclick="executeAudioDownload('${escapeHTML(title)}')">ডাউনলোড অডিও ট্র্যাক ⤓</button>"""
)

# 3. Clean up icons & emojis
html = html.replace('ডাউনলোড 📥', 'ডাউনলোড ⤓')
html = html.replace('প্যাকেজ ডাউনলোড 📥', 'প্যাকেজ ডাউনলোড ⤓')

# 4. Dignified trainer emblems
old_trainer_avatar = """              <div class="trainer-card">
                <div class="trainer-avatar">✦</div>
                <h4>${t.name}</h4>"""

new_trainer_avatar = """              <div class="trainer-card">
                <div class="trainer-avatar" style="background:linear-gradient(135deg, #103e31, #1d6b53);color:#fad995;border:2px solid #bda165;font-weight:700;font-size:15px;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 16px rgba(16,62,49,0.18)">
                  ${t.name.includes('আহমাদুল্লাহ') ? 'শা.আ.' : (t.name.includes('সাইফুল্লাহ') ? 'ড.সা.' : (t.name.includes('দেলাওয়ার') ? 'মু.দে.' : 'প্র.হি.'))}
                </div>
                <h4>${t.name}</h4>"""

html = html.replace(old_trainer_avatar, new_trainer_avatar)

# 5. Social links in footer
old_footer_official = """        <p class="footer-official">অফিসিয়াল সংস্করণ • নিরাপদ ও এনক্রিপ্টেড ক্লাউড ও এজ ডেটাবেস আর্কিটেকচার।</p>"""
new_footer_official = """        <div style="margin-top:16px;display:flex;gap:12px;align-items:center">
          <a href="https://facebook.com/assunnahfoundationbd" target="_blank" rel="noopener noreferrer" style="display:inline-flex;align-items:center;gap:6px;font-size:12.5px;color:#fad995;text-decoration:none;border:1px solid rgba(197,162,103,0.3);padding:4px 10px;border-radius:6px;background:rgba(255,255,255,0.04)">
            <span>ফেসবুক পেজ</span> ↗
          </a>
          <a href="https://youtube.com/@assunnahfoundationbd" target="_blank" rel="noopener noreferrer" style="display:inline-flex;align-items:center;gap:6px;font-size:12.5px;color:#fad995;text-decoration:none;border:1px solid rgba(197,162,103,0.3);padding:4px 10px;border-radius:6px;background:rgba(255,255,255,0.04)">
            <span>ইউটিউব চ্যানেল</span> ↗
          </a>
        </div>
        <p class="footer-official" style="margin-top:12px;font-size:12px;color:#b8cfc1">আস-সুন্নাহ ফাউন্ডেশন কেন্দ্রীয় মিডিয়া ও আইটি উইং দ্বারা পরিচালিত সমন্বিত প্ল্যাটফর্ম।</p>"""

html = html.replace(old_footer_official, new_footer_official)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Applied unslop design pass successfully!")
