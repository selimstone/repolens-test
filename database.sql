CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE
);

INSERT INTO users (id, name, email)
VALUES (1, 'RepoLens', 'test@example.com');

SELECT * FROM users;
