from flask import Flask, request, jsonify
from stellar_sdk_utils import create_account, establish_trustline, send_asset, swap_asset, get_balance
from crud_postgres import insert_transaction
import os

app = Flask(__name__)

@app.route("/create_account", methods=["GET"])
def api_create_account():
    return jsonify(create_account())

@app.route("/trustline", methods=["POST"])
def api_trustline():
    return jsonify(establish_trustline(request.json["secret"]))

@app.route("/send", methods=["POST"])
def api_send():
    data = request.json
    tx = send_asset(data["sender_secret"], data["receiver_public"], data["amount"])
    insert_transaction({"id": tx["id"], "from": data["sender_secret"], "to": data["receiver_public"], "amount": data["amount"], "asset": os.getenv("ASSET_CODE")})
    return jsonify(tx)

@app.route("/swap", methods=["POST"])
def api_swap():
    data = request.json
    tx = swap_asset(data["sender_secret"], data["dest_asset_code"], data["dest_asset_issuer"], data["dest_amount"])
    return jsonify(tx)

@app.route("/balance/<account_id>", methods=["GET"])
def api_balance(account_id):
    return jsonify(get_balance(account_id))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
