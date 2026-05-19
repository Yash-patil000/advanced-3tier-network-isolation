from flask import Flask, jsonify
import os
import socket
import mariadb

app = Flask(__name__)

DB_HOST = os.getenv('DB_HOST', 'db.internal')
DB_USER = "root"
DB_PASS = os.getenv('MYSQL_ROOT_PASSWORD', 'secret')

@app.route('/health')
def health_check():

    status = {
        "tier": "App-Tier (Middleware)",
        "database_connectivity": "Down",
        "hostname": socket.gethostname()
    }

    try:
        conn = mariadb.connect(
            user=DB_USER,
            password=DB_PASS,
            host=DB_HOST,
            port=3306
        )

        status["database_connectivity"] = "UP"

        conn.close()

    except Exception as e:

        status["database_connectivity"] = f"Down: {str(e)}"

    return jsonify(status)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )
