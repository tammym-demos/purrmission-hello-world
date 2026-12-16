from flask import Flask, render_template, request

app = Flask(__name__)


@app.get("/")
def hello():
    name = request.args.get("name", "World").strip()
    if not 1 <= len(name) <= 80:
        return "Name must contain between 1 and 80 characters.", 400
    return render_template("index.html", name=name)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
