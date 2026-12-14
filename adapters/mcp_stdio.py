"""Run with python3 -m adapters.mcp_stdio; local stdio only."""
import json
import sys
from .local import McpSession, parse, MAX_BYTES

def main():
    session=McpSession()
    while True:
        raw=sys.stdin.buffer.readline(MAX_BYTES+1)
        if not raw: return
        if len(raw)>MAX_BYTES:
            print(json.dumps(session.error(None,-32600)),flush=True)
            return
        try: result=session.handle(parse(raw))
        except (ValueError,UnicodeError,RecursionError): result=session.error(None,-32700)
        if result is not None: print(json.dumps(result),flush=True)
if __name__=="__main__": main()
