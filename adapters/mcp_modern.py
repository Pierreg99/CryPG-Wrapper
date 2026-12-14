"""Subset of MCP 2026-07-28: stateless discovery, ping, add.
No full conformance claim; legacy stdio remains available separately.
"""
from .local import add
VERSION="2026-07-28"
VERSION_KEY="io.modelcontextprotocol/protocolVersion"

def handle(req):
    ident=req.get("id") if isinstance(req,dict) else None
    def error(code,message,data=None):
        value={"code":code,"message":message}
        if data is not None: value["data"]=data
        return {"jsonrpc":"2.0","id":ident,"error":value}
    def result(value):
        value=dict(value)
        if req.get("method") in ("server/discover","tools/list"):
            value["cacheScope"]="private"
            value["ttlMs"]=0
        value.setdefault("_meta",{})["io.modelcontextprotocol/serverInfo"]={"name":"crypg-wrapper","version":"0.1.0"}
        return {"jsonrpc":"2.0","id":ident,"result":value}
    if not isinstance(req,dict) or req.get("jsonrpc")!="2.0" or not isinstance(req.get("method"),str):
        return error(-32600,"Invalid Request")
    if "id" not in req: return None
    if type(ident) not in (str,int): return error(-32600,"Invalid ID")
    p=req.get("params",{})
    if not isinstance(p,dict): return error(-32602,"Invalid params")
    meta=p.get("_meta",{})
    if not isinstance(meta,dict): return error(-32602,"Invalid metadata")
    v=meta.get(VERSION_KEY)
    if v!=VERSION: return error(-32022,"Unsupported protocol version",{"supported":[VERSION],"requested":v})
    method=req["method"]
    if method=="server/discover":
        return result({"resultType":"complete","supportedVersions":[VERSION],"capabilities":{"tools":{}},"_meta":{"io.modelcontextprotocol/serverInfo":{"name":"crypg-wrapper","version":"0.1.0"}}})
    if method=="ping": return result({})
    if method=="tools/list":
        return result({"resultType":"complete","tools":[{"name":"add","description":"Checked int32 addition","inputSchema":{"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"],"additionalProperties":False}}]})
    if method=="tools/call":
        if p.get("name")!="add": return error(-32602,"Unknown tool")
        try: value=add(p.get("arguments"))
        except ValueError: return result({"resultType":"complete","content":[{"type":"text","text":"invalid input"}],"isError":True})
        return result({"resultType":"complete","content":[{"type":"text","text":str(value)}]})
    return error(-32601,"Method not found")
