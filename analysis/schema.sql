-- Interloquial Experiment Database Schema
-- Run this in your Supabase SQL editor

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Participants table
CREATE TABLE IF NOT EXISTS participants (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    pseudonym TEXT NOT NULL,
    email TEXT,
    is_anonymous BOOLEAN DEFAULT false,
    consent_given BOOLEAN NOT NULL DEFAULT false,
    marketing_consent BOOLEAN DEFAULT false,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    completed_at TIMESTAMPTZ,
    style_order JSONB,
    withdrawn BOOLEAN DEFAULT false
);

-- Outputs table (the 9 AI-generated outputs to be evaluated)
-- NOTE: For art outputs, token_count_output should be set to 1500 (estimated constant)
-- See experiment protocol Appendix C for justification
CREATE TABLE IF NOT EXISTS outputs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    category TEXT NOT NULL CHECK (category IN ('app', 'prose', 'art')),
    style TEXT NOT NULL CHECK (style IN ('minimal', 'instruction', 'interloquial')),
    token_count_input INTEGER,
    token_count_output INTEGER,  -- For art: use 1500 as constant estimate
    iterations INTEGER,
    rework_count INTEGER,
    content_url TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Responses table (participant ratings)
CREATE TABLE IF NOT EXISTS responses (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    participant_id UUID REFERENCES participants(id) ON DELETE CASCADE,
    output_id UUID REFERENCES outputs(id),
    category TEXT NOT NULL CHECK (category IN ('app', 'prose', 'art')),
    style TEXT NOT NULL CHECK (style IN ('minimal', 'instruction', 'interloquial')),
    dimension_1_score INTEGER CHECK (dimension_1_score BETWEEN 1 AND 5),
    dimension_2_score INTEGER CHECK (dimension_2_score BETWEEN 1 AND 5),
    dimension_3_score INTEGER CHECK (dimension_3_score BETWEEN 1 AND 5),
    free_text TEXT,
    display_label TEXT,
    sequence_position INTEGER,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_responses_participant ON responses(participant_id);
CREATE INDEX IF NOT EXISTS idx_responses_category ON responses(category);
CREATE INDEX IF NOT EXISTS idx_responses_style ON responses(style);
CREATE INDEX IF NOT EXISTS idx_participants_completed ON participants(completed_at);

-- Row Level Security (RLS)
ALTER TABLE participants ENABLE ROW LEVEL SECURITY;
ALTER TABLE outputs ENABLE ROW LEVEL SECURITY;
ALTER TABLE responses ENABLE ROW LEVEL SECURITY;

-- Allow anonymous inserts (for public experiment)
CREATE POLICY "Allow anonymous insert on participants"
    ON participants FOR INSERT
    TO anon
    WITH CHECK (true);

CREATE POLICY "Allow anonymous insert on responses"
    ON responses FOR INSERT
    TO anon
    WITH CHECK (true);

-- Allow SELECT on participants and responses (needed for INSERT...RETURNING)
CREATE POLICY "Allow anonymous select on participants"
    ON participants FOR SELECT
    TO anon
    USING (true);

CREATE POLICY "Allow anonymous select on responses"
    ON responses FOR SELECT
    TO anon
    USING (true);

-- Allow reading outputs (they're public content)
CREATE POLICY "Allow public read on outputs"
    ON outputs FOR SELECT
    TO anon
    USING (true);

-- Allow participants to update their own record
CREATE POLICY "Allow update own participant"
    ON participants FOR UPDATE
    TO anon
    USING (true)
    WITH CHECK (true);

-- Insert the 9 outputs (update content_url after creating the outputs)
INSERT INTO outputs (category, style, content_url) VALUES
    ('app', 'minimal', '/outputs/app-minimal/index.html'),
    ('app', 'instruction', '/outputs/app-instruction/index.html'),
    ('app', 'interloquial', '/outputs/app-interloquial/index.html'),
    ('prose', 'minimal', '/outputs/prose/minimal.txt'),
    ('prose', 'instruction', '/outputs/prose/instruction.txt'),
    ('prose', 'interloquial', '/outputs/prose/interloquial.txt'),
    ('art', 'minimal', '/outputs/art/minimal.png'),
    ('art', 'instruction', '/outputs/art/instruction.png'),
    ('art', 'interloquial', '/outputs/art/interloquial.png')
ON CONFLICT DO NOTHING;

-- View for analysis: aggregated scores by style
CREATE OR REPLACE VIEW style_scores AS
SELECT
    style,
    category,
    COUNT(*) as response_count,
    ROUND(AVG(dimension_1_score), 2) as avg_dimension_1,
    ROUND(AVG(dimension_2_score), 2) as avg_dimension_2,
    ROUND(AVG(dimension_3_score), 2) as avg_dimension_3,
    ROUND(AVG((dimension_1_score + dimension_2_score + dimension_3_score)::numeric / 3), 2) as avg_overall
FROM responses
GROUP BY style, category;

-- View for analysis: overall style comparison
CREATE OR REPLACE VIEW style_comparison AS
SELECT
    style,
    COUNT(*) as total_responses,
    ROUND(AVG(dimension_1_score), 2) as avg_dimension_1,
    ROUND(AVG(dimension_2_score), 2) as avg_dimension_2,
    ROUND(AVG(dimension_3_score), 2) as avg_dimension_3,
    ROUND(AVG((dimension_1_score + dimension_2_score + dimension_3_score)::numeric / 3), 2) as avg_overall,
    ROUND(STDDEV((dimension_1_score + dimension_2_score + dimension_3_score)::numeric / 3), 2) as std_overall
FROM responses
GROUP BY style;
