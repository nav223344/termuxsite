from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return open("index.html").read()

@app.route("/hash", methods=["POST"])
def hash_text():
    import hashlib
    text = request.form["text"]
    h = hashlib.md5(text.encode()).hexdigest()
    return f"<h3>MD5 Hash:</h3><p>{h}</p><a href='/'>🔙 Back</a>"

app.run(host="0.0.0.0", port=8080)
