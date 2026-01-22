import os
BASE = 'storage'

def create_bucket(name):
    path = os.path.join(BASE, name)
    os.makedirs(path, exist_ok=True)
    return path
