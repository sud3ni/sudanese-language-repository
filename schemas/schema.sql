CREATE TABLE IF NOT EXISTS sources (
    source_id VARCHAR(128) PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    source_type VARCHAR(64) NOT NULL,
    license VARCHAR(128) NOT NULL,
    consent_documented BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS linguistic_entries (
    id VARCHAR(128) PRIMARY KEY,
    module VARCHAR(64) NOT NULL,
    raw_text TEXT NOT NULL,
    normalized_text TEXT,
    language_code VARCHAR(32) NOT NULL,
    dialect_label VARCHAR(128),
    region_label VARCHAR(128),
    access_tier VARCHAR(16) NOT NULL CHECK (access_tier IN ('public', 'restricted', 'private')),
    source_id VARCHAR(128) NOT NULL REFERENCES sources(source_id),
    license VARCHAR(128) NOT NULL,
    verification_status VARCHAR(32) NOT NULL CHECK (verification_status IN ('unverified', 'community_reviewed', 'expert_verified')),
    audio_path TEXT,
    translation_text TEXT,
    notes TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS review_logs (
    review_id BIGSERIAL PRIMARY KEY,
    entry_id VARCHAR(128) NOT NULL REFERENCES linguistic_entries(id) ON DELETE CASCADE,
    reviewer_id VARCHAR(128) NOT NULL,
    previous_status VARCHAR(32),
    new_status VARCHAR(32) NOT NULL,
    comment TEXT,
    reviewed_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_entries_module ON linguistic_entries(module);
CREATE INDEX IF NOT EXISTS idx_entries_tier ON linguistic_entries(access_tier);
CREATE INDEX IF NOT EXISTS idx_entries_lang ON linguistic_entries(language_code);
