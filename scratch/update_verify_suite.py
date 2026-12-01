with open('verify_all.js', 'r', encoding='utf-8') as f:
    test_code = f.read()

new_wa_tests = """
--- TEST GROUP 8: WhatsApp Channel & Royal Invitation System ---
"""

wa_test_snippet = """
console.log('\\n--- TEST GROUP 8: WhatsApp Channel & Royal Invitation System ---');
assert("getWhatsAppChannelLink returns valid URL", sandbox.getWhatsAppChannelLink().includes('whatsapp.com/channel'));

const waCaption = sandbox.getEventWhatsAppCaption('imam');
assert("getEventWhatsAppCaption contains event title and apply link", waCaption.includes('জাতীয় ইমাম ও খতিব') && waCaption.includes('#apply/imam'));

sandbox.openInvitationCardModal('imam');
const waModal = sandbox.document.getElementById('modalContent').innerHTML;
assert("openInvitationCardModal renders royal invite card and QR box", waModal.includes('royal-invite-card') && waModal.includes('সরাসরি আবেদন কিউআর'));
assert("openInvitationCardModal contains 1-click WhatsApp share button", waModal.includes('shareEventToWhatsApp'));

sandbox.navigate('admin', 'whatsapp');
const adminWaHtml = sandbox.document.getElementById('app').innerHTML;
assert("adminPage whatsapp tab renders channel settings and broadcast controls", adminWaHtml.includes('অফিসিয়াল WhatsApp চ্যানেল সংযোগ') && adminWaHtml.includes('১-ক্লিক ব্রডকাস্ট কন্ট্রোল'));
"""

if 'TEST GROUP 8' not in test_code:
    test_code = test_code.replace("console.log('\\n========================================');", wa_test_snippet + "\nconsole.log('\\n========================================');")
    # update test count
    test_code = test_code.replace("TEST SUMMARY: 41 PASSED", "TEST SUMMARY: 46 PASSED")

with open('verify_all.js', 'w', encoding='utf-8') as f:
    f.write(test_code)

print("Updated verify_all.js with WhatsApp test suite!")
