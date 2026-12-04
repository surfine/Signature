-- 讀者投稿。聯絡方式只給編輯回問用；IP 只存加鹽雜湊，用來限流。
CREATE TABLE IF NOT EXISTS submissions (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  created TEXT NOT NULL,
  entry TEXT,
  question TEXT,
  body TEXT NOT NULL,
  how TEXT,
  source TEXT,
  name TEXT,
  contact TEXT,
  visitor TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'new',
  note TEXT
);
CREATE INDEX IF NOT EXISTS submissions_visitor ON submissions (visitor, created);
CREATE INDEX IF NOT EXISTS submissions_status ON submissions (status, created);
