import socket
from chat_endpoint import read_realmlist

DEFAULT_WORLD_PORT = 8085


def _tcp_ping(host, port, timeout=2.5):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def check_server_status(realmlist_path, world_port=DEFAULT_WORLD_PORT):
    """Comprueba el estado TCP de Auth (realmlist) y World (8085)."""
    host, auth_port = read_realmlist(realmlist_path)
    auth_online = _tcp_ping(host, auth_port)
    world_online = _tcp_ping(host, world_port) if auth_online else _tcp_ping(host, world_port)
    return host, auth_online, world_online
