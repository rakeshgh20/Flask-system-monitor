from flask import Flask, render_template
import psutil
import platform
import socket
import datetime
import os

app = Flask(__name__)


def get_system_info():
    cpu_usage = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    boot_time = datetime.datetime.fromtimestamp(psutil.boot_time())

    network = psutil.net_io_counters()

    processes = []

    for proc in psutil.process_iter(['pid', 'name', 'username']):
        try:
            processes.append(proc.info)
        except:
            pass

    return {
        'hostname': socket.gethostname(),
        'os': platform.system(),
        'os_version': platform.version(),
        'cpu_usage': cpu_usage,
        'memory_total': round(memory.total / (1024 ** 3), 2),
        'memory_used': round(memory.used / (1024 ** 3), 2),
        'memory_percent': memory.percent,
        'disk_total': round(disk.total / (1024 ** 3), 2),
        'disk_used': round(disk.used / (1024 ** 3), 2),
        'disk_percent': disk.percent,
        'boot_time': boot_time.strftime('%Y-%m-%d %H:%M:%S'),
        'bytes_sent': round(network.bytes_sent / (1024 ** 2), 2),
        'bytes_recv': round(network.bytes_recv / (1024 ** 2), 2),
        'processes': processes[:10]
    }

@app.route('/')
def dashboard():
    system_info = get_system_info()
    return render_template('index.html', data=system_info)


if __name__ == '__main__':
    app.run(debug=True)
