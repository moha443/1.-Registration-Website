
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

# مكان حفظ قاعدة البيانات
DB_PATH = Path(__file__).with_name("registrations.db")


# إنشاء قاعدة البيانات والجدول تلقائيًا
def init_db():
    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            age INTEGER NOT NULL,
            qualification TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["POST"])
def register():
    full_name = request.form.get("full_name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    age_text = request.form.get("age", "").strip()
    qualification = request.form.get("qualification", "").strip()

    # التأكد من إدخال جميع البيانات
    if not all([full_name, email, phone, age_text, qualification]):
        flash("من فضلك أكمل جميع البيانات.")
        return redirect(url_for("home"))

    try:
        age = int(age_text)
        if age < 1 or age > 120:
            raise ValueError
    except ValueError:
        flash("من فضلك أدخل سنًا صحيحًا.")
        return redirect(url_for("home"))

    # حفظ البيانات في قاعدة البيانات
    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        INSERT INTO registrations
        (full_name, email, phone, age, qualification)
        VALUES (?, ?, ?, ?, ?)
    """, (full_name, email, phone, age, qualification))

    conn.commit()
    conn.close()

    flash("تم تسجيل بياناتك بنجاح!")
    return redirect(url_for("home"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
