from flask import Flask, render_template, request
import sqlite3
import uuid

from database import init_db
from certificate_generator import create_pdf

app = Flask(__name__)

init_db()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["GET", "POST"])
def generate():

    if request.method == "POST":

        name = request.form["name"]
        course = request.form["course"]
        college = request.form["college"]

        cert_id = str(uuid.uuid4())[:8].upper()

        conn = sqlite3.connect("database.db")
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO certificates VALUES(?,?,?,?)",
            (cert_id, name, course, college)
        )

        conn.commit()
        conn.close()

        create_pdf(cert_id, name, course, college)

        return f"""
        <h2>Certificate Generated Successfully</h2>

        <h3>ID : {cert_id}</h3>

        <a href="/verify/{cert_id}">
        Verify Certificate
        </a>
        """

    return render_template("generate.html")


@app.route("/verify/<cert_id>")
def verify(cert_id):

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM certificates WHERE certificate_id=?",
        (cert_id,)
    )

    data = cur.fetchone()

    conn.close()

    return render_template("verify.html", data=data)


if __name__ == "__main__":
    app.run(debug=True)