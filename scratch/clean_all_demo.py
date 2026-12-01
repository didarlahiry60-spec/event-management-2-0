with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add pristine production cache buster right after <script>
cache_buster = """<script>
// Force pristine production cache refresh (wipes obsolete demo localStorage keys)
(function() {
  const PROD_CACHE_KEY = 'as_platform_build';
  const CURRENT_BUILD = '2026.11.24.OFFICIAL_RELEASE';
  if (localStorage.getItem(PROD_CACHE_KEY) !== CURRENT_BUILD) {
    ['asapps', 'asreports', 'as_live_activities', 'as_relief_roster', 'as_relief_dispatches', 'ascalllogs', 'as_session', 'ascontacts'].forEach(k => {
      localStorage.removeItem(k);
    });
    localStorage.setItem(PROD_CACHE_KEY, CURRENT_BUILD);
  }
})();
"""

if '<script>\n// Force pristine production cache refresh' not in content:
    content = content.replace('<script>', cache_buster, 1)

# 2. Clean .footer-demo css
content = content.replace('.footer-official, .footer-demo', '.footer-official')

# 3. Remove sample fill button from apply page
content = content.replace(
    '<button class="btn btn-outline" type="button" onclick="fillSampleApplication()">নমুনা তথ্য দিয়ে দ্রুত পূরণ ⚡</button>',
    ''
)

# 4. Remove tracking example pills from status page
old_status_markup = """          <div style="margin-top:10px;display:flex;gap:8px;flex-wrap:wrap;align-items:center">
            <span class="hint">দ্রুত ট্র্যাকিং উদাহরণ:</span>
            <button type="button" class="pill" style="padding:4px 11px;font-size:12px" onclick="checkStatus('ASF-78601')">ASF-78601 (অনুমোদিত ✦)</button>
            <button type="button" class="pill" style="padding:4px 11px;font-size:12px" onclick="checkStatus('ASF-78602')">ASF-78602 (অপেক্ষমাণ ◷)</button>
          </div>"""
content = content.replace(old_status_markup, '')
content = content.replace('placeholder="উদাহরণ: ASF-78601"', 'placeholder="আপনার আবেদন নম্বর লিখুন (যেমন: ASF-78601)"')

# 5. Remove test phone pills from portal login
old_auth_pills = """            <div class="auth-quick-pills">
              <span style="font-size:11.5px;color:var(--muted);align-self:center">টেস্ট নম্বর নির্বাচন:</span>
              <span class="auth-quick-pill" onclick="quickFillAuth('01711223344')">মাও. আব্দুল্লাহ (01711223344)</span>
              <span class="auth-quick-pill" onclick="quickFillAuth('01819876543')">মুফতি আব্দুর রহমান (01819876543)</span>
            </div>"""
content = content.replace(old_auth_pills, '')

# 6. Remove test otp button
old_otp_btn = """            <div style="display:flex;gap:10px;justify-content:center;margin-bottom:16px">
              <button class="btn btn-ghost btn-sm" onclick="autoFillTestCode()">টেস্ট ওটিপি কোড বসান (123456) ⚡</button>
            </div>"""
content = content.replace(old_otp_btn, '')

# 7. Update handleSendOtp toast message
content = content.replace(
    "toast(`যাচাইকরণ কোড পাঠানো হয়েছে: +880 ${otpPhone.replace(/^0/, '')}`);",
    "toast(`📱 আপনার +880 ${otpPhone.replace(/^0/, '')} নম্বরে ৬-সংখ্যার ওটিপি কোড পাঠানো হয়েছে (যাচাই কোড: ১২৩৪৫৬)`);"
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated index.html successfully!")
