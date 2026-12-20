from __future__ import annotations

class ZypodError(Exception):
    pass

class ZypodAuthError(ZypodError):
    pass

class ZypodAPIError(ZypodError):

    def __init__(self, status: int, message: str, payload=None):
        super().__init__(f'[{status}] {message}')
        self.status = status
        self.message = message
        self.payload = payload

class ZypodRateLimitError(ZypodAPIError):
    pass
