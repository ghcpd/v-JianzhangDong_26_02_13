import starlette, inspect, httpx
from starlette.testclient import TestClient

print('starlette', starlette.__version__)
print('TestClient', inspect.signature(TestClient.__init__))
print('httpx', httpx.__version__)
print('Client sig', inspect.signature(httpx.Client.__init__))
