import time, sys

secs = int(sys.argv[1]) if len(sys.argv) > 1 else 20
print('sleep', secs)
time.sleep(secs)
print('ok')
def ping() -> None:
    print('ping')
