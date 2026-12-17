import json
import sys

case = json.load(sys.stdin)
stock = case["state"]["stock"]
accepted = []
for quantity in case["requests"]:
    fits = quantity <= stock
    accepted.append(fits)
    if fits:
        stock -= quantity
print(json.dumps({"accepted": accepted, "stock": stock}))
