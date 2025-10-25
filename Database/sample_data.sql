-- Sample Data cho Demo Singleton Pattern

-- Thêm users mẫu
INSERT INTO users (username, email, created_at) VALUES
    ('admin', 'admin@example.com', datetime('now', '-30 days')),
    ('john_doe', 'john@example.com', datetime('now', '-20 days')),
    ('jane_smith', 'jane@example.com', datetime('now', '-15 days')),
    ('developer', 'dev@example.com', datetime('now', '-10 days')),
    ('tester', 'test@example.com', datetime('now', '-5 days'));

-- Thêm config mẫu
INSERT INTO config (key, value) VALUES
    ('app_name', 'Singleton Demo Application'),
    ('version', '1.0.0'),
    ('max_connections', '10'),
    ('debug_mode', 'true'),
    ('database_type', 'SQLite');

-- Thêm một số access logs mẫu
INSERT INTO access_logs (user_id, action, timestamp, thread_id) VALUES
    (1, 'login', datetime('now', '-2 hours'), 12345),
    (2, 'view_profile', datetime('now', '-1 hour'), 12346),
    (3, 'update_settings', datetime('now', '-30 minutes'), 12347),
    (1, 'query_data', datetime('now', '-15 minutes'), 12345),
    (4, 'login', datetime('now', '-10 minutes'), 12348);
