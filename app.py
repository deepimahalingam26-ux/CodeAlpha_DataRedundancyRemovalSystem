from flask import Flask, render_template, request

app = Flask(__name__)

emails = []

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        email = request.form["email"]

        if email in emails:
            message = "Duplicate Data Found!"
        else:
            emails.append(email)
            message = "Data Added Successfully!"

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)