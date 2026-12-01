with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

target = "        ` : adminTab === 'applications' ? `"

admin_wa_block = """        ` : adminTab === 'whatsapp' ? `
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
        ` : adminTab === 'applications' ? `"""

if target in html:
    html = html.replace(target, admin_wa_block, 1)
    print("Replaced successfully!")
else:
    print("Target not found!")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
