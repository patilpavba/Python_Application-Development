from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "Welcome to Python Application Development",
        "status": "Success"
    })

if __name__ == '__main__':
    app.run(debug=True)
