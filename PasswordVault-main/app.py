from flask import Flask, render_template, request, redirect, session, flash
import sqlite3, os, pyotp, qrcode, io, base64
from cryptography.fernet import Fernet

app = Flask(__name__)
app.secret_key = "supersecretkey"

# --- Encryption Setup ---
if not os.path.exists("vault.key"):
    with open("vault.key", "wb") as f:
        f.write(Fernet.generate_key())
with open("vault.key", "rb") as f:
    cipher = Fernet(f.read())

DB = "database.db"

# --- Database Setup ---
def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE,
                    pin TEXT,
                    secret TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS vault(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER,
                    website TEXT,
                    password TEXT,
                    FOREIGN KEY(user_id) REFERENCES users(id))''')
    conn.commit()
    conn.close()

init_db()

# --- Routes ---
def home():
    return render_template("home.html")

def register():
    if request.method == "POST":
        username = request.form.get("username")
        pin = request.form.get("pin")
        secret = pyotp.random_base32()

        conn = sqlite3.connect(DB)
        c = conn.cursor()
        try:
            c.execute("INSERT INTO users(username, pin, secret) VALUES(?,?,?)", (username, pin, secret))
            conn.commit()
        except:
            flash("Username already exists!")
            conn.close()
            return redirect("/register")
        conn.close()

        # Generate QR code in memory
        uri = pyotp.TOTP(secret).provisioning_uri(name=username, issuer_name="PasswordVault")
        img = qrcode.make(uri)
        buf = io.BytesIO()
        img.save(buf, format='PNG')
        buf.seek(0)
        img_base64 = base64.b64encode(buf.read()).decode()

        # Render QR code directly in template
        return render_template("show_qr.html", qr_code=img_base64)

    return render_template("register.html")

def login():
    if request.method == "POST":
        username = request.form.get("username")
        pin = request.form.get("pin")

        conn = sqlite3.connect(DB)
        c = conn.cursor()
        c.execute("SELECT id, secret FROM users WHERE username=? AND pin=?", (username, pin))
        user = c.fetchone()
        conn.close()

        if user:
            session["user_id"] = user[0]
            session["secret"] = user[1]
            session["username"] = username
            return redirect("/otp")
        flash("Invalid credentials!")
        return redirect("/login")
    return render_template("login.html")

def otp():
    if request.method == "POST":
        code = request.form.get("otp")
        totp = pyotp.TOTP(session["secret"])
        if totp.verify(code):
            return redirect("/dashboard")  # Directly to dashboard
        flash("Invalid OTP!")
        return redirect("/otp")
    return render_template("otp.html")

def dashboard():
    if "user_id" not in session:
        return redirect("/")
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT website, password FROM vault WHERE user_id=?", (session["user_id"],))
    rows = c.fetchall()
    conn.close()

    decrypted = [(w, cipher.decrypt(p.encode()).decode()) for w, p in rows]
    return render_template("dashboard.html", entries=decrypted)

def add():
    if request.method == "POST":
        website = request.form.get("website")
        password = request.form.get("password")
        enc_pass = cipher.encrypt(password.encode()).decode()
        conn = sqlite3.connect(DB)
        c = conn.cursor()
        c.execute("INSERT INTO vault(user_id, website, password) VALUES(?,?,?)", (session["user_id"], website, enc_pass))
        conn.commit()
        conn.close()
        flash("Password added!")
        return redirect("/dashboard")
    return render_template("add.html")

def logout():
    session.clear()
    return redirect("/")

# --- Register Routes ---
app.add_url_rule("/", "home", home)
app.add_url_rule("/register", "register", register, methods=["GET", "POST"])
app.add_url_rule("/login", "login", login, methods=["GET", "POST"])
app.add_url_rule("/otp", "otp", otp, methods=["GET", "POST"])
app.add_url_rule("/dashboard", "dashboard", dashboard)
app.add_url_rule("/add", "add", add, methods=["GET", "POST"])
app.add_url_rule("/logout", "logout", logout)

# --- Run App ---
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
