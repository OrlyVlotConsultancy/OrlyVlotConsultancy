-- Een lege testdatabase per onderneming en omgeving. Unix-tijden in UTC (seconden).
-- Startpunt voor de administratie. Geen verzender of productieautorisatie.
CREATE TABLE contact (
  id TEXT PRIMARY KEY NOT NULL,
  address_key TEXT NOT NULL UNIQUE,
  email TEXT NOT NULL,
  first_name TEXT
);
CREATE TABLE event (
  id TEXT PRIMARY KEY NOT NULL,
  contact_id TEXT NOT NULL REFERENCES contact(id),
  source TEXT NOT NULL,
  source_key TEXT NOT NULL,
  kind TEXT NOT NULL,
  subject TEXT NOT NULL,
  occurred INTEGER NOT NULL,
  UNIQUE(source,source_key),
  UNIQUE(contact_id,id)
);
CREATE INDEX event_history ON event(contact_id,kind,subject);
CREATE TABLE permission (
  seq INTEGER PRIMARY KEY,
  proof_id TEXT NOT NULL UNIQUE,
  contact_id TEXT NOT NULL REFERENCES contact(id),
  purpose TEXT NOT NULL,
  decision TEXT NOT NULL CHECK(decision IN ('allow','deny')),
  basis TEXT NOT NULL,
  text_version TEXT NOT NULL,
  effective INTEGER NOT NULL,
  expires INTEGER,
  CHECK(length(trim(proof_id))>0 AND length(trim(basis))>0 AND length(trim(text_version))>0)
);
CREATE INDEX permission_history ON permission(contact_id,purpose,effective);
CREATE TABLE suppression (
  contact_id TEXT NOT NULL REFERENCES contact(id),
  scope TEXT NOT NULL CHECK(scope IN ('all','marketing')),
  reason TEXT NOT NULL,
  since INTEGER NOT NULL,
  PRIMARY KEY(contact_id,scope,reason)
);
CREATE TABLE enrollment (
  id TEXT PRIMARY KEY NOT NULL,
  contact_id TEXT NOT NULL REFERENCES contact(id),
  series TEXT NOT NULL,
  revision TEXT NOT NULL,
  state TEXT NOT NULL CHECK(state IN ('held','active','paused','stopped','complete')),
  stop_product TEXT,
  UNIQUE(contact_id,series),
  UNIQUE(contact_id,id)
);
CREATE TABLE job (
  id TEXT PRIMARY KEY NOT NULL,
  contact_id TEXT NOT NULL REFERENCES contact(id),
  logical_key TEXT NOT NULL,
  kind TEXT NOT NULL CHECK(kind IN ('order','delivery','series','newsletter')),
  event_id TEXT,
  enrollment_id TEXT,
  proof_id TEXT REFERENCES permission(proof_id),
  purpose TEXT,
  content_version TEXT NOT NULL,
  due INTEGER NOT NULL,
  state TEXT NOT NULL DEFAULT 'held' CHECK(state IN ('held','queued','sending','accepted','unknown','failed','cancelled')),
  UNIQUE(contact_id,logical_key),
  FOREIGN KEY(contact_id,event_id) REFERENCES event(contact_id,id),
  FOREIGN KEY(contact_id,enrollment_id) REFERENCES enrollment(contact_id,id),
  CHECK((kind IN ('order','delivery') AND event_id IS NOT NULL AND purpose IS NULL AND proof_id IS NULL)
     OR (kind IN ('series','newsletter') AND purpose IN ('nurture','news') AND purpose IS NOT NULL AND proof_id IS NOT NULL)),
  CHECK((kind='series' AND enrollment_id IS NOT NULL AND purpose='nurture')
     OR (kind!='series' AND enrollment_id IS NULL AND (purpose IS NULL OR purpose='news')))
);
CREATE INDEX due_jobs ON job(state,due);
CREATE TABLE attempt (
  id TEXT PRIMARY KEY NOT NULL,
  job_id TEXT NOT NULL REFERENCES job(id),
  started INTEGER NOT NULL,
  provider TEXT NOT NULL,
  message_id TEXT,
  outcome TEXT NOT NULL CHECK(outcome IN ('started','accepted','unknown','rejected')),
  UNIQUE(provider,message_id)
);
-- Noteer elk aanbod waarvoor de betreffende kopers geen reclame meer horen te zien.
CREATE TABLE job_offer (
  job_id TEXT NOT NULL REFERENCES job(id),
  product TEXT NOT NULL,
  PRIMARY KEY(job_id,product)
);
CREATE VIEW eligible AS
SELECT j.* FROM job j
WHERE j.state='queued' AND j.due<=CAST(strftime('%s','now') AS INTEGER)
AND NOT EXISTS (SELECT 1 FROM suppression s WHERE s.contact_id=j.contact_id
  AND (s.scope='all' OR j.kind IN ('series','newsletter')))
AND NOT EXISTS (SELECT 1 FROM attempt a WHERE a.job_id=j.id AND a.outcome!='rejected')
AND (
  (j.kind IN ('order','delivery') AND EXISTS (
    SELECT 1 FROM event e WHERE e.id=j.event_id AND e.contact_id=j.contact_id
    AND ((j.kind='order' AND e.kind='paid') OR (j.kind='delivery' AND e.kind='requested'))))
  OR (j.kind IN ('series','newsletter') AND EXISTS (
    SELECT 1 FROM permission p WHERE p.proof_id=j.proof_id AND p.contact_id=j.contact_id
    AND p.purpose=j.purpose AND p.decision='allow' AND p.effective<=CAST(strftime('%s','now') AS INTEGER)
    AND (p.expires IS NULL OR p.expires>CAST(strftime('%s','now') AS INTEGER))
    AND NOT EXISTS (SELECT 1 FROM permission newer
      WHERE newer.contact_id=p.contact_id AND newer.purpose=p.purpose AND newer.effective<=CAST(strftime('%s','now') AS INTEGER)
      AND (newer.effective>p.effective OR (newer.effective=p.effective
        AND (newer.decision='deny' OR newer.seq>p.seq)))))))
AND (j.kind NOT IN ('newsletter','series') OR NOT EXISTS (
  SELECT 1 FROM job_offer o JOIN event paid ON paid.subject=o.product
  WHERE o.job_id=j.id AND paid.contact_id=j.contact_id AND paid.kind='paid'
))
AND (j.kind!='series' OR EXISTS (
  SELECT 1 FROM enrollment n WHERE n.id=j.enrollment_id AND n.contact_id=j.contact_id AND n.state='active'
  AND NOT EXISTS (SELECT 1 FROM event e WHERE e.contact_id=j.contact_id AND e.kind='paid' AND e.subject=n.stop_product)
));
