from django.http import HttpResponse

def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')

    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')

    ipv4 = "Not detected"
    ipv6 = "Not detected"

    if ip:
        if ":" in ip:
            ipv6 = ip
        else:
            ipv4 = ip

    return HttpResponse(f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>NetScope</title>

<style>
:root {{
    --bg: #ffffff;
    --text: #111111;
    --card: #f4f4f4;
    --nav: #eaeaea;
}}

body.dark {{
    --bg: #121212;
    --text: #f1f1f1;
    --card: #1e1e1e;
    --nav: #1a1a1a;
}}

body {{
    margin: 0;
    font-family: Arial, sans-serif;
    background-color: var(--bg);
    color: var(--text);
    transition: 0.3s;
}}

.navbar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 15px 20px;
    background-color: var(--nav);
    box-shadow: 0 2px 5px rgba(0,0,0,0.1);
}}

.brand {{
    font-size: 1.4rem;
    font-weight: bold;
}}

.toggle {{
    cursor: pointer;
    padding: 8px 12px;
    border-radius: 20px;
    background: var(--card);
}}

.container {{
    text-align: center;
    margin-top: 60px;
}}

.card {{
    display: inline-block;
    padding: 25px;
    margin: 10px;
    border-radius: 12px;
    background-color: var(--card);
    min-width: 250px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.1);
}}

.ip {{
    font-size: 1.3rem;
    margin-top: 10px;
    color: #4a90e2;
}}

body.dark .ip {{
    color: #66aaff;
}}
</style>
</head>

<body>

<div class="navbar">
    <div class="brand">NetScope 🌐</div>
    <div class="toggle" onclick="toggleTheme()">Toggle Theme</div>
</div>

<div class="container">
    <h1>Your Network Info</h1>

    <div class="card">
        <h3>IPv4 Address</h3>
        <div class="ip">{ipv4}</div>
    </div>

    <div class="card">
        <h3>IPv6 Address</h3>
        <div class="ip">{ipv6}</div>
    </div>
</div>

<script>
function toggleTheme() {{
    document.body.classList.toggle('dark');
}}
</script>

</body>
</html>
""")