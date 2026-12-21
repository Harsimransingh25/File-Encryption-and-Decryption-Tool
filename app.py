
import os
import tempfile

from flask import (
    Flask,
    render_template,
    request,
    send_file,
    flash,
    redirect,
    url_for
)

from werkzeug.utils import secure_filename
from encryption import encrypt_file, decrypt_file
from database import create_database, add_history, get_history


app = Flask(__name__)
app.secret_key = os.urandom(32)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024

# Create database automatically
create_database()


@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        uploaded_file = request.files.get("file")
        password = request.form.get("password", "")
        action = request.form.get("action")

        if not uploaded_file or not uploaded_file.filename:
            flash("Please select a file.")
            return redirect(url_for("index"))

        if not password:
            flash("Please enter a password.")
            return redirect(url_for("index"))

        filename = secure_filename(uploaded_file.filename)

        if not filename:
            flash("Invalid filename.")
            return redirect(url_for("index"))

        if action not in ("encrypt", "decrypt"):
            flash("Invalid operation.")
            return redirect(url_for("index"))

        suffix = ".enc" if action == "encrypt" else ".decrypted"

        input_fd, input_path = tempfile.mkstemp(
            dir=UPLOAD_FOLDER,
            prefix="input_"
        )

        output_fd, output_path = tempfile.mkstemp(
            dir=UPLOAD_FOLDER,
            prefix="output_"
        )

        os.close(input_fd)
        os.close(output_fd)

        try:

            uploaded_file.save(input_path)

            # Perform encryption or decryption
            if action == "encrypt":
                encrypt_file(input_path, output_path, password)
            else:
                decrypt_file(input_path, output_path, password)

            # Save operation in database
            add_history(
                filename,
                action.capitalize(),
                "Success"
            )

            output_name = filename + suffix

            # Send file to browser
            response = send_file(
                output_path,
                as_attachment=True,
                download_name=output_name
            )

            # Delete temporary files after response closes
            def cleanup():
                for path in (input_path, output_path):
                    try:
                        if os.path.exists(path):
                            os.remove(path)
                    except OSError:
                        app.logger.exception(
                            "Temporary file cleanup failed"
                        )

            response.call_on_close(cleanup)

            flash("File encrypted successfully!" if action == "encrypt" else "File decrypted successfully!")
            return response

        except Exception:

            for path in (input_path, output_path):
                try:
                    if os.path.exists(path):
                        os.remove(path)
                except OSError:
                    pass

            app.logger.exception("File operation failed")

            flash("Operation failed. Check your file and password.")
            return redirect(url_for("index"))

    return render_template("index.html")


# History page
@app.route("/history")
def history():

    records = get_history()

    return render_template(
        "history.html",
        records=records
    )


if __name__ == "__main__":
    app.run(debug=True)
