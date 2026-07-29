from flask import Flask, render_template, request, redirect, url_for, flash
from database import (
    init_db,
    save_url,
    get_url_by_code,
    short_code_exists,
    increment_clicks
)
from utils import generate_short_code, is_valid_url

app = Flask(__name__)
app.secret_key = "url_shortener_secret"

# Fake domain shown in UI
DISPLAY_DOMAIN = "http://shorturl"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/shorten", methods=["POST"])
def shorten():

    original_url = request.form.get("url", "").strip()

    if not original_url:
        flash("Please enter a URL.", "error")
        return redirect(url_for("home"))

    if not is_valid_url(original_url):
        flash("Invalid URL.", "error")
        return redirect(url_for("home"))

    short_code = generate_short_code()

    while short_code_exists(short_code):
        short_code = generate_short_code()

    save_url(original_url, short_code)

    # Fake URL shown to the user
    display_url = f"{DISPLAY_DOMAIN}/{short_code}"

    # Actual working URL on localhost
    real_url = request.host_url.rstrip("/") + "/" + short_code

    return render_template(
        "index.html",
        display_url=display_url,
        real_url=real_url,
        short_code=short_code,
        original_url=original_url
    )


@app.route("/<short_code>")
def redirect_to_original(short_code):

    data = get_url_by_code(short_code)

    if data is None:
        return render_template(
            "index.html",
            error="Short URL not found."
        )

    increment_clicks(short_code)

    return redirect(data["original_url"])


@app.route("/stats/<short_code>")
def stats(short_code):

    data = get_url_by_code(short_code)

    if data is None:
        return "URL not found"

    return f"""
    <h2>Statistics</h2>

    <p><b>Original URL:</b> {data['original_url']}</p>

    <p><b>Short Code:</b> {data['short_code']}</p>

    <p><b>Clicks:</b> {data['clicks']}</p>

    <p><b>Created:</b> {data['created_at']}</p>

    <a href="/">Back</a>
    """


if __name__ == "__main__":

    init_db()

    app.run(debug=True)