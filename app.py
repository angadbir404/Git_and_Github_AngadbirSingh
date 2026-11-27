from flask import Flask, jsonify, render_template

app = Flask(__name__)

# Existing API route
@app.route('/api')
def api():
    return jsonify({
        "name": "Tutedude",
        "message": "Hello from Flask API",
        "status": "success"
    })

# New To-Do frontend route
@app.route('/')
def home():
    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)
    