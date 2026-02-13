import inspect
import httpx
print('httpx.__file__ =', httpx.__file__)
print('Client.__init__ sig:', inspect.signature(httpx.Client.__init__))
