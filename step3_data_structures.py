order = {
    "order_id": 101,
    "customer" :"mahdi",
    "items" :["phone", "charger"],
    "status" : "pending"
}

order['items'].append('mobile')
order['status'] = 'paid'
print(f"order_id : {order['order_id']}, order : {order['status']}, total : {len(order['items'])}")