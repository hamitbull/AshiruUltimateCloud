try:
    import docker
    client = docker.from_env()
except:
    client = None

def create_vm(name):
    if not client:
        return {'id': name, 'status': 'mock'}
    return client.containers.run('ubuntu', name=name, detach=True, tty=True)

def stop_vm(name):
    if client:
        client.containers.get(name).stop()

def list_vms():
    if client:
        return client.containers.list()
    return []
