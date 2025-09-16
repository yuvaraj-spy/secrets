CREATE TABLE test (
    id SERIAL PRIMARY KEY,
    message TEXT
);

INSERT INTO test (message) VALUES ('Hello from Postgres!');
