from flask import Flask, jsonify, render_template, request
from pymongo import MongoClient

app = Flask(__name__)

# MongoDB connection
client = MongoClient("YOUR_MONGODB_CONNECTION_STRING") # removed because free tier being used for other project

db = client["tutedude"]
todo_collection = db["todos"]


@app.route('/api')
def api():
    return jsonify({
        "name": "Tutedude",
        "message": "Hello from Flask API",
        "status": "success"
    })


@app.route('/')
def home():
    return render_template('index.html')


# POST API to save todo items
@app.route('/submittodoitem', methods=['POST'])
def submit_todo_item():

    data = request.get_json()

    item_name = data.get('itemName')
    item_description = data.get('itemDescription')

    if not item_name or not item_description:
        return jsonify({"error": "Both fields are required"}), 400

    todo_collection.insert_one({
        "itemName": item_name,
        "itemDescription": item_description
    })

    return jsonify({
        "message": "Todo item saved successfully"
    }), 201


if __name__ == '__main__':
    app.run(debug=True)