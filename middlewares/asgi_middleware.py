class LocalhostOnlyMiddleware:
    def __init__(self, app, allowed={"127.0.0.1", "::1"}):
        self.app = app
        self.allowed = allowed

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http":
            client = scope.get("client")
            client_ip = client[0] if client else None
            if client_ip not in self.allowed:
                await send({
                    "type": "http.response.start",
                    "status": 403,
                    "headers": [(b"content-type", b"application/json")],
                })
                await send({
                    "type": "http.response.body",
                    "body": b'{"detail":"Access denied"}',
                })
                return
        await self.app(scope, receive, send)
