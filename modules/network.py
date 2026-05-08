import subprocess
import socket
import platform

def ping_host(host):
    try:
        param = "-n" if platform.system().lower() == "windows" else "-c"

        result = subprocess.run(
            ["ping", param, "2", host],
            capture_output=True,
            text=True
        )

        if platform.system().lower() == "windows":
            return "TTL=" in result.stdout
        else:
            return "0% packet loss" in result.stdout

    except Exception:
        return False


def check_port(host, port):
    try:
        sock = socket.create_connection((host, port), timeout=2)
        sock.close()
        return True
    except Exception:
        return False