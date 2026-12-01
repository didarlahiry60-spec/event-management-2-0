with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Fix static footer link
text = text.replace(
    '<a href="${getWhatsAppChannelLink()}" target="_blank" rel="noopener noreferrer" style="display:inline-flex;align-items:center;gap:6px;font-size:12.5px;color:#a3dfb9;text-decoration:none;border:1px solid rgba(37,211,102,0.35);padding:4px 10px;border-radius:6px;background:rgba(37,211,102,0.08)">',
    '<a href="https://whatsapp.com/channel/0029VaAssunnahFoundationOfficial" id="footerWaLink" target="_blank" rel="noopener noreferrer" style="display:inline-flex;align-items:center;gap:6px;font-size:12.5px;color:#a3dfb9;text-decoration:none;border:1px solid rgba(37,211,102,0.35);padding:4px 10px;border-radius:6px;background:rgba(37,211,102,0.08)">'
)

# And in DOM init:
init_code = "if (document.getElementById('footerWaLink')) document.getElementById('footerWaLink').href = getWhatsAppChannelLink();"
if init_code not in text:
    text = text.replace("renderNavRight();", "renderNavRight();\n  " + init_code)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(text)

print("Fixed footer link successfully!")
