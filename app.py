from flask import Flask, render_template
import mysql.connector

app = Flask(__name__)

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="YOUR_PASSWORD",
        database="face_security"
    )

@app.route("/")
def dashboard():
    return render_template("dashboard.html")

@app.route("/intruders")
def intruders():
    conn = get_connection()
    cur = conn.cursor(dictionary=True)

    cur.execute("SELECT * FROM intruders ORDER BY id DESC")
    data = cur.fetchall()

    cur.close()
    conn.close()

    return render_template("intruders.html", intruders=data)

@app.route("/authorized")
def authorized():
    conn = get_connection()
    cur = conn.cursor(dictionary=True)

    cur.execute("SELECT * FROM authorized_users")
    data = cur.fetchall()

    cur.close()
    conn.close()

    return render_template("authorized.html", users=data)

if __name__ == "__main__":
    app.run(debug=True)
