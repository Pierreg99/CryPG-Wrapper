import json
import sys
from .local import parse,MAX_BYTES
from .mcp_modern import handle
def main():
    while True:
        raw=sys.stdin.buffer.readline(MAX_BYTES+1)
        if not raw:return
        if len(raw)>MAX_BYTES:return
        try: result=handle(parse(raw))
        except (ValueError,UnicodeError,RecursionError): result={"jsonrpc":"2.0","id":None,"error":{"code":-32700,"message":"Parse error"}}
        if result is not None: print(json.dumps(result),flush=True)
if __name__=="__main__":main()
