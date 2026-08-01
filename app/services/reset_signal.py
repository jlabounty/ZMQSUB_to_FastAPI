"""GET /api/reset_signal — touch a signal file that a downstream consumer
(e.g. the publisher's reset stage) watches by mtime.

The file path comes from the RESET_SIGNAL_FILE environment variable; the
endpoint is disabled (404-ish response) when it is unset. Generic on purpose:
this service knows nothing about what the signal means.
"""
import os
import time

from .service import Service


class ResetSignalService(Service):
    def get(self):
        path = os.environ.get("RESET_SIGNAL_FILE", "")
        if not path:
            return {"ok": False, "error": "RESET_SIGNAL_FILE not set"}
        try:
            with open(path, "w") as f:
                f.write(str(time.time()))
            return {"ok": True, "file": path}
        except OSError as e:
            return {"ok": False, "error": str(e)}


service = ResetSignalService()
