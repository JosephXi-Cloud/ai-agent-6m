import requests
attempt = 0
while attempt < 3:
    try:
        r = requests.get("https://httpbin.org/json", timeout=0.001)
        print (r.status_code)
        print (r.json()["slideshow"]["title"])
        break
    except Exception as e:
        attempt += 1
        print("第", attempt, "次失败", e)
if attempt == 3:
    print("放弃")