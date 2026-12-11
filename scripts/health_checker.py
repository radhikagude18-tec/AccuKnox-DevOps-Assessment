import urllib.request
import urllib.error
from datetime import datetime

URL = "http://localhost:30080"

print("=" * 45)
print("APPLICATION HEALTH CHECK REPORT")
print("Date:", datetime.now())
print("Application URL:", URL)
print("=" * 45)

try:
    response = urllib.request.urlopen(URL, timeout=10)
    status = response.getcode()

    print("HTTP Status Code:", status)

    if 200 <= status < 300:
        print("Application Status: UP")
    else:
        print("Application Status: DOWN")

except urllib.error.HTTPError as e:
    print("HTTP Status Code:", e.code)
    print("Application Status: DOWN")

except Exception as e:
    print("Application Status: DOWN")
    print("Error:", e)

print("=" * 45)
