from datetime import datetime, timezone


class ProxyMonitor:

    def check_proxy(self, proxy_url: str = None):

        if not proxy_url:
            return {
                "proxy_configured": False,
                "status": "Not Configured",
                "is_healthy": None,
                "checked_at": datetime.now(timezone.utc).isoformat(),
                "message": "No proxy configured. Direct connection is being used."
            }

        return {
            "proxy_configured": True,
            "status": "Configuration Available",
            "is_healthy": None,
            "checked_at": datetime.now(timezone.utc).isoformat(),
            "message": "Proxy configured. Connectivity check is not yet implemented."
        }