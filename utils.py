# ==========================================================
# CivicPulse AI - utils.py
# Utility Functions
# ==========================================================

import os
import uuid
from datetime import datetime
from werkzeug.utils import secure_filename

# ==========================================================
# Allowed Image Extensions
# ==========================================================

ALLOWED_EXTENSIONS = {
    "png",
    "jpg",
    "jpeg",
    "webp"
}


# ==========================================================
# Check File Extension
# ==========================================================

def allowed_file(filename):
    """
    Check whether uploaded file is allowed.
    """

    return (
        "." in filename and
        filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


# ==========================================================
# Save Uploaded File
# ==========================================================

def save_uploaded_file(file, upload_folder):
    """
    Save uploaded image with a unique filename.
    """

    os.makedirs(upload_folder, exist_ok=True)

    extension = file.filename.rsplit(".", 1)[1].lower()

    filename = f"{uuid.uuid4().hex}.{extension}"

    filename = secure_filename(filename)

    filepath = os.path.join(upload_folder, filename)

    file.save(filepath)

    return filepath


# ==========================================================
# Current Date & Time
# ==========================================================

def current_datetime():
    """
    Return current date and time.
    """

    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")


# ==========================================================
# Success Response
# ==========================================================

def success_response(message, data=None):

    return {
        "status": "success",
        "message": message,
        "data": data
    }


# ==========================================================
# Error Response
# ==========================================================

def error_response(message):

    return {
        "status": "error",
        "message": message
    }


# ==========================================================
# AI Service Status
# ==========================================================

def ai_status():

    return {
        "service": "Gemini AI",
        "status": "Online",
        "time": current_datetime()
    }


# ==========================================================
# Safety Score
# ==========================================================

def calculate_safety_score(
        crowd_reports,
        fake_news_reports,
        complaints):

    score = 100

    score -= crowd_reports * 2
    score -= fake_news_reports * 3
    score -= complaints

    score = max(score, 0)

    return score


# ==========================================================
# Dashboard Summary
# ==========================================================

def dashboard_summary(stats):

    return {
        "total_users": stats.get("users", 0),
        "crowd_reports": stats.get("crowd_reports", 0),
        "fake_news": stats.get("fake_news_reports", 0),
        "complaints": stats.get("complaints", 0),
        "generated_at": current_datetime()
    }


# ==========================================================
# Emergency Keywords
# ==========================================================

def is_emergency(text):

    keywords = [
        "fire",
        "bomb",
        "accident",
        "earthquake",
        "flood",
        "attack",
        "emergency",
        "help",
        "injury"
    ]

    text = text.lower()

    return any(word in text for word in keywords)