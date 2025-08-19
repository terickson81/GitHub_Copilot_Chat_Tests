-- Simple seed for 'orders' table.
-- Run after Spring Boot has created the schema.
INSERT INTO orders (customer_email, amount, created_at) VALUES
 ('alice@example.com', 19.99, NOW() - INTERVAL '9 days'),
 ('bob@example.com', 59.50,  NOW() - INTERVAL '9 days'),
 ('carol@example.com', 12.00, NOW() - INTERVAL '8 days'),
 ('dan@example.com',   200.00, NOW() - INTERVAL '8 days'),
 ('eve@example.com',   44.25, NOW() - INTERVAL '7 days'),
 ('frank@example.com', 78.10, NOW() - INTERVAL '7 days'),
 ('gina@example.com',  15.75, NOW() - INTERVAL '6 days'),
 ('henry@example.com', 29.99, NOW() - INTERVAL '6 days'),
 ('ian@example.com',   9.50,  NOW() - INTERVAL '5 days'),
 ('jane@example.com',  120.00,NOW() - INTERVAL '5 days'),
 ('kate@example.com',  33.30, NOW() - INTERVAL '4 days'),
 ('leo@example.com',   47.80, NOW() - INTERVAL '4 days'),
 ('maya@example.com',  88.00, NOW() - INTERVAL '3 days'),
 ('nick@example.com',  11.49, NOW() - INTERVAL '3 days'),
 ('olga@example.com',  240.00,NOW() - INTERVAL '2 days'),
 ('paul@example.com',  19.95, NOW() - INTERVAL '2 days'),
 ('quinn@example.com', 5.00,  NOW() - INTERVAL '1 day'),
 ('ruth@example.com',  16.49, NOW() - INTERVAL '1 day'),
 ('sam@example.com',   60.00, NOW() - INTERVAL '12 hours'),
 ('tina@example.com',  99.99, NOW() - INTERVAL '1 hour');
