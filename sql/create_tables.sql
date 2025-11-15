CREATE TABLE IF NOT EXISTS youtube_videos (
  video_id TEXT PRIMARY KEY,
  published_at TIMESTAMPTZ,
  channel_id TEXT,
  channel_title TEXT,
  title TEXT,
  description TEXT,
  category_id TEXT,
  duration_seconds INT,
  view_count BIGINT,
  like_count BIGINT,
  comment_count BIGINT,
  tags TEXT[],
  region_code TEXT,
  load_date DATE DEFAULT CURRENT_DATE
);
