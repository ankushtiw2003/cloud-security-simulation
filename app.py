# Cloud Security Simulation — Updated app.py
import webbrowser
from threading import Timer
from flask import (
    Flask,
    request,
    render_template_string,
    send_from_directory,
    abort
)

from werkzeug.utils import secure_filename
from pathlib import Path

from database.db import initialize_database, get_all_results
from encryption.file_encryption import encrypt_file
from decryption.file_decryption import decrypt_file


# ==========================================
# PROJECT DIRECTORIES
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

UPLOAD_FOLDER = BASE_DIR / "uploads"
ENCRYPTED_FOLDER = BASE_DIR / "encrypted_files"
DECRYPTED_FOLDER = BASE_DIR / "decrypted_files"
KEY_FOLDER = BASE_DIR / "keys"

for folder in [
    UPLOAD_FOLDER,
    ENCRYPTED_FOLDER,
    DECRYPTED_FOLDER,
    KEY_FOLDER
]:
    folder.mkdir(parents=True, exist_ok=True)


# ==========================================
# FLASK APPLICATION
# ==========================================

app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = str(UPLOAD_FOLDER)
app.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024

ALLOWED_EXTENSIONS = {
    "txt", "pdf", "csv", "jpg", "jpeg",
    "png", "docx", "xlsx"
}


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )


initialize_database()


# ==========================================
# COMMON DESIGN
# ==========================================

STYLE = """
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: #f1f5f9;
    color: #1e293b;
}

.navbar {
    background: #0f172a;
    color: white;
    padding: 18px 7%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 15px;
}

.brand {
    font-size: 21px;
    font-weight: bold;
}

.nav-links {
    display: flex;
    gap: 20px;
    flex-wrap: wrap;
}

.nav-links a {
    color: #e2e8f0;
    text-decoration: none;
    font-size: 14px;
}

.nav-links a:hover {
    color: #38bdf8;
}

.container {
    width: 90%;
    max-width: 1150px;
    margin: 35px auto;
}

.hero {
    background: linear-gradient(135deg, #0f172a, #1d4ed8);
    color: white;
    padding: 40px;
    border-radius: 15px;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 32px;
    margin-top: 0;
}

.hero p {
    color: #dbeafe;
    line-height: 1.7;
}

.section-title {
    margin: 30px 0 18px;
}

.cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
    gap: 18px;
}

.card {
    background: white;
    padding: 23px;
    border-radius: 12px;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.06);
}

.card h3 {
    margin-top: 0;
    color: #64748b;
    font-size: 15px;
}

.metric {
    font-size: 30px;
    font-weight: bold;
    color: #1d4ed8;
}

.status {
    color: #15803d;
    font-weight: bold;
}

.panel {
    background: white;
    padding: 28px;
    border-radius: 12px;
    margin-top: 22px;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.05);
}

button, .button {
    display: inline-block;
    background: #2563eb;
    color: white;
    padding: 12px 20px;
    border: none;
    border-radius: 7px;
    cursor: pointer;
    text-decoration: none;
    font-size: 14px;
}

button:hover, .button:hover {
    background: #1d4ed8;
}

input[type=file] {
    display: block;
    margin: 18px 0;
    max-width: 100%;
}

a {
    color: #2563eb;
}

table {
    width: 100%;
    border-collapse: collapse;
    background: white;
}

th, td {
    padding: 13px;
    border-bottom: 1px solid #e2e8f0;
    text-align: left;
}

th {
    background: #eff6ff;
    color: #1e40af;
}

.table-wrap {
    overflow-x: auto;
}

.footer {
    text-align: center;
    padding: 25px;
    color: #64748b;
    font-size: 13px;
}

@media (max-width: 600px) {
    .navbar {
        padding: 18px 5%;
    }

    .container {
        width: 92%;
        margin: 22px auto;
    }

    .hero {
        padding: 25px;
    }

    .hero h1 {
        font-size: 25px;
    }

    .nav-links {
        gap: 12px;
    }
}
"""


def render_page(title, body_template, **context):

    page_template = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{{ title }}</title>
        <style>{{ styles|safe }}</style>
    </head>

    <body>

        <nav class="navbar">
            <div class="brand">CloudSecure</div>

            <div class="nav-links">
                <a href="/">Home</a>
                <a href="/dashboard">Dashboard</a>
                <a href="/results">Performance Results</a>
            </div>
        </nav>

        {{ body|safe }}

        <footer class="footer">
            Cloud Security Simulation | Secure Data Storage and Transfer
        </footer>

    </body>
    </html>
    """

    body = render_template_string(body_template, **context)

    return render_template_string(
        page_template,
        title=title,
        styles=STYLE,
        body=body
    )


# ==========================================
# HOMEPAGE
# ==========================================

@app.route("/")
def home():

    return render_page(
        "Cloud Security Simulation",
        """
        <main class="container">

            <section class="hero">
                <h1>Cloud Security Simulation</h1>

                <p>
                    A secure file storage and data transfer simulation
                    using encryption, decryption and integrity verification.
                </p>

                <a href="/dashboard" class="button">
                    Open Dashboard
                </a>
            </section>

            <section class="panel">
                <h2>Upload Your File</h2>

                <p>
                    Select a supported file to upload and encrypt securely.
                </p>

                <form action="/upload"
                      method="POST"
                      enctype="multipart/form-data">

                    <input type="file" name="file" required>

                    <button type="submit">Upload File</button>

                </form>
            </section>

            <h2 class="section-title">Project Features</h2>

            <section class="cards">

                <div class="card">
                    <h3>File Encryption</h3>
                    <p>Protect files using Fernet encryption.</p>
                </div>

                <div class="card">
                    <h3>File Decryption</h3>
                    <p>Recover encrypted files using their keys.</p>
                </div>

                <div class="card">
                    <h3>Data Integrity</h3>
                    <p>Use SHA-256 hashing to verify file content.</p>
                </div>

                <div class="card">
                    <h3>Performance Monitoring</h3>
                    <p>Measure encryption and decryption performance.</p>
                </div>

            </section>

        </main>
        """
    )


# ==========================================
# UPLOAD FILE
# ==========================================

@app.route("/upload", methods=["POST"])
def upload_file():

    if "file" not in request.files:
        return "No file selected!", 400

    file = request.files["file"]

    if file.filename == "":
        return "Please select a file!", 400

    if not allowed_file(file.filename):
        return "File type not supported!", 400

    filename = secure_filename(file.filename)

    if not filename:
        return "Invalid filename!", 400

    file_path = UPLOAD_FOLDER / filename
    file.save(file_path)

    return render_page(
        "File Uploaded",
        """
        <main class="container">
            <div class="panel">

                <h1>File Uploaded Successfully!</h1>

                <p><strong>File:</strong> {{ filename }}</p>

                <form action="/encrypt/{{ filename }}" method="POST">
                    <button type="submit">Encrypt File</button>
                </form>

                <br>

                <a href="/download/{{ filename }}">
                    Download Original File
                </a>

                <br><br>

                <a href="/">Home</a>

            </div>
        </main>
        """,
        filename=filename
    )


# ==========================================
# DOWNLOAD ORIGINAL FILE
# ==========================================

@app.route("/download/<filename>")
def download_file(filename):

    filename = secure_filename(filename)

    if not (UPLOAD_FOLDER / filename).is_file():
        abort(404)

    return send_from_directory(
        UPLOAD_FOLDER,
        filename,
        as_attachment=True
    )


# ==========================================
# ENCRYPT FILE
# ==========================================

@app.route("/encrypt/<filename>", methods=["POST"])
def encrypt_uploaded_file(filename):

    filename = secure_filename(filename)

    original_file = UPLOAD_FOLDER / filename

    if not original_file.is_file():
        abort(404)

    if not allowed_file(filename):
        return "File type not supported!", 400

    try:

        encrypted_file, key_file = encrypt_file(original_file)

        encrypted_filename = filename + ".encrypted"

        return render_page(
            "File Encrypted",
            """
            <main class="container">
                <div class="panel">

                    <h1>File Encrypted Successfully!</h1>

                    <p><strong>Original File:</strong> {{ filename }}</p>

                    <p><strong>Encrypted File:</strong>
                       {{ encrypted_filename }}</p>

                    <p class="status">
                        Encryption key generated successfully.
                    </p>

                    <a class="button"
                       href="/download-encrypted/{{ encrypted_filename }}">
                        Download Encrypted File
                    </a>

                    <br><br>

                    <form action="/decrypt/{{ filename }}" method="POST">
                        <button type="submit">Decrypt File</button>
                    </form>

                    <br>

                    <a href="/">Home</a>

                </div>
            </main>
            """,
            filename=filename,
            encrypted_filename=encrypted_filename
        )

    except Exception:

        app.logger.exception("File encryption failed")

        return "Encryption failed. Please check the application logs.", 500


# ==========================================
# DOWNLOAD ENCRYPTED FILE
# ==========================================

@app.route("/download-encrypted/<filename>")
def download_encrypted_file(filename):

    filename = secure_filename(filename)

    if not (ENCRYPTED_FOLDER / filename).is_file():
        abort(404)

    return send_from_directory(
        ENCRYPTED_FOLDER,
        filename,
        as_attachment=True
    )


# ==========================================
# DECRYPT FILE
# ==========================================

@app.route("/decrypt/<filename>", methods=["POST"])
def decrypt_uploaded_file(filename):

    filename = secure_filename(filename)

    encrypted_file = ENCRYPTED_FOLDER / (
        filename + ".encrypted"
    )

    key_file = KEY_FOLDER / (
        filename + ".key"
    )

    if not encrypted_file.is_file():
        abort(404)

    if not key_file.is_file():
        return "Encryption key not found!", 404

    try:

        decrypted_file, decrypted_hash = decrypt_file(
            encrypted_file,
            key_file
        )

        decrypted_filename = Path(decrypted_file).name

        return render_page(
            "File Decrypted",
            """
            <main class="container">
                <div class="panel">

                    <h1>File Decrypted Successfully!</h1>

                    <p><strong>Original File:</strong> {{ filename }}</p>

                    <p><strong>Decrypted File:</strong>
                       {{ decrypted_filename }}</p>

                    <h3>SHA-256 Hash</h3>

                    <p style="word-break:break-all;">
                        {{ decrypted_hash }}
                    </p>

                    <a class="button"
                       href="/download-decrypted/{{ decrypted_filename }}">
                        Download Decrypted File
                    </a>

                    <br><br>

                    <a href="/">Home</a>

                </div>
            </main>
            """,
            filename=filename,
            decrypted_filename=decrypted_filename,
            decrypted_hash=decrypted_hash
        )

    except Exception:

        app.logger.exception("File decryption failed")

        return "Decryption failed. Please check the application logs.", 500


# ==========================================
# DOWNLOAD DECRYPTED FILE
# ==========================================

@app.route("/download-decrypted/<filename>")
def download_decrypted_file(filename):

    filename = secure_filename(filename)

    if not (DECRYPTED_FOLDER / filename).is_file():
        abort(404)

    return send_from_directory(
        DECRYPTED_FOLDER,
        filename,
        as_attachment=True
    )


# ==========================================
# DASHBOARD
# ==========================================

@app.route("/dashboard")
def dashboard():

    results = get_all_results()

    uploaded_count = sum(
        1 for item in UPLOAD_FOLDER.iterdir()
        if item.is_file()
    )

    encrypted_count = sum(
        1 for item in ENCRYPTED_FOLDER.iterdir()
        if item.is_file()
    )

    decrypted_count = sum(
        1 for item in DECRYPTED_FOLDER.iterdir()
        if item.is_file()
    )

    return render_page(
        "Cloud Security Dashboard",
        """
        <main class="container">

            <section class="hero">
                <h1>Security Dashboard</h1>

                <p>
                    Monitor your secure file operations and
                    application performance from one place.
                </p>
            </section>

            <h2 class="section-title">Project Overview</h2>

            <section class="cards">

                <div class="card">
                    <h3>Performance Records</h3>
                    <div class="metric">{{ results|length }}</div>
                    <p>Saved database records</p>
                </div>

                <div class="card">
                    <h3>Uploaded Files</h3>
                    <div class="metric">{{ uploaded_count }}</div>
                    <p>Files in upload storage</p>
                </div>

                <div class="card">
                    <h3>Encrypted Files</h3>
                    <div class="metric">{{ encrypted_count }}</div>
                    <p>Files in encrypted storage</p>
                </div>

                <div class="card">
                    <h3>Decrypted Files</h3>
                    <div class="metric">{{ decrypted_count }}</div>
                    <p>Files in decrypted storage</p>
                </div>

            </section>

            <h2 class="section-title">Security Features</h2>

            <section class="cards">

                <div class="card">
                    <h3>File Encryption</h3>
                    <p class="status">● Available</p>
                    <p>Fernet-based file encryption</p>
                </div>

                <div class="card">
                    <h3>File Decryption</h3>
                    <p class="status">● Available</p>
                    <p>Encrypted file recovery</p>
                </div>

                <div class="card">
                    <h3>Secure Upload</h3>
                    <p class="status">● Available</p>
                    <p>File type validation and upload</p>
                </div>

                <div class="card">
                    <h3>Integrity Verification</h3>
                    <p class="status">● Available</p>
                    <p>SHA-256 hash calculation</p>
                </div>

            </section>

            <section class="panel">

                <h2>Quick Actions</h2>

                <p>
                    <a class="button" href="/">
                        Upload a File
                    </a>

                    <a class="button" href="/results">
                        View Performance Results
                    </a>
                </p>

                <p>
                    Performance records will appear here after
                    benchmark results are saved to the database.
                </p>

            </section>

        </main>
        """,
        results=results,
        uploaded_count=uploaded_count,
        encrypted_count=encrypted_count,
        decrypted_count=decrypted_count
    )


# ==========================================
# PERFORMANCE RESULTS
# ==========================================

@app.route("/results")
def results():

    records = get_all_results()

    return render_page(
        "Performance Results",
        """
        <main class="container">

            <section class="hero">
                <h1>Performance Results</h1>

                <p>
                    View saved encryption and decryption
                    performance records.
                </p>
            </section>

            <section class="panel">

                <h2>Total Records: {{ records|length }}</h2>

                {% if records %}

                <div class="table-wrap">

                    <table>

                        <tr>
                            <th>ID</th>
                            <th>Timestamp</th>
                            <th>Data Size</th>
                            <th>Encryption Time</th>
                            <th>Decryption Time</th>
                            <th>CPU Usage</th>
                            <th>Memory Usage</th>
                            <th>Integrity</th>
                        </tr>

                        {% for record in records %}

                        <tr>
                            {% for value in record %}
                            <td>{{ value }}</td>
                            {% endfor %}
                        </tr>

                        {% endfor %}

                    </table>

                </div>

                {% else %}

                    <p>No performance records available yet.</p>

                {% endif %}

                <br>

                <a href="/dashboard">Back to Dashboard</a>

            </section>

        </main>
        """,
        records=records
    )


# ==========================================
# HANDLE LARGE FILE ERRORS
# ==========================================

@app.errorhandler(413)
def file_too_large(error):

    return "File is too large. Maximum size is 50 MB.", 413



# ==========================================
# START APPLICATION
# ==========================================

if __name__ == "__main__":

    HOST = "127.0.0.1"
    PORT = 5001

    URL = f"http://{HOST}:{PORT}"

    print("Starting Cloud Security Simulation...")
    print(f"Website: {URL}")
    print(f"Dashboard: {URL}/dashboard")

    # Automatically open website in browser
    Timer(
        1.5,
        lambda: webbrowser.open(URL)
    ).start()

    app.run(
        debug=True,
        host=HOST,
        port=PORT,
        use_reloader=False
    )
