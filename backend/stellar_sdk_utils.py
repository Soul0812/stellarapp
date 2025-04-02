from stellar_sdk import Keypair, Server, TransactionBuilder, Network, Asset, PathPaymentStrictSend
import os
from dotenv import load_dotenv

load_dotenv()
server = Server(os.getenv("HORIZON_URL"))

def create_account():
    kp = Keypair.random()
    return {"public": kp.public_key, "secret": kp.secret}

def establish_trustline(secret_key):
    kp = Keypair.from_secret(secret_key)
    account = server.load_account(kp.public_key)
    asset = Asset(os.getenv("ASSET_CODE"), os.getenv("ASSET_ISSUER"))
    tx = TransactionBuilder(account, Network.PUBLIC_NETWORK_PASSPHRASE, base_fee=100).append_change_trust_op(
        asset_code=asset.code, asset_issuer=asset.issuer).build()
    tx.sign(kp)
    return server.submit_transaction(tx)

def send_asset(sender_secret, receiver_public, amount):
    sender_kp = Keypair.from_secret(sender_secret)
    sender_account = server.load_account(sender_kp.public_key)
    asset = Asset(os.getenv("ASSET_CODE"), os.getenv("ASSET_ISSUER"))
    tx = TransactionBuilder(sender_account, Network.PUBLIC_NETWORK_PASSPHRASE, base_fee=100).append_payment_op(
        destination=receiver_public, amount=str(amount), asset=asset).build()
    tx.sign(sender_kp)
    return server.submit_transaction(tx)

def swap_asset(sender_secret, dest_asset_code, dest_asset_issuer, dest_amount):
    sender_kp = Keypair.from_secret(sender_secret)
    sender_account = server.load_account(sender_kp.public_key)
    send_asset_obj = Asset(os.getenv("ASSET_CODE"), os.getenv("ASSET_ISSUER"))
    dest_asset = Asset(dest_asset_code, dest_asset_issuer)
    tx = TransactionBuilder(sender_account, Network.PUBLIC_NETWORK_PASSPHRASE, base_fee=100).append_path_payment_strict_send_op(
        send_asset=send_asset_obj, send_amount="1", destination=sender_kp.public_key, dest_asset=dest_asset, dest_min=str(dest_amount), path=[]).build()
    tx.sign(sender_kp)
    return server.submit_transaction(tx)

def get_balance(account_id):
    balances = server.accounts().account_id(account_id).call()["balances"]
    return [{"asset_type": b.get("asset_type", "native"), "asset_code": b.get("asset_code", "XLM"), "balance": b["balance"]} for b in balances]
