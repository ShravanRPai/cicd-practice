import requests

try:
    a = requests.get("http://127.0.0.1:1234")
    a.raise_for_status()
except requests.HTTPError as e:
    print("[ERROR]: Request errored out!")
    print(str(e))
    exit(1)

print(a.text)
exit(0)
