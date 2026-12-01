-- As-Sunnah Foundation Event Management & Trainee Follow-up Platform
-- Cloudflare D1 Production Database Schema (schema.sql)

PRAGMA foreign_keys = ON;

-- 1. Events Table
CREATE TABLE IF NOT EXISTS events (
  id TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  category TEXT NOT NULL,
  type TEXT NOT NULL CHECK(type IN ('training', 'workshop', 'seminar')),
  status TEXT NOT NULL DEFAULT 'upcoming' CHECK(status IN ('upcoming', 'ongoing', 'past')),
  image_theme TEXT DEFAULT 'green',
  date_display TEXT NOT NULL,
  target_timestamp INTEGER,
  venue TEXT NOT NULL,
  duration TEXT NOT NULL,
  description TEXT NOT NULL,
  created_at TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_events_status ON events(status);
CREATE INDEX IF NOT EXISTS idx_events_type ON events(type);

-- 2. Applications Table (100-Point Auto-Screening)
CREATE TABLE IF NOT EXISTS applications (
  number TEXT PRIMARY KEY,
  event_id TEXT NOT NULL REFERENCES events(id) ON DELETE CASCADE,
  fullname TEXT NOT NULL,
  mobile TEXT NOT NULL,
  district TEXT NOT NULL,
  profession TEXT NOT NULL,
  age_group_score INTEGER DEFAULT 0,
  education_score INTEGER DEFAULT 0,
  experience_score INTEGER DEFAULT 0,
  commitment_score INTEGER DEFAULT 0,
  district_score INTEGER DEFAULT 0,
  score INTEGER NOT NULL DEFAULT 0,
  rating INTEGER DEFAULT 4 CHECK(rating BETWEEN 1 AND 5),
  status TEXT NOT NULL DEFAULT 'Pending' CHECK(status IN ('Selected', 'Pending', 'Rejected')),
  inactive_days INTEGER DEFAULT 0,
  screening_breakdown TEXT,
  reason TEXT,
  created_at TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_apps_event ON applications(event_id);
CREATE INDEX IF NOT EXISTS idx_apps_mobile ON applications(mobile);
CREATE INDEX IF NOT EXISTS idx_apps_status ON applications(status);
CREATE INDEX IF NOT EXISTS idx_apps_inactive ON applications(inactive_days);

-- 3. Trainees Table (Trainee Identity & Amals Badges)
CREATE TABLE IF NOT EXISTS trainees (
  id TEXT PRIMARY KEY,
  application_number TEXT UNIQUE REFERENCES applications(number) ON DELETE SET NULL,
  fullname TEXT NOT NULL,
  mobile TEXT NOT NULL UNIQUE,
  district TEXT NOT NULL,
  mosque_name TEXT,
  profession TEXT NOT NULL,
  batch TEXT NOT NULL DEFAULT 'Batch-1',
  total_points INTEGER NOT NULL DEFAULT 50,
  badge_tier TEXT NOT NULL DEFAULT 'ব্রোঞ্জ মুবাল্লিগ' CHECK(badge_tier IN ('ব্রোঞ্জ মুবাল্লিগ', 'সিলভার মুবাল্লিগ', 'গোল্ড মুবাল্লিগ', 'প্লাটিনাম দায়ি')),
  status TEXT NOT NULL DEFAULT 'active' CHECK(status IN ('active', 'inactive', 'suspended')),
  last_activity_at TEXT DEFAULT (datetime('now')),
  created_at TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_trainees_mobile ON trainees(mobile);
CREATE INDEX IF NOT EXISTS idx_trainees_badge ON trainees(badge_tier);

-- 4. Submissions Table (Field Activity Reports & Compressed Photo Proofs)
CREATE TABLE IF NOT EXISTS submissions (
  id TEXT PRIMARY KEY,
  trainee_id TEXT NOT NULL REFERENCES trainees(id) ON DELETE CASCADE,
  kind TEXT NOT NULL CHECK(kind IN ('খুতবা প্রদান', 'পরিচ্ছন্নতা অভিযান', 'বৃক্ষরোপণ', 'হালাকা ও তালিম', 'সমাজসেবা ও ত্রাণ')),
  activity_date TEXT NOT NULL,
  location_detail TEXT,
  description TEXT NOT NULL,
  points_awarded INTEGER NOT NULL DEFAULT 15,
  photo_url TEXT,
  photo_storage_key TEXT,
  status TEXT NOT NULL DEFAULT 'Approved' CHECK(status IN ('Pending', 'Approved', 'Rejected')),
  verified_by TEXT,
  created_at TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_submissions_trainee ON submissions(trainee_id);
CREATE INDEX IF NOT EXISTS idx_submissions_kind ON submissions(kind);
CREATE INDEX IF NOT EXISTS idx_submissions_status ON submissions(status);

-- 5. Call Logs Table (Red Flag 60+ Days Inactive Follow-up)
CREATE TABLE IF NOT EXISTS call_logs (
  id TEXT PRIMARY KEY,
  candidate_number TEXT NOT NULL REFERENCES applications(number) ON DELETE CASCADE,
  candidate_name TEXT NOT NULL,
  admin_name TEXT NOT NULL,
  call_date TEXT NOT NULL,
  note TEXT NOT NULL,
  follow_up_action TEXT,
  created_at TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_call_logs_candidate ON call_logs(candidate_number);

-- 6. Relief Roster Table (Disaster & Emergency Mobilization)
CREATE TABLE IF NOT EXISTS relief_roster (
  id TEXT PRIMARY KEY,
  trainee_id TEXT REFERENCES trainees(id) ON DELETE SET NULL,
  fullname TEXT NOT NULL,
  mobile TEXT NOT NULL,
  district TEXT NOT NULL,
  upazila TEXT NOT NULL,
  blood_group TEXT NOT NULL CHECK(blood_group IN ('A+', 'A-', 'B+', 'B-', 'O+', 'O-', 'AB+', 'AB-')),
  skill TEXT NOT NULL CHECK(skill IN ('উদ্ধারকারী দল', 'খাদ্য ও ত্রাণ বিতরণ', 'চিকিৎসা ও ফার্স্ট এইড', 'বোট চালক ও লজিস্টিকস', 'সমন্বয়ক')),
  batch TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'standby' CHECK(status IN ('standby', 'deployed')),
  prior_experience TEXT,
  created_at TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_relief_district ON relief_roster(district);
CREATE INDEX IF NOT EXISTS idx_relief_skill ON relief_roster(skill);
CREATE INDEX IF NOT EXISTS idx_relief_status ON relief_roster(status);

-- 7. Relief Dispatches Table (Broadcast Alert Logs)
CREATE TABLE IF NOT EXISTS relief_dispatches (
  id TEXT PRIMARY KEY,
  disaster_title TEXT NOT NULL,
  target_districts TEXT NOT NULL,
  message_content TEXT NOT NULL,
  recipients_count INTEGER NOT NULL DEFAULT 0,
  dispatched_by TEXT NOT NULL DEFAULT 'Emergency Command Center',
  status TEXT NOT NULL DEFAULT 'Sent' CHECK(status IN ('Draft', 'Sent', 'Failed')),
  dispatched_at TEXT DEFAULT (datetime('now'))
);

-- ==================== SEED DATA ====================

-- Insert Events
INSERT OR IGNORE INTO events (id, title, category, type, status, image_theme, date_display, target_timestamp, venue, duration, description) VALUES
('imam', 'জাতীয় ইমাম ও খতিব দক্ষতা উন্নয়ন কর্মশালা', 'ইমাম প্রশিক্ষণ', 'training', 'upcoming', 'green', '১৫ ডিসেম্বর ২০২৬', 1797320000000, 'আস-সুন্নাহ কমপ্লেক্স মিলনায়তন, বাড্ডা, ঢাকা', '৩ দিনব্যাপী আবাসিক কর্মশালা', 'খুতবা উপস্থাপনা, সমাজকল্যাণ, আধুনিক প্রযুক্তির ব্যবহার এবং দুর্যোগ মোকাবেলায় ইমামদের নেতৃত্ব বিকাশ।'),
('madrasa', 'মাদরাসা পরিচালনা ও প্রাতিষ্ঠানিক নেতৃত্ব কর্মশালা', 'মাদরাসা', 'workshop', 'upcoming', 'sand', '২২ ডিসেম্বর ২০২৬', 1797920000000, 'ঢাকা কেন্দ্রীয় ভেন্যু', '২ দিনব্যাপী নিবিড় প্রশিক্ষণ', 'মাদরাসার আধুনিক হিসাব ব্যবস্থাপনা, শিক্ষক প্রশিক্ষণ, শৃংখলা ও যুগোপযোগী শিক্ষণপদ্ধতির কর্মশালা।'),
('dawah', 'সমকালীন দাওয়াহ ও জনসচেতনতা সেমিনার', 'দাওয়াহ সেমিনার', 'seminar', 'upcoming', 'blue', '০৫ জানুয়ারি ২০২৭', 1799130000000, 'আস-সুন্নাহ অডিটোরিয়াম', '১ দিনব্যাপী বিশেষ সেমিনার', 'আধুনিক মতবাদ ও সামাজিক অবক্ষয় মোকাবেলায় কুরআন ও সহীহ সুন্নাহর আলোকে সুসংগঠিত দাওয়াহ চর্চা।'),
('imam-b1', 'ইমাম প্রশিক্ষণ কর্মশালা (১ম ব্যাচ - সম্পন্ন)', 'ইমাম প্রশিক্ষণ', 'training', 'past', 'past', 'অক্টোবর ২০২৬ (সম্পন্ন)', 1792000000000, 'আস-সুন্নাহ অডিটোরিয়াম, ঢাকা', '৩ দিন • ১২০ জন ইমাম', '১২০ জন ইমামকে সফলভাবে প্রশিক্ষণ ও ডিজিটাল সনদ প্রদান সম্পন্ন হয়েছে। মাঠপর্যায়ে কার্যক্রম চলছে।'),
('relief-w', 'বন্যা ও দুর্যোগ পুনর্বাসন স্বেচ্ছাসেবক কর্মশালা', 'স্বেচ্ছাসেবক', 'workshop', 'past', 'past', 'আগস্ট ২০২৬ (সম্পন্ন)', 1787000000000, 'ফেনী জেলা ভেন্যু', '১ দিন • ২৫০ জন ভলান্টিয়ার', 'আকস্মিক বন্যা ও ত্রাণ বিতরণ কার্যক্রমের নিখুঁত সমন্বয় এবং জরুরি সাড়া প্রদানের মহড়া সম্পন্ন।');

-- Insert Initial Applications
INSERT OR IGNORE INTO applications (number, event_id, fullname, mobile, district, profession, age_group_score, education_score, experience_score, commitment_score, district_score, score, rating, status, inactive_days, screening_breakdown, reason) VALUES
('ASF-78601', 'imam', 'মাওলানা মোহাম্মদ আব্দুল্লাহ', '01711223344', 'কুমিল্লা', 'ইমাম ও খতিব', 20, 30, 18, 15, 5, 88, 5, 'Selected', 14, 'বয়স: ২০, শিক্ষা: ৩০, অভিজ্ঞতা: ১৮, অঙ্গীকার: ১৫, জেলা: ৫', 'মসজিদভিত্তিক সমাজসংস্কার ও এলাকায় যুবসমাজকে দ্বীনের পথে আনার পরিকল্পনা।'),
('ASF-78602', 'madrasa', 'মুফতি আব্দুর রহমান', '01819876543', 'সিলেট', 'মাদরাসা শিক্ষক', 15, 25, 12, 10, 6, 68, 4, 'Pending', 65, 'বয়স: ১৫, শিক্ষা: ২৫, অভিজ্ঞতা: ১২, অঙ্গীকার: ১০, জেলা: ৬', 'মাদরাসার প্রশাসনিক শৃঙ্খলা উন্নয়ন ও আধুনিক কারিকুলাম প্রণয়ন।'),
('ASF-78603', 'imam', 'মাওলানা মাহমুদুল হাসান', '01719876543', 'কুড়িগ্রাম', 'পেশ ইমাম', 20, 30, 20, 15, 10, 95, 5, 'Selected', 5, 'বয়স: ২০, শিক্ষা: ৩০, অভিজ্ঞতা: ২০, অঙ্গীকার: ১৫, জেলা: ১০', 'চরে অসহায় মানুষদের পাশে দাঁড়ানো এবং কুসংস্কার দূরীকরণ।');

-- Insert Initial Trainees
INSERT OR IGNORE INTO trainees (id, application_number, fullname, mobile, district, mosque_name, profession, batch, total_points, badge_tier, status) VALUES
('trainee-1', 'ASF-78601', 'মাওলানা মোহাম্মদ আব্দুল্লাহ', '01711223344', 'কুমিল্লা', 'বায়তুস সুন্নাহ জামে মসজিদ, কুমিল্লা সদর', 'ইমাম ও খতিব', '১ম ব্যাচ', 85, 'সিলভার মুবাল্লিগ', 'active'),
('trainee-2', 'ASF-78602', 'মুফতি আব্দুর রহমান', '01819876543', 'সিলেট', 'শাহজালাল জামে মসজিদ', 'মাদরাসা শিক্ষক', '১ম ব্যাচ', 50, 'ব্রোঞ্জ মুবাল্লিগ', 'inactive'),
('trainee-3', 'ASF-78603', 'মাওলানা মাহমুদুল হাসান', '01719876543', 'কুড়িগ্রাম', 'কেন্দ্রীয় জামে মসজিদ, রৌমারী', 'পেশ ইমাম', '১ম ব্যাচ', 140, 'গোল্ড মুবাল্লিগ', 'active');

-- Insert Initial Submissions
INSERT OR IGNORE INTO submissions (id, trainee_id, kind, activity_date, location_detail, description, points_awarded, status) VALUES
('sub-1', 'trainee-1', 'খুতবা প্রদান', '2026-11-14', 'বায়তুস সুন্নাহ জামে মসজিদ, কুমিল্লা সদর', 'মসজিদে পরিচ্ছন্নতা ও নৈতিক জীবন গঠনের গুরুত্ব বিষয়ে সমকালীন খুতবা পেশ করা হয়েছে।', 20, 'Approved'),
('sub-2', 'trainee-1', 'পরিচ্ছন্নতা অভিযান', '2026-11-07', 'কুমিল্লা সদর', 'মসজিদ প্রাঙ্গণে সাধারণ মুসল্লি ও যুবকদের নিয়ে ব্যাপক পরিচ্ছন্নতা কার্যক্রম পরিচালনা।', 15, 'Approved'),
('sub-3', 'trainee-3', 'বৃক্ষরোপণ', '2026-11-12', 'রৌমারী, কুড়িগ্রাম', 'মসজিদ ও মাদরাসা প্রাঙ্গণে ৫০টি ফলদ ও বনজ বৃক্ষের চারা রোপণ সম্পন্ন।', 15, 'Approved');

-- Insert Initial Call Logs
INSERT OR IGNORE INTO call_logs (id, candidate_number, candidate_name, admin_name, call_date, note, follow_up_action) VALUES
('log-1', 'ASF-78602', 'মুফতি আব্দুর রহমান', 'অ্যাডমিন মোস্তফা', '2026-11-19', 'টানা ৬০ দিন নিষ্ক্রিয় ছিলেন। ফোন করে জানা গেছে মসজিদ সংস্কারের কাজে ব্যস্ত ছিলেন। আগামী সপ্তাহ থেকে নিয়মিত খুতবা রিপোর্ট দেবেন।', 'ফলো-আপ সম্পন্ন');

-- Insert Relief Disaster Roster
INSERT OR IGNORE INTO relief_roster (id, trainee_id, fullname, mobile, district, upazila, blood_group, skill, batch, status, prior_experience) VALUES
('rel-1', 'trainee-1', 'মাওলানা মোহাম্মদ আব্দুল্লাহ', '01711223344', 'কুমিল্লা', 'চৌদ্দগ্রাম', 'O+', 'উদ্ধারকারী দল', '১ম ব্যাচ', 'standby', 'কুমিল্লা বন্যা ২০২৪ উদ্ধারকাজে নেতৃত্ব'),
('rel-2', 'trainee-2', 'মুফতি আব্দুর রহমান', '01819876543', 'সিলেট', 'গোয়াইনঘাট', 'A+', 'বোট চালক ও লজিস্টিকস', '১ম ব্যাচ', 'standby', 'সিলেট বন্যা ২০২২ নৌকা পরিবহন ও ত্রাণ বিতরণ'),
('rel-3', 'trainee-3', 'মাওলানা মাহমুদুল হাসান', '01719876543', 'কুড়িগ্রাম', 'রৌমারী', 'B+', 'খাদ্য ও ত্রাণ বিতরণ', '১ম ব্যাচ', 'standby', 'ব্রহ্মপুত্র চর বন্যা ত্রাণ কার্যক্রম'),
('rel-4', NULL, 'মাওলানা রফিকুল ইসলাম', '01822334455', 'ফেনী', 'ফুলগাজী', 'O+', 'উদ্ধারকারী দল', '১ম ব্যাচ', 'deployed', 'ফেনী আকস্মিক বন্যা ২০২৪ স্পিডবোট উদ্ধার মিশন'),
('rel-5', NULL, 'মুফতি দেলোয়ার হোসাইন', '01933445566', 'নোয়াখালী', 'সেনবাগ', 'AB+', 'চিকিৎসা ও ফার্স্ট এইড', '১ম ব্যাচ', 'standby', 'জরুরি ওষুধ বিতরণ ও পানিবাহিত রোগ চিকিৎসা'),
('rel-6', NULL, 'মাওলানা তরিকুল ইসলাম', '01744556677', 'চট্টগ্রাম', 'মিরসরাই', 'A-', 'সমন্বয়ক', '১ম ব্যাচ', 'standby', 'উপজেলা দুর্যোগ ফোকাল পয়েন্ট ও লজিস্টিকস ক্যাম্প'),
('rel-7', NULL, 'মাওলানা হাফিজুর রহমান', '01855667788', 'সুনামগঞ্জ', 'তাহিরপুর', 'O-', 'বোট চালক ও লজিস্টিকস', '১ম ব্যাচ', 'standby', 'হাওর অঞ্চল ট্রলার ব্যবস্থাপনা ও নিরাপদ আশ্রয় স্থানান্তর'),
('rel-8', NULL, 'মাওলানা বেলাল আহমেদ', '01666778899', 'ফেনী', 'পরশুরাম', 'B-', 'উদ্ধারকারী দল', '১ম ব্যাচ', 'deployed', 'সীমান্তবর্তী পাহাড়ি ঢল জরুরি উদ্ধার টিম');

-- Insert Initial Disaster Dispatch Log
INSERT OR IGNORE INTO relief_dispatches (id, disaster_title, target_districts, message_content, recipients_count, status) VALUES
('disp-1', 'আকস্মিক বন্যা ২০২৪ - ফেনী ও নোয়াখালী পুনর্বাসন', 'ফেনী, নোয়াখালী, কুমিল্লা', 'আস-সুন্নাহ জরুরি ত্রাণ সতর্কবার্তা: মুহুরী ও কহুয়া নদীর বাঁধ ভাঙনে ফুলগাজী ও পরশুরামে বোট টিম প্রস্তুত রাখার নির্দেশ প্রদান করা হলো।', 145, 'Sent');
