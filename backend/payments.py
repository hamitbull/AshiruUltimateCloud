import uuid

def init_payment(user_id, amount):
    return {
        'reference': str(uuid.uuid4()),
        'status': 'initialized',
        'amount': amount
    }
