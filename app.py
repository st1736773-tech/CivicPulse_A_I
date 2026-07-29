# ==========================================================
# CivicPulse AI
# app.py
# Main Flask Application
# ==========================================================

import os
from dotenv import load_dotenv

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash,
    jsonify
)

from database import (
    create_database,
    add_user,
    verify_user,
    get_user_profile,
    save_chat,
    save_fake_news,
    save_complaint,
    save_crowd_report,
    get_dashboard_stats,
    get_recent_activity
)

from ai import (
    chat_with_ai,
    detect_fake_news,
    analyze_complaint,
    generate_ai_report
)

from vision import analyze_crowd_image

from utils import (
    allowed_file,
    save_uploaded_file
)

# ==========================================================
# Configuration
# ==========================================================

load_dotenv()

app = Flask(__name__)

app.secret_key = os.getenv("SECRET_KEY")

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

create_database()

# ==========================================================
# Home
# ==========================================================

@app.route("/")
def home():

    return render_template("index.html")


# ==========================================================
# Register
# ==========================================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        success, message = add_user(

            request.form["name"],
            request.form["email"],
            request.form["password"]

        )

        flash(message)

        if success:
            return redirect(url_for("login"))

    return render_template("register.html")


# ==========================================================
# Login
# ==========================================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        user = verify_user(

            request.form["email"],
            request.form["password"]

        )

        if user:

            session["user"] = user["email"]

            flash("Welcome Back!")

            return redirect(url_for("dashboard"))

        flash("Invalid Login")

    return render_template("login.html")


# ==========================================================
# Logout
# ==========================================================

@app.route("/logout")
def logout():

    session.clear()

    flash("Logged Out Successfully")

    return redirect(url_for("login"))


# ==========================================================
# Dashboard
# ==========================================================

@app.route("/dashboard")
def dashboard():

    if "user" not in session:

        return redirect(url_for("login"))

    stats = get_dashboard_stats()

    activity = get_recent_activity()

    profile = get_user_profile(session["user"])

    return render_template(

        "dashboard.html",

        stats=stats,

        activity=activity,

        profile=profile

    )


# ==========================================================
# AI Chatbot
# ==========================================================

@app.route("/chatbot", methods=["GET", "POST"])
def chatbot():

    if "user" not in session:

        return redirect(url_for("login"))

    if request.method == "POST":

        question = request.form["message"]

        answer = chat_with_ai(question)

        save_chat(

            session["user"],

            question,

            answer

        )

        return jsonify({

            "answer": answer

        })

    return render_template("chatbot.html")


# ==========================================================
# Crowd Detection
# ==========================================================

@app.route("/crowd", methods=["GET", "POST"])
def crowd():

    result = None

    if request.method == "POST":

        image = request.files.get("image")

        if image and allowed_file(image.filename):

            filepath = save_uploaded_file(

                image,

                app.config["UPLOAD_FOLDER"]

            )

            result = analyze_crowd_image(filepath)

            save_crowd_report(

                image.filename,

                result["status"],

                "Calculated",

                result["analysis"]

            )

        else:

            flash("Please upload a valid image.")

    return render_template(

        "crowd.html",

        result=result

    )


# ==========================================================
# Fake News
# ==========================================================

@app.route("/fake-news", methods=["GET", "POST"])
def fake_news():

    result = None

    if request.method == "POST":

        news = request.form["news"]

        result = detect_fake_news(news)

        save_fake_news(

            news,

            result["status"],

            "AI Generated"

        )

    return render_template(

        "fake_news.html",

        result=result

    )


# ==========================================================
# Complaint Analyzer
# ==========================================================

@app.route("/complaint", methods=["GET", "POST"])
def complaint():

    result = None

    if request.method == "POST":

        complaint = request.form["complaint"]

        result = analyze_complaint(complaint)

        save_complaint(

            session["user"],

            complaint,

            "General",

            "Medium",

            "Municipal Department",

            "24 Hours"

        )

    return render_template(

        "complaint.html",

        result=result

    )


# ==========================================================
# AI Report
# ==========================================================

@app.route("/report")
def report():

    report = generate_ai_report()

    return render_template(

        "report.html",

        report=report

    )


# ==========================================================
# Profile
# ==========================================================

@app.route("/profile")
def profile():

    if "user" not in session:

        return redirect(url_for("login"))

    profile = get_user_profile(

        session["user"]

    )

    return render_template(

        "profile.html",

        profile=profile

    )


# ==========================================================
# API Status
# ==========================================================

@app.route("/api/status")
def api_status():

    return jsonify({

        "status": "Running",

        "AI": "Gemini",

        "Database": "Connected"

    })


# ==========================================================
# Error Pages
# ==========================================================

@app.errorhandler(404)
def page_not_found(error):

    return render_template(

        "404.html"

    ), 404


@app.errorhandler(500)
def internal_error(error):

    return render_template(

        "500.html"

    ), 500


# ==========================================================
# Run
# ==========================================================

if __name__ == "__main__":

    app.run(

        debug=True,

        host="0.0.0.0",

        port=5000

    )