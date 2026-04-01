# this list works like a notebook
# middleware writes in it — browser reads it
visit_logs = []

class SimpleMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response
        print("Middleware is ready!")

    def __call__(self, request):

        # ── BEFORE VIEW ──
        # middleware notes down who visited
        log_entry = f"Visited: {request.path}  |  Method: {request.method}"
        visit_logs.append(log_entry)
        print(f"BEFORE VIEW → {log_entry}")

        # ── GO TO VIEW ──
        response = self.get_response(request)

        # ── AFTER VIEW ──
        print(f"AFTER VIEW  → Status: {response.status_code}")

        return response