order = {
    "order_id": 101,
    "customer" :"mahdi",
    "items" :["phone", "charger"],
    "status" : "pending"
}

order['items'].append('mobile')
order['statue'] = 'active'
print(f'order_id : {order['order_id']}, order : {order['statue']}, total : {len(order['items'])}')