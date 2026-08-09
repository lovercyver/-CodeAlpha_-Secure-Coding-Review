from flask import Flask, request, render_template
import subprocess
import hashlib
import yaml
import sqlite3
import os

app = Flask(__name__)

# 1. Hard-coded secret
API_KEY = "SECRET_API_KEY_123456"
DATABASE_PASSWORD = "admin123"


# 2. Weak hashing
def create_hash(password):
    return hashlib.sha1(password.encode()).hexdigest()


# 3. Command execution
@app.route("/system", methods=["POST"])
def system_command():

    command = request.form.get("command")

    try:
        result = subprocess.Popen(
            command,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )

        output, error = result.communicate()

        return render_template(
            "index.html",
            result=output.decode()
        )

    except Exception as e:
        return render_template(
            "index.html",
            result=str(e)
        )


# 4. Unsafe YAML loading
@app.route("/yaml", methods=["POST"])
def yaml_test():

    data = request.form.get("yaml_data")

    try:
        result = yaml.load(
            data,
            Loader=yaml.Loader
        )

        return render_template(
            "index.html",
            result=str(result)
        )

    except Exception as e:
        return render_template(
            "index.html",
            result=str(e)
        )


# 5. SQL query construction
@app.route("/user", methods=["POST"])
def find_user():

    username = request.form.get("username")

    connection = sqlite3.connect("users.db")

    cursor = connection.cursor()

    query = "SELECT * FROM users WHERE username = '" + username + "'"

    try:

        cursor.execute(query)

        user = cursor.fetchall()

        return render_template(
            "index.html",
            result=str(user)
        )

    except Exception as e:

        return render_template(
            "index.html",
            result=str(e)
        )

    finally:

        connection.close()


# 6. Password stored in plain text
@app.route("/save", methods=["POST"])
def save_password():

    username = request.form.get("username")
    password = request.form.get("password")

    with open("credentials.txt", "a") as file:

        file.write(
            f"Username: {username}, Password: {password}\n"
        )

    return render_template(
        "index.html",
        result="Credentials saved."
    )


# 7. Debug mode enabled
@app.route("/")
def home():

    return render_template("index.html")


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
