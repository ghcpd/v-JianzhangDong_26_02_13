import inspect
import starlette.testclient as stc
import httpx
print('TestClient MRO:', [c.__name__ for c in stc.TestClient.mro()])
print('httpx.Client.__init__ sig:', inspect.signature(httpx.Client.__init__))
print('starlette.TestClient.__init__ source snippet:')
import inspect as _i
print(_i.getsource(stc.TestClient.__init__))
