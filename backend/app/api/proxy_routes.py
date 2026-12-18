from fastapi import APIRouter

from app.services.proxy_monitor import ProxyMonitor

router = APIRouter()

proxy_monitor = ProxyMonitor()


@router.get("/proxy-status")
def get_proxy_status():
    return proxy_monitor.check_proxy()