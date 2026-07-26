"""
Real-Time System Monitor
- FastAPI + WebSocket (pushes psutil stats every 1s)
- pystray system tray integration (Open Dashboard / Exit Server)
- uvicorn runs in a background daemon thread
"""

import asyncio
import threading
import time
import webbrowser
from pathlib import Path

import psutil
import uvicorn
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from PIL import Image, ImageDraw
import pystray

BASE_DIR = Path(__file__).parent.resolve()

# ------------------------------------------------------------------#
#  FastAPI App
# ------------------------------------------------------------------#
app = FastAPI(title="System Monitor", docs_url=None, redoc_url=None)

# Rate-tracking state (protected by lock so the collector is thread-safe
# in case future endpoints reuse it).
_prev_net = psutil.net_io_counters()
_prev_disk = psutil.disk_io_counters() or None
_prev_time = time.time()
_lock = threading.Lock()


@app.get("/")
async def index():
    html_path = BASE_DIR / "index.html"
    return HTMLResponse(html_path.read_text(encoding="utf-8"))


def collect_stats() -> dict:
    """Gather system metrics and compute per-second IO rates."""
    global _prev_net, _prev_disk, _prev_time

    with _lock:
        now = time.time()
        dt = max(now - _prev_time, 1e-6)

        net = psutil.net_io_counters()
        disk = psutil.disk_io_counters()

        net_sent_rate = max((net.bytes_sent - _prev_net.bytes_sent) / dt, 0)
        net_recv_rate = max((net.bytes_recv - _prev_net.bytes_recv) / dt, 0)

        if disk and _prev_disk:
            disk_read_rate = max((disk.read_bytes - _prev_disk.read_bytes) / dt, 0)
            disk_write_rate = max((disk.write_bytes - _prev_disk.write_bytes) / dt, 0)
        else:
            disk_read_rate = disk_write_rate = 0.0

        _prev_net = net
        _prev_disk = disk
        _prev_time = now

    cpu_percent = psutil.cpu_percent(interval=None)
    cpu_per_core = psutil.cpu_percent(interval=None, percpu=True)
    cpu_freq = psutil.cpu_freq()
    mem = psutil.virtual_memory()
    disk_usage = psutil.disk_usage("/")
    uptime = int(time.time() - psutil.boot_time())

    return {
        "cpu": {
            "percent": cpu_percent,
            "cores": len(cpu_per_core),
            "per_core": cpu_per_core,
            "freq_mhz": cpu_freq.current if cpu_freq else 0.0,
        },
        "memory": {
            "total": mem.total,
            "used": mem.used,
            "available": mem.available,
            "percent": mem.percent,
        },
        "disk": {
            "total": disk_usage.total,
            "used": disk_usage.used,
            "free": disk_usage.free,
            "percent": disk_usage.percent,
            "read_rate": disk_read_rate,
            "write_rate": disk_write_rate,
        },
        "network": {
            "sent_rate": net_sent_rate,
            "recv_rate": net_recv_rate,
            "total_sent": net.bytes_sent,
            "total_recv": net.bytes_recv,
        },
        "uptime": uptime,
        "timestamp": now,
    }


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        # Warm up cpu_percent (first call always returns 0.0)
        psutil.cpu_percent(interval=None, percpu=True)
        await asyncio.sleep(0.1)
        while True:
            payload = collect_stats()
            await websocket.send_json(payload)
            await asyncio.sleep(1.0)
    except WebSocketDisconnect:
        return
    except Exception:
        return


# ------------------------------------------------------------------#
#  System Tray Integration
# ------------------------------------------------------------------#
_server: uvicorn.Server | None = None


def _create_icon_image() -> Image.Image:
    """Procedurally generate a tray icon (no external asset needed)."""
    img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # Rounded dark tile
    d.rounded_rectangle([4, 4, 60, 60], radius=14, fill=(14, 18, 32))
    # Three signal-style bars (cyan / purple / green)
    d.rectangle([12, 40, 22, 52], fill=(0, 240, 255))
    d.rectangle([26, 30, 36, 52], fill=(180, 100, 255))
    d.rectangle([40, 20, 50, 52], fill=(0, 255, 140))
    return img


def _open_dashboard(icon, item):
    webbrowser.open("http://127.0.0.1:8000")


def _exit_server(icon, item):
    if _server is not None:
        _server.should_exit = True
    icon.stop()


def _run_server():
    global _server
    config = uvicorn.Config(
        app=app,
        host="127.0.0.1",
        port=8000,
        log_level="warning",
        access_log=False,
        ws_ping_interval=20,
        ws_ping_timeout=20,
    )
    _server = uvicorn.Server(config)
    _server.run()


def main():
    # Launch uvicorn in a background thread so the main thread can run pystray.
    server_thread = threading.Thread(target=_run_server, daemon=True)
    server_thread.start()

    # Give the server a moment to spin up before showing the tray menu.
    time.sleep(0.5)

    icon = pystray.Icon(
        "sysmon",
        icon=_create_icon_image(),
        title="System Monitor",
        menu=pystray.Menu(
            pystray.MenuItem("Open Dashboard", _open_dashboard, default=True),
            pystray.MenuItem("Exit Server", _exit_server),
        ),
    )
    icon.run()


if __name__ == "__main__":
    main()
