import time
import json  # Add this if missing
import requests
from urllib.parse import urlencode, urlparse
from keys import api_key, secret_key
from nacl.signing import SigningKey
from nacl.encoding import HexEncoder
from gen_sign import get_signature


# --- Endpoint and Method ---
method = "GET"
endpoint = "/trade/api/v2/orders"

# --- Timestamp ---
epoch_time = str(int(time.time() * 1000))

# --- Query Parameters ---
params = {
    "count": 500,
    "from_time": 1768003200000,
    "symbols": "icp/inr",
    "exchanges": "coinswitchx",
    "type": "limit",
    "status": "EXECUTED",
    "open": False
    
}
query_string = ('&', '?')[urlparse(endpoint).query == ''] + urlencode(params)
url = "https://coinswitch.co" + endpoint + query_string

payload ={}

# --- Signature ---

signature = get_signature(method, endpoint, params, epoch_time, secret_key)
# print("signature :",signature)

# --- Headers ---
headers = {
    "Content-Type": "application/json",
    "X-AUTH-APIKEY": api_key,
    "X-AUTH-SIGNATURE": signature,
    "X-AUTH-EPOCH": epoch_time
}

# --- Request ---
response = requests.get(url, headers=headers, json=payload)
# print("Status Code:", response.status_code)
dtf= []

res=  response.json()
for i in res["data"]["orders"]:    
    dtf.append(i)
    print(i,"\n")




dtf = []  # Initialize if not already
res = response.json()
for i in res["data"]["orders"]:    
    dtf.append(i)

# Save to JSON file
with open('orders.json', 'w') as f:
    json.dump(dtf, f, indent=4)  # indent for readability [web:18][web:20]



