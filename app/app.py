from flask import Flask, jsonify
import psycopg2
import hvac
import time
import random
import string

app = Flask(__name__)

# Vault client
vault_client = hvac.Client(url="http://vault:8200", token="root")

# Wait for Vault to be ready
for i in range(5):
    if vault_client.is_authenticated():
        break
    time.sleep(2)

# Function to generate random passwords


def generate_password(length=12):
    return ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(length))

# Function to rotate secret


def rotate_secret():
    new_username = "vaultuser"
    new_password = generate_password()

    vault_client.secrets.kv.v2.create_or_update_secret(
        path="database",
        secret={"username": new_username, "password": new_password}
    )
    return {"username": new_username, "password": new_password}


# Initial secret rotation on startup
rotate_secret()


@app.route("/")
def home():
    return jsonify({"message": "Flask + Vault + Postgres working with rotation!"})


@app.route("/secret")
def get_secret():
    secret = vault_client.secrets.kv.v2.read_secret_version(path="database")
    return jsonify(secret["data"]["data"])


@app.route("/rotate")
def manual_rotate():
    creds = rotate_secret()
    return jsonify({"message": "Secret rotated", "new_credentials": creds})


@app.route("/db")
def get_db():
    secret = vault_client.secrets.kv.v2.read_secret_version(path="database")
    creds = secret["data"]["data"]

    try:
        conn = psycopg2.connect(
            dbname="vaultdb",
            user=creds["username"],
            password=creds["password"],
            host="postgres",
            port="5432"
        )
        cur = conn.cursor()
        cur.execute("SELECT * FROM test;")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return jsonify({"rows": rows})
    except Exception as e:
        return jsonify({"error": str(e)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
