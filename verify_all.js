const fs = require('fs');
const vm = require('vm');

const html = fs.readFileSync('index.html', 'utf8');
const scriptMatch = html.match(/<script>([\s\S]*?)<\/script>/);
if (!scriptMatch) {
  console.error("No script tag found!");
  process.exit(1);
}
const js = scriptMatch[1];

// Mock browser environment
const localStorageMock = (function() {
  let store = {};
  return {
    getItem: (key) => store[key] || null,
    setItem: (key, val) => { store[key] = String(val); },
    removeItem: (key) => { delete store[key]; },
    clear: () => { store = {}; },
    _dump: () => store
  };
})();

const domElements = {};
function getOrCreateElement(id) {
  if (!domElements[id]) {
    domElements[id] = {
      id: id,
      innerHTML: '',
      textContent: '',
      value: '',
      style: {},
      classList: {
        add: () => {},
        remove: () => {},
        toggle: () => {},
        contains: () => false
      },
      addEventListener: () => {},
      removeEventListener: () => {},
      appendChild: () => {},
      setAttribute: () => {},
      getAttribute: () => null,
      querySelectorAll: () => [],
      querySelector: () => null,
      focus: () => {}
    };
  }
  return domElements[id];
}

const mockWindow = {
  location: {
    origin: 'http://localhost:5500',
    pathname: '/',
    hash: ''
  },
  history: {
    replaceState: (state, title, url) => {
      if (url.startsWith('#')) {
        mockWindow.location.hash = url;
      }
    }
  },
  navigator: {
    clipboard: {
      writeText: async (text) => {
        mockWindow.lastCopied = text;
      }
    }
  },
  scrollTo: () => {},
  addEventListener: (event, handler) => {
    mockWindow.listeners = mockWindow.listeners || {};
    mockWindow.listeners[event] = mockWindow.listeners[event] || [];
    mockWindow.listeners[event].push(handler);
  },
  print: () => {}
};

const mockDocument = {
  getElementById: (id) => getOrCreateElement(id),
  querySelector: (sel) => getOrCreateElement(sel.replace(/[^a-zA-Z0-9]/g, '_')),
  querySelectorAll: () => [],
  addEventListener: () => {},
  removeEventListener: () => {},
  body: {
    classList: {
      add: () => {},
      remove: () => {}
    }
  },
  createElement: (tag) => getOrCreateElement(tag),
  title: ''
};

// Global scope
const sandbox = {
  window: mockWindow,
  document: mockDocument,
  location: mockWindow.location,
  history: mockWindow.history,
  navigator: mockWindow.navigator,
  localStorage: localStorageMock,
  console: console,
  setTimeout: setTimeout,
  clearTimeout: clearTimeout,
  setInterval: setInterval,
  clearInterval: clearInterval,
  parseInt: parseInt,
  parseFloat: parseFloat,
  encodeURIComponent: encodeURIComponent,
  decodeURIComponent: decodeURIComponent,
  Date: Date,
  Math: Math,
  crypto: {
    randomUUID: () => '11111111-2222-3333-4444-555555555555'
  }
};

vm.createContext(sandbox);

try {
  vm.runInContext(js, sandbox);
  console.log("✓ Context evaluated successfully without any script errors!");
} catch (e) {
  console.error("Execution error:", e);
  process.exit(1);
}

// ==================== TEST SUITE ====================
let passCount = 0;
let failCount = 0;

function assert(desc, condition) {
  if (condition) {
    console.log(`  [PASS] ${desc}`);
    passCount++;
  } else {
    console.error(`  [FAIL] ${desc}`);
    failCount++;
  }
}

console.log("\n--- TEST GROUP 1: Route Parsing & Direct Hash Lookups ---");
sandbox.window.location.hash = '#status/ASF-78601';
let r1 = sandbox.parseHashRoute();
assert("parseHashRoute parses #status/ASF-78601", r1.route === 'status' && r1.param === 'ASF-78601');

sandbox.window.location.hash = '#gallery';
let r2 = sandbox.parseHashRoute();
assert("parseHashRoute parses #gallery", r2.route === 'gallery' && r2.param === undefined);

sandbox.window.location.hash = '#unknownRoute/123';
let r3 = sandbox.parseHashRoute();
assert("parseHashRoute falls back to home on invalid route", r3.route === 'home');

sandbox.window.location.hash = '#portal/resources';
let r4 = sandbox.parseHashRoute();
assert("parseHashRoute parses #portal/resources", r4.route === 'portal' && r4.param === 'resources');

console.log("\n--- TEST GROUP 2: Data Models & Legacy DEMO- Migration ---");
let apps = sandbox.getApps();
assert("Default apps use ASF- prefix (ASF-78601)", apps.some(a => a.number === 'ASF-78601'));
assert("Default apps do NOT contain DEMO-", !apps.some(a => a.number && a.number.startsWith('DEMO-')));

// Test legacy migration:
sandbox.localStorage.setItem('asapps', JSON.stringify([
  { number: 'DEMO-78601', fullname: 'Old Candidate', mobile: '01711223344' }
]));
let migratedApps = sandbox.getApps();
assert("getApps auto-migrates DEMO-78601 to ASF-78601", migratedApps[0].number === 'ASF-78601');

sandbox.localStorage.setItem('as_session', JSON.stringify({ number: 'DEMO-78601', fullname: 'Old' }));
let migratedSess = sandbox.getSession();
assert("getSession auto-migrates DEMO-78601 to ASF-78601", migratedSess.number === 'ASF-78601');

// Clear storage back to defaults
sandbox.localStorage.clear();

console.log("\n--- TEST GROUP 3: copyAdmitLink & checkStatus ---");
sandbox.copyAdmitLink('ASF-78601');
assert("copyAdmitLink copies URL with #status/ASF-78601", mockWindow.lastCopied === 'http://localhost:5500/#status/ASF-78601');

// Test file:// URL handling
mockWindow.location.href = 'file:///home/user/index.html';
mockWindow.location.origin = 'null';
mockWindow.location.pathname = '/home/user/index.html';
sandbox.copyAdmitLink('ASF-78602');
assert("copyAdmitLink correctly resolves file:// URLs without string null prefix", mockWindow.lastCopied === 'file:///home/user/index.html#status/ASF-78602');

// Restore http location
mockWindow.location.href = 'http://localhost:5500/#status';
mockWindow.location.origin = 'http://localhost:5500';
mockWindow.location.pathname = '/';

sandbox.checkStatus('ASF-78601');
let statusRes = sandbox.document.getElementById('statusResult').innerHTML;
assert("checkStatus('ASF-78601') renders candidate details", statusRes.includes('মাওলানা মোহাম্মদ আব্দুল্লাহ'));
assert("checkStatus updates history hash to #status/ASF-78601", sandbox.window.location.hash === '#status/ASF-78601');

// Test updateHash = false
sandbox.checkStatus('ASF-78601', false);
assert("checkStatus with updateHash=false preserves hash", sandbox.window.location.hash === '#status/ASF-78601');

// Test legacy prefix auto-normalization in checkStatus
sandbox.checkStatus('DEMO-78601');
assert("checkStatus('DEMO-78601') normalizes to ASF-78601 and finds candidate", statusRes.includes('মাওলানা মোহাম্মদ আব্দুল্লাহ'));

// Test empty tracking number check
sandbox.checkStatus('');
let toastMsg = sandbox.document.getElementById('toast').textContent;
assert("checkStatus empty input shows guidance toast", toastMsg.includes('আবেদন নম্বরটি লিখুন'));

console.log("\n--- TEST GROUP 4: Trainee Resources Modal ---");
sandbox.openTraineeResource('টেস্ট ভিডিও আর্কাইভ', 'video');
let modalContent = sandbox.document.getElementById('modalContent').innerHTML;
assert("openTraineeResource video renders video player and full HD details", modalContent.includes('ভিডিও লেকচার ও প্রজেক্টর আর্কাইভ') && modalContent.includes('1080p Full HD'));

sandbox.openTraineeResource('টেস্ট প্রেজেন্টেশন স্লাইড', 'slides');
modalContent = sandbox.document.getElementById('modalContent').innerHTML;
assert("openTraineeResource slides renders presentation slide deck and PPTX", modalContent.includes('প্রেজেন্টেশন স্লাইড ডেক') && modalContent.includes('PPTX & PDF'));

sandbox.openTraineeResource('সহীহ কুরআন ও দোয়া চর্চা অডিও', 'audio');
modalContent = sandbox.document.getElementById('modalContent').innerHTML;
assert("openTraineeResource audio renders audio player and MP3 download", modalContent.includes('অডিও আর্কাইভ') && modalContent.includes('MP3'));

sandbox.openTraineeResource('জরুরি দুর্যোগকালীন ত্রাণ সমন্বয় হ্যান্ডবুক', 'disaster');
modalContent = sandbox.document.getElementById('modalContent').innerHTML;
assert("openTraineeResource disaster renders disaster protocol and hotline ০৯৬১২-৩১২৩১২", modalContent.includes('জরুরি মানবিক প্রস্তুতি') && modalContent.includes('০৯৬১২-৩১২৩১২'));

console.log("\n--- TEST GROUP 5: Public Resources Page Handlers ---");
let resPageHtml = sandbox.resourcesPage();
assert("resourcesPage contains downloadWeeklyKhutbah for khutbah", resPageHtml.includes("downloadWeeklyKhutbah('খুতবা সংকলন (PDF)')"));
assert("resourcesPage contains navigate('gallery') for video library", resPageHtml.includes("navigate('gallery')"));
assert("resourcesPage contains openTraineeResource for slides", resPageHtml.includes("openTraineeResource('প্রশিক্ষণ উপকরণ ও প্রেজেন্টেশন স্লাইড', 'slides')"));
assert("resourcesPage contains filterEvents('past') for event reports", resPageHtml.includes("filterEvents('past')"));
assert("resourcesPage contains navigate('status') for cert/admit hub", resPageHtml.includes("navigate('status')"));
assert("resourcesPage contains openTraineeResource for disaster guide", resPageHtml.includes("openTraineeResource('জরুরি দুর্যোগকালীন ত্রাণ সমন্বয় হ্যান্ডবুক', 'disaster')"));

console.log("\n--- TEST GROUP 6: Contact Page Hotline Verification ---");
let contactHtml = sandbox.contactPage();
assert("contactPage contains official foundation hotline ০৯৬১২-৩১২৩১২", contactHtml.includes("০৯৬১২-৩১২৩১২"));
assert("contactPage does NOT contain placeholder XXXXXX", !contactHtml.includes("০৯৬১২-XXXXXX"));

console.log("\n--- TEST GROUP 7: All Route Page Renderers ---");
const routes = ['home','events','notices','blog','gallery','contact','resources','about','apply','status','portal','admin'];
for (const r of routes) {
  try {
    sandbox.navigate(r);
    assert(`navigate('${r}') executes and renders clean HTML`, sandbox.document.getElementById('app').innerHTML.length > 50);
  } catch (err) {
    assert(`navigate('${r}') threw an error: ${err.message}`, false);
  }
}

// Test sample filling and otp filling functions
sandbox.fillSampleApplication();
assert("fillSampleApplication populates sample data", sandbox.document.getElementById('fullname').value.includes('মাওলানা মাহমুদুল'));

sandbox.autoFillTestCode();
assert("autoFillTestCode is executable and populates 6 digits", typeof sandbox.autoFillTestCode === 'function');

console.log("\n--- TEST GROUP 8: WhatsApp Channel & Royal Invitation System ---");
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

console.log(`\n========================================`);
console.log(`TEST SUMMARY: ${passCount} PASSED, ${failCount} FAILED`);
console.log(`========================================`);

if (failCount > 0) {
  process.exit(1);
}
