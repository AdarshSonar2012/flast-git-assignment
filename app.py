from flask import Flask, request, jsonify
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client.todo_db
collection = db.items

@app.route("/submittodoitem", methods=["POST"])
def submit_todo():
    data = request.json
    item = {
        "itemName": data["itemName"],
        "itemDescription": data["itemDescription"]
    }
    collection.insert_one(item)
    return jsonify({"message": "Item stored"})
