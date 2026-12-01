with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. CORE WHATSAPP & ROYAL INVITATION ENGINE FUNCTIONS
wa_engine_code = """
/* ==================== 12. WHATSAPP CHANNEL & ROYAL INVITATION ENGINE ==================== */
function getWhatsAppChannelLink() {
  return localStorage.getItem('as_whatsapp_channel') || 'https://whatsapp.com/channel/0029VaAssunnahFoundationOfficial';
}

function saveWhatsAppChannelLinkFromAdmin() {
  let inp = document.getElementById('adminWaChannelInput');
  let val = (inp ? inp.value : '').trim();
  if (!val) {
    toast('অনুগ্রহ করে সঠিক WhatsApp চ্যানেল লিংক প্রদান করুন');
    return;
  }
  localStorage.setItem('as_whatsapp_channel', val);
  toast('অফিসিয়াল WhatsApp চ্যানেল লিংক সফলভাবে সংরক্ষিত হয়েছে');
  adminPage('whatsapp');
}

function getEventWhatsAppCaption(eventId) {
  let e = EVENTS.find(x => x.id === eventId) || EVENTS[0];
  let chLink = getWhatsAppChannelLink();
  let base = window.location.origin + window.location.pathname;
  let applyLink = base + '#apply/' + e.id;
  
  return `📢 *আস-সুন্নাহ ফাউন্ডেশন: অফিশিয়াল প্রশিক্ষণ ও দাওয়াতপত্র*
━━━━━━━━━━━━━━━━━━━━
সম্মানিত খতিব, ইমাম ও আলেম সমাজ, আসসালামু আলাইকুম।

আস-সুন্নাহ ফাউন্ডেশনের কেন্দ্রীয় প্রশিক্ষণ উইংয়ের ব্যবস্থাপনায় আয়োজিত:
✨ *${e.title}*

📌 *কর্মশালার মূল বিবরণ:*
• বিষয়বস্তু: ${e.description}
• সুবিধা: ১০০% ফ্রি স্কলারশিপ ও পূর্ণাঙ্গ আবাসিক ব্যবস্থাপনা
• বাছাই পদ্ধতি: ১০০-পয়েন্ট মেধাভিত্তিক স্বয়ংক্রিয় স্ক্রিনিং
• সনদ: সফল অংশগ্রহণকারীদের জন্য অফিসিয়াল কিউআর সনদপত্র

🗓 *তারিখ:* ${e.date}
📍 *ভেন্যু:* ${e.place}
⏱ *সময়কাল:* ${e.duration || 'আবাসিক কর্মশালা'}

🔗 *অনলাইনে সরাসরি আবেদন ও স্ক্রিনিং:*
${applyLink}

📲 *বাছাই ফলাফল ও জরুরি নির্দেশনার জন্য অফিশিয়াল WhatsApp চ্যানেলে যুক্ত হোন:*
${chLink}
━━━━━━━━━━━━━━━━━━━━
_আস-সুন্নাহ ফাউন্ডেশন • জ্ঞান থেকে কর্মে, কল্যাণের পথে_`;
}

function shareEventToWhatsApp(eventId) {
  let caption = getEventWhatsAppCaption(eventId);
  let waUrl = 'https://api.whatsapp.com/send?text=' + encodeURIComponent(caption);
  window.open(waUrl, '_blank');
  toast('হোয়াটসঅ্যাপ ওপেন হচ্ছে...');
}

function copyEventCaption(eventId) {
  let caption = getEventWhatsAppCaption(eventId);
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(caption).then(() => {
      toast('📋 হোয়াটসঅ্যাপ ক্যাপশন কপি করা হয়েছে');
    }).catch(() => fallbackCopy(caption));
  } else {
    fallbackCopy(caption);
  }
  function fallbackCopy(text) {
    let ta = document.createElement('textarea');
    ta.value = text;
    document.body.appendChild(ta);
    ta.select();
    document.execCommand('copy');
    document.body.removeChild(ta);
    toast('📋 হোয়াটসঅ্যাপ ক্যাপশন কপি করা হয়েছে');
  }
}

function openInvitationCardModal(eventId) {
  let e = EVENTS.find(x => x.id === eventId) || EVENTS[0];
  let chLink = getWhatsAppChannelLink();
  let qrSvg = generateSVGQR('https://events.assunnahfoundation.org/#apply/' + e.id);
  let caption = getEventWhatsAppCaption(e.id);

  let modalHtml = `
    <div class="invitation-modal-wrap" style="padding:10px">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:16px;flex-wrap:wrap;gap:8px">
        <div>
          <span class="blog-tag" style="background:#eaf5ee;color:#103e31">অফিসিয়াল পাবলিকেশন • WhatsApp চ্যানেল রেডি</span>
          <h3 style="color:var(--forest);margin:6px 0 0;font-size:20px">রাজকীয় ইনভিটেশন কার্ড ও ক্যাপশন</h3>
        </div>
        <div style="display:flex;gap:8px">
          <button class="btn btn-outline btn-sm" onclick="window.print()">কার্ড প্রিন্ট ⎙</button>
          <button class="btn btn-primary btn-sm" style="background:#25D366;border-color:#25D366;color:#fff" onclick="shareEventToWhatsApp('${e.id}')">
            ১-ক্লিক হোয়াটসঅ্যাপে পোস্ট ↗
          </button>
        </div>
      </div>

      <!-- ROYAL INVITATION CARD (Visual Preview) -->
      <div class="royal-invite-card" id="royalInviteCard" style="background:linear-gradient(145deg, #0d3429, #134e3d);color:#fcfaf5;border:2px solid #bda165;outline:1px solid rgba(189,161,101,0.4);outline-offset:-6px;border-radius:18px;padding:32px 28px;position:relative;overflow:hidden;box-shadow:0 16px 40px rgba(10,40,30,0.35);margin-bottom:20px">
        <!-- Ornate Arch Top Background Watermark -->
        <div style="position:absolute;top:-50px;right:-50px;width:220px;height:220px;background:radial-gradient(circle, rgba(189,161,101,0.15) 0%, transparent 70%);border-radius:50%;pointer-events:none"></div>
        <div style="position:absolute;bottom:-60px;left:-40px;width:240px;height:240px;background:radial-gradient(circle, rgba(37,211,102,0.12) 0%, transparent 70%);border-radius:50%;pointer-events:none"></div>

        <div style="text-align:center;margin-bottom:20px;border-bottom:1px solid rgba(189,161,101,0.3);padding-bottom:16px">
          <div style="font-size:12.5px;letter-spacing:0.08em;color:#fad995;font-weight:700">✦ আস-সুন্নাহ ফাউন্ডেশন • কেন্দ্রীয় প্রশিক্ষণ ও দাওয়াহ উইং ✦</div>
          <h2 style="font-size:clamp(22px, 3vw, 32px);color:#ffffff;margin:10px 0 6px;line-height:1.3;font-weight:700">${escapeHTML(e.title)}</h2>
          <div style="display:inline-flex;align-items:center;gap:8px;background:rgba(189,161,101,0.2);border:1px solid rgba(189,161,101,0.45);padding:4px 14px;border-radius:20px;font-size:12.5px;color:#fad995">
            <span>✓ ১০০% ফ্রি স্কলারশিপ</span> • <span>৩ দিনব্যাপী আবাসিক কর্মশালা</span> • <span>১০০-পয়েন্ট স্ক্রিনিং</span>
          </div>
        </div>

        <div style="display:grid;grid-template-columns:1.6fr 1fr;gap:24px;align-items:center">
          <div>
            <div style="display:grid;gap:12px;font-size:14.5px">
              <div style="display:flex;gap:10px;align-items:flex-start">
                <span style="color:#fad995;font-size:16px">🗓</span>
                <div>
                  <strong style="color:#fad995;display:block;font-size:12px">প্রশিক্ষণের তারিখ:</strong>
                  <span>${e.date} (${e.duration || 'আবাসিক'})</span>
                </div>
              </div>
              <div style="display:flex;gap:10px;align-items:flex-start">
                <span style="color:#fad995;font-size:16px">📍</span>
                <div>
                  <strong style="color:#fad995;display:block;font-size:12px">ভেন্যু:</strong>
                  <span>${e.place}</span>
                </div>
              </div>
              <div style="display:flex;gap:10px;align-items:flex-start">
                <span style="color:#fad995;font-size:16px">👥</span>
                <div>
                  <strong style="color:#fad995;display:block;font-size:12px">অংশগ্রহণকারী:</strong>
                  <span>সারাদেশের ইমাম, খতিব ও মাদরাসা শিক্ষক</span>
                </div>
              </div>
            </div>

            <div style="margin-top:20px;padding-top:14px;border-top:1px dashed rgba(255,255,255,0.18);font-size:12px;color:#a8c6b3">
              আবেদন ও বাছাই প্রক্রিয়া সরাসরি ওয়েবসাইটে পরিচালিত হচ্ছে। উত্তীর্ণদের তালিকা ও প্রবেশপত্র পেতে অফিসিয়াল হোয়াটসঅ্যাপ চ্যানেলে যুক্ত থাকুন।
            </div>
          </div>

          <!-- QR Code Card Box -->
          <div style="background:#ffffff;color:#103e31;border-radius:14px;padding:16px;text-align:center;box-shadow:0 8px 24px rgba(0,0,0,0.25)">
            <div style="width:130px;height:130px;margin:0 auto 10px">
              ${qrSvg}
            </div>
            <strong style="display:block;font-size:13px;color:#103e31">সরাসরি আবেদন কিউআর</strong>
            <small style="display:block;font-size:11px;color:#516459;margin-top:2px">ক্যামেরা দিয়ে স্ক্যান করে ফরম পূরণ করুন</small>
            <div style="margin-top:8px;font-size:10.5px;color:#1d6b53;font-weight:700;word-break:break-all">events.assunnahfoundation.org</div>
          </div>
        </div>
      </div>

      <!-- READY-MADE WHATSAPP CAPTION -->
      <div style="background:#f4f9f6;border:1px solid #bdd7c4;border-radius:12px;padding:16px;margin-bottom:16px">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">
          <strong style="color:#103e31;font-size:14px">💬 প্রস্তুতকৃত হোয়াটসঅ্যাপ চ্যানেল ক্যাপশন</strong>
          <button class="btn btn-ghost btn-sm" onclick="copyEventCaption('${e.id}')">📋 টেক্সট কপি করুন</button>
        </div>
        <textarea id="captionTextArea_${e.id}" readonly style="width:100%;height:140px;font-family:inherit;font-size:13px;line-height:1.6;border:1px solid #d1e5d7;border-radius:8px;padding:10px;background:#ffffff;color:#23332d;resize:vertical">${caption}</textarea>
      </div>

      <!-- FOOTER ACTIONS -->
      <div style="display:flex;justify-content:space-between;align-items:center;border-top:1px solid var(--stroke);padding-top:14px;flex-wrap:wrap;gap:10px">
        <button class="btn btn-outline btn-sm" onclick="closeModal()">বন্ধ করুন</button>
        <div style="display:flex;gap:10px">
          <button class="btn btn-primary btn-sm" onclick="copyEventCaption('${e.id}')">ক্যাপশন কপি 📋</button>
          <button class="btn btn-primary btn-sm" style="background:#25D366;border-color:#25D366;color:#ffffff" onclick="shareEventToWhatsApp('${e.id}')">
            হোয়াটসঅ্যাপ চ্যানেলে পাঠান ↗
          </button>
        </div>
      </div>
    </div>
  `;

  openModal(modalHtml);
}
"""

if 'getWhatsAppChannelLink' not in html:
    html = html.replace('function renderNavRight() {', wa_engine_code + '\nfunction renderNavRight() {')

# 2. UPDATE TOP NAVBAR TO INCLUDE WHATSAPP PILL
old_nav_btn = """    area.innerHTML = `
      <button class="btn btn-primary btn-sm" onclick="navigate('portal')">প্রশিক্ষণার্থী পোর্টাল ↗</button>
      <button class="hamb" id="hamb" onclick="document.getElementById('navlinks').classList.toggle('open')" aria-label="মেনু খুলুন">☰</button>
    `;"""

new_nav_btn = """    area.innerHTML = `
      <a href="${getWhatsAppChannelLink()}" target="_blank" rel="noopener noreferrer" class="nav-wa-link" title="আস-সুন্নাহ অফিসিয়াল WhatsApp চ্যানেল" style="display:inline-flex;align-items:center;gap:6px;font-size:13.5px;font-weight:600;color:#0e5944;text-decoration:none;padding:6px 14px;border-radius:20px;background:#e5f7ed;border:1px solid #a3dfb9;transition:all 0.2s">
        <svg style="width:16px;height:16px;fill:#25D366" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.312.045-.698.071-2.023-.478-1.57-.65-2.56-2.261-2.637-2.366-.077-.105-.626-.833-.626-1.589 0-.756.396-1.127.536-1.282.14-.155.307-.193.41-.193.102 0 .205.001.294.006.096.005.224-.037.35.267.13.313.447 1.09.486 1.17.04.079.066.173.013.277-.052.105-.078.172-.156.262-.078.092-.164.204-.235.274-.078.077-.16.16-.068.318.092.158.408.673.876 1.09.602.535 1.11.7 1.268.779.158.078.25.066.343-.04.092-.107.397-.463.503-.621.105-.158.21-.131.353-.079.144.053.91.429 1.067.508.157.078.262.118.3.184.039.066.039.381-.105.786zM12 2C6.477 2 2 6.477 2 12c0 1.891.524 3.662 1.435 5.178L2 22l4.981-1.306C8.423 21.468 10.151 22 12 22c5.523 0 10-4.477 10-10S17.523 2 12 2z"/></svg>
        <span>WhatsApp চ্যানেল</span>
      </a>
      <button class="btn btn-primary btn-sm" onclick="navigate('portal')">প্রশিক্ষণার্থী পোর্টাল ↗</button>
      <button class="hamb" id="hamb" onclick="document.getElementById('navlinks').classList.toggle('open')" aria-label="মেনু খুলুন">☰</button>
    `;"""

html = html.replace(old_nav_btn, new_nav_btn)

# 3. UPDATE APPLICATION SUCCESS SCREEN WITH WHATSAPP ONBOARDING BUTTON
old_app_success = """      ${status === 'Selected' 
        ? `আপনার ডিজিটাল কিউআর প্রবেশপত্র প্রস্তুত হয়েছে! <button class="btn btn-primary btn-sm" style="margin-top:8px" onclick="navigate('status','${n}')">প্রবেশপত্র দেখুন ও ডাউনলোড করুন →</button>`
        : `আপনার আবেদনটি যাচাই পর্যায়ে রয়েছে। <button class="link-btn" onclick="navigate('status','${n}')">আবেদন অবস্থা দেখুন →</button>`}
    </div>"""

new_app_success = """      ${status === 'Selected' 
        ? `আপনার ডিজিটাল কিউআর প্রবেশপত্র প্রস্তুত হয়েছে! <button class="btn btn-primary btn-sm" style="margin-top:8px" onclick="navigate('status','${n}')">প্রবেশপত্র দেখুন ও ডাউনলোড করুন →</button>`
        : `আপনার আবেদনটি যাচাই পর্যায়ে রয়েছে। <button class="link-btn" onclick="navigate('status','${n}')">আবেদন অবস্থা দেখুন →</button>`}
    </div>

    <!-- IMAM WHATSAPP ONBOARDING BANNER -->
    <div style="margin-top:16px;padding:18px 20px;background:#f0faf3;border:1.5px solid #a3d9b5;border-radius:12px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:14px">
      <div>
        <strong style="color:#0f5132;font-size:15.5px;display:block">📢 ফলাফল, নোটিশ ও পরবর্তী আপডেট পেতে আস-সুন্নাহ চ্যানেলে যুক্ত থাকুন</strong>
        <span style="font-size:13.5px;color:#2f5d44">বাছাইকৃতদের তালিকা ও ভেন্যু নির্দেশনা সরাসরি WhatsApp এ পাঠানো হবে।</span>
      </div>
      <a href="${getWhatsAppChannelLink()}" target="_blank" rel="noopener noreferrer" class="btn" style="background:#25D366;color:#ffffff;font-weight:700;border:none;box-shadow:0 4px 14px rgba(37,211,102,0.35);padding:11px 20px;display:inline-flex;align-items:center;gap:8px;font-size:15px;text-decoration:none" onclick="toast('আস-সুন্নাহ WhatsApp চ্যানেলে যুক্ত হচ্ছেন...')">
        <svg style="width:20px;height:20px;fill:currentColor" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.312.045-.698.071-2.023-.478-1.57-.65-2.56-2.261-2.637-2.366-.077-.105-.626-.833-.626-1.589 0-.756.396-1.127.536-1.282.14-.155.307-.193.41-.193.102 0 .205.001.294.006.096.005.224-.037.35.267.13.313.447 1.09.486 1.17.04.079.066.173.013.277-.052.105-.078.172-.156.262-.078.092-.164.204-.235.274-.078.077-.16.16-.068.318.092.158.408.673.876 1.09.602.535 1.11.7 1.268.779.158.078.25.066.343-.04.092-.107.397-.463.503-.621.105-.158.21-.131.353-.079.144.053.91.429 1.067.508.157.078.262.118.3.184.039.066.039.381-.105.786zM12 2C6.477 2 2 6.477 2 12c0 1.891.524 3.662 1.435 5.178L2 22l4.981-1.306C8.423 21.468 10.151 22 12 22c5.523 0 10-4.477 10-10S17.523 2 12 2z"/></svg>
        <span>অফিসিয়াল চ্যানেলে যুক্ত হোন ↗</span>
      </a>
    </div>"""

html = html.replace(old_app_success, new_app_success)

# 4. UPDATE EVENT FOOT BUTTONS TO INCLUDE INVITATION CARD BUTTON
old_event_foot = """      <div class="event-foot">
        ${isPast 
          ? `<small style="color:#788c80">সম্পন্ন ইভেন্ট</small><button class="link-btn" onclick="navigate('gallery')">ছবি ও ভিডিও দেখুন →</button>`
          : `<small>অনলাইন আবেদন উন্মুক্ত</small><button class="link-btn" onclick="navigate('apply','${e.id}')">বিস্তারিত ও আবেদন →</button>`}
      </div>"""

new_event_foot = """      <div class="event-foot">
        ${isPast 
          ? `<small style="color:#788c80">সম্পন্ন ইভেন্ট</small><button class="link-btn" onclick="navigate('gallery')">ছবি ও ভিডিও দেখুন →</button>`
          : `<div style="display:flex;gap:6px"><button class="btn btn-outline btn-sm" style="padding:4px 9px;font-size:12px;color:#128c7e;border-color:#a8e0be" onclick="openInvitationCardModal('${e.id}')">🎨 কার্ড ও শেয়ার</button><button class="link-btn" onclick="navigate('apply','${e.id}')">আবেদন →</button></div>`}
      </div>"""

html = html.replace(old_event_foot, new_event_foot)

# 5. UPDATE FEATURED WORKSHOP CARD ON HOME PAGE WITH INVITATION CARD BUTTON
old_fapp_actions = """            <!-- Action Buttons -->
            <div class="fapp-actions">
              <button class="btn btn-primary" onclick="navigate('apply', 'imam')" style="font-size:16px; padding:13px 26px;">
                অনলাইনে আবেদন করুন (১০০-পয়েন্ট স্ক্রিনিং) ↗
              </button>
              <button class="btn btn-outline" onclick="navigate('events')" style="font-size:16px; padding:13px 22px;">
                বিস্তারিত কারিকুলাম ও শর্তাবলী →
              </button>
            </div>"""

new_fapp_actions = """            <!-- Action Buttons -->
            <div class="fapp-actions">
              <button class="btn btn-primary" onclick="navigate('apply', 'imam')" style="font-size:16px; padding:13px 24px;">
                অনলাইনে আবেদন করুন (১০০-পয়েন্ট স্ক্রিনিং) ↗
              </button>
              <button class="btn btn-outline" onclick="openInvitationCardModal('imam')" style="font-size:15px; padding:13px 20px; background:#f0faf3; border-color:#a8e0be; color:#0e5944">
                🎨 রাজকীয় কার্ড ও WhatsApp শেয়ার
              </button>
            </div>"""

html = html.replace(old_fapp_actions, new_fapp_actions)

# 6. UPDATE ADMIN SIDEBAR & ADMIN PAGE WITH WHATSAPP SETTINGS PANEL
old_sidebar_items = """        ${[
          ['overview','▦ ওভারভিউ ও মেট্রিক'],
          ['applications','▤ আবেদন ও রেটিং'],
          ['activities','↗ মাঠপর্যায়ের রিপোর্ট'],
          ['livewall','✦ লাইভ কাজের ফিড'],
          ['relief','⛑ জরুরি ত্রাণ রোস্টার'],
          ['automation','◷ ফলো-আপ ও রেড ফ্ল্যাগ']
        ].map(x => `<button class="${adminTab===x[0]?'sel':''}" onclick="adminTab='${x[0]}';navigate('admin')">${x[1]}</button>`).join('')}"""

new_sidebar_items = """        ${[
          ['overview','▦ ওভারভিউ ও মেট্রিক'],
          ['applications','▤ আবেদন ও রেটিং'],
          ['activities','↗ মাঠপর্যায়ের রিপোর্ট'],
          ['livewall','✦ লাইভ কাজের ফিড'],
          ['relief','⛑ জরুরি ত্রাণ রোস্টার'],
          ['automation','◷ ফলো-আপ ও রেড ফ্ল্যাগ'],
          ['whatsapp','💬 WhatsApp চ্যানেল ও প্রচার']
        ].map(x => `<button class="${adminTab===x[0]?'sel':''}" onclick="adminTab='${x[0]}';navigate('admin')">${x[1]}</button>`).join('')}"""

html = html.replace(old_sidebar_items, new_sidebar_items)

old_dash_head_map = """            <h2>${({
              overview: 'সামগ্রিক অপারেশন ও মনিটরিং',
              applications: 'আবেদন বাছাই ও অভ্যন্তরীণ রেটিং',
              activities: 'মাঠপর্যায়ের কাজের রিপোর্ট পর্যবেক্ষণ',
              livewall: 'লাইভ কাজের ফিড (Section 7 Live Activity Wall)',
              relief: 'জরুরি ত্রাণ ও দুর্যোগ রোস্টার (Module 10.13)',
              automation: 'অটোমেশন ও ফলো-আপ কল লগ'
            })[adminTab]}</h2>"""

new_dash_head_map = """            <h2>${({
              overview: 'সামগ্রিক অপারেশন ও মনিটরিং',
              applications: 'আবেদন বাছাই ও অভ্যন্তরীণ রেটিং',
              activities: 'মাঠপর্যায়ের কাজের রিপোর্ট পর্যবেক্ষণ',
              livewall: 'লাইভ কাজের ফিড (Section 7 Live Activity Wall)',
              relief: 'জরুরি ত্রাণ ও দুর্যোগ রোস্টার (Module 10.13)',
              automation: 'অটোমেশন ও ফলো-আপ কল লগ',
              whatsapp: 'অফিসিয়াল WhatsApp চ্যানেল সংযোগ ও সোশ্যাল ব্রডকাস্ট'
            })[adminTab]}</h2>"""

html = html.replace(old_dash_head_map, new_dash_head_map)

# Add the adminTab === 'whatsapp' rendering block
admin_wa_tab_block = """
        ${adminTab === 'whatsapp' ? `
          <div class="dash-grid" style="grid-template-columns:1.2fr 1fr;gap:24px">
            <div class="panel">
              <span class="blog-tag" style="background:#eaf5ee;color:#0e5944">চ্যানেল ইন্টিগ্রেশন সেটিংস</span>
              <h3 style="margin:10px 0 6px">অফিসিয়াল WhatsApp চ্যানেল সংযোগ</h3>
              <p style="color:var(--muted);font-size:13.5px;margin-bottom:18px">
                এখানে আপনার আস-সুন্নাহ ফাউন্ডেশনের অফিশিয়াল WhatsApp চ্যানেল লিংক সংরক্ষণ করুন। আবেদনকারী ইমামরা এই চ্যানেলে যুক্ত হবেন এবং ইভেন্ট পাবলিকেশনের সময় এই লিংক ব্যবহৃত হবে।
              </p>

              <form onsubmit="saveWhatsAppChannelLinkFromAdmin(); return false;">
                <label style="display:block;font-size:13px;font-weight:700;color:var(--forest);margin-bottom:6px">WhatsApp চ্যানেল লিংক (Channel URL)</label>
                <div style="display:flex;gap:8px;margin-bottom:12px">
                  <input class="field" id="adminWaChannelInput" value="${escapeHTML(getWhatsAppChannelLink())}" placeholder="https://whatsapp.com/channel/..." style="flex:1" required>
                  <button class="btn btn-primary" type="submit">সংরক্ষণ করুন 💾</button>
                </div>
              </form>

              <div style="padding:14px;background:#f4f9f6;border-radius:10px;border:1px solid #cce5d6;display:flex;align-items:center;justify-content:space-between;margin-top:16px">
                <div style="display:flex;align-items:center;gap:10px">
                  <span style="font-size:20px;color:#25D366">🟢</span>
                  <div>
                    <strong style="font-size:13.5px;color:var(--forest);display:block">চ্যানেল সংযোগ সক্রিয় রয়েছে</strong>
                    <small style="color:var(--muted)">যেকোনো সময় লিংক পরিবর্তন বা হালনাগাদ করার পূর্ণ নিয়ন্ত্রণ অ্যাডমিনের রয়েছে</small>
                  </div>
                </div>
                <a href="${getWhatsAppChannelLink()}" target="_blank" rel="noopener noreferrer" class="btn btn-outline btn-sm" style="color:#0e5944;border-color:#a8e0be">
                  চ্যানেল ভিউ ↗
                </a>
              </div>
            </div>

            <!-- 1-Click Broadcast Controls for Events -->
            <div class="panel">
              <span class="blog-tag" style="background:#fef7e6;color:#935914">১-ক্লিক ব্রডকাস্ট কন্ট্রোল</span>
              <h3 style="margin:10px 0 12px">ইভেন্ট দাওয়াতপত্র সরাসরি পোস্ট</h3>
              <p style="color:var(--muted);font-size:13px;margin-bottom:16px">যেকোনো ইভেন্টের রাজকীয় ইনভিটেশন কার্ড ও রেডিমেড ক্যাপশন হোয়াটসঅ্যাপ চ্যানেলে ১ ক্লিকে ড্রপ করুন:</p>

              <div style="display:grid;gap:12px">
                ${EVENTS.filter(e => e.status !== 'past').map(e => `
                  <div style="padding:12px 14px;background:#ffffff;border:1px solid var(--stroke);border-radius:10px;display:flex;align-items:center;justify-content:space-between;gap:10px">
                    <div>
                      <strong style="font-size:13.5px;color:var(--forest);display:block">${escapeHTML(e.title)}</strong>
                      <small style="color:var(--muted)">🗓 ${e.date}</small>
                    </div>
                    <div style="display:flex;gap:6px">
                      <button class="btn btn-outline btn-sm" style="padding:5px 9px;font-size:12px" onclick="openInvitationCardModal('${e.id}')">কার্ড 🎨</button>
                      <button class="btn btn-primary btn-sm" style="background:#25D366;border-color:#25D366;color:#fff;padding:5px 10px;font-size:12px" onclick="shareEventToWhatsApp('${e.id}')">
                        পোস্ট ↗
                      </button>
                    </div>
                  </div>
                `).join('')}
              </div>
            </div>
          </div>
        ` : ''}
"""

# Insert admin_wa_tab_block right before ${adminTab === 'applications'
html = html.replace("${adminTab === 'applications' ?", admin_wa_tab_block + "\n        ${adminTab === 'applications' ?")

# 7. ADD WHATSAPP LINK TO FOOTER SOCIAL SECTION
old_footer_social = """        <div style="margin-top:16px;display:flex;gap:12px;align-items:center">
          <a href="https://facebook.com/assunnahfoundationbd" target="_blank" rel="noopener noreferrer" style="display:inline-flex;align-items:center;gap:6px;font-size:12.5px;color:#fad995;text-decoration:none;border:1px solid rgba(197,162,103,0.3);padding:4px 10px;border-radius:6px;background:rgba(255,255,255,0.04)">
            <span>ফেসবুক পেজ</span> ↗
          </a>
          <a href="https://youtube.com/@assunnahfoundationbd" target="_blank" rel="noopener noreferrer" style="display:inline-flex;align-items:center;gap:6px;font-size:12.5px;color:#fad995;text-decoration:none;border:1px solid rgba(197,162,103,0.3);padding:4px 10px;border-radius:6px;background:rgba(255,255,255,0.04)">
            <span>ইউটিউব চ্যানেল</span> ↗
          </a>
        </div>"""

new_footer_social = """        <div style="margin-top:16px;display:flex;gap:10px;align-items:center;flex-wrap:wrap">
          <a href="${getWhatsAppChannelLink()}" target="_blank" rel="noopener noreferrer" style="display:inline-flex;align-items:center;gap:6px;font-size:12.5px;color:#a3dfb9;text-decoration:none;border:1px solid rgba(37,211,102,0.35);padding:4px 10px;border-radius:6px;background:rgba(37,211,102,0.08)">
            <span>WhatsApp চ্যানেল</span> ↗
          </a>
          <a href="https://facebook.com/assunnahfoundationbd" target="_blank" rel="noopener noreferrer" style="display:inline-flex;align-items:center;gap:6px;font-size:12.5px;color:#fad995;text-decoration:none;border:1px solid rgba(197,162,103,0.3);padding:4px 10px;border-radius:6px;background:rgba(255,255,255,0.04)">
            <span>ফেসবুক পেজ</span> ↗
          </a>
          <a href="https://youtube.com/@assunnahfoundationbd" target="_blank" rel="noopener noreferrer" style="display:inline-flex;align-items:center;gap:6px;font-size:12.5px;color:#fad995;text-decoration:none;border:1px solid rgba(197,162,103,0.3);padding:4px 10px;border-radius:6px;background:rgba(255,255,255,0.04)">
            <span>ইউটিউব চ্যানেল</span> ↗
          </a>
        </div>"""

html = html.replace(old_footer_social, new_footer_social)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("WhatsApp Channel & Royal Invitation system successfully implemented!")
