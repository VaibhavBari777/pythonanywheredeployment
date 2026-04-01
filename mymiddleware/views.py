from django.http import HttpResponse

# simple list to store logs — acts like a notebook
visit_logs = []

def home(request):
    return HttpResponse("""
        <h2>Hello! You reached the view.</h2>
        <br>
        <a href="/middleware/logs/">Click here to see Middleware Logs</a>
    """)


def show_logs(request):
    # show all logs that middleware collected
    from mymiddleware.middleware import visit_logs

    log_items = ""
    for log in visit_logs:
        log_items += f"<li>{log}</li>"

    return HttpResponse(f"""
        <h2>Middleware Logs</h2>
        <p>These are collected by Middleware — NOT by the view</p>
        <ul>{log_items}</ul>
        <br>
        <a href="/middleware/simple/">Go Back</a>
    """)