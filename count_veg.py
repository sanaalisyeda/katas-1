def count_veg(veg,type):
    quantity = 0
    for x in veg:
        if x["type"] == type:
            quantity += x["quantity"]
    return quantity
print(count_veg([{"name": "Parsnip", "type": "root", "quantity": 4}, {"name": "Broccoli", "type": "brassica", "quantity": 1}, {"name": "Carrot", "type": "root", "quantity": 5},
  {"name": "Onion", "type": "bulb", "quantity": 3},
  {"name": "Chard", "type": "leaf", "quantity": 3},
  {"name": "Runner beans", "type": "legume", "quantity": 8}
], "root"))