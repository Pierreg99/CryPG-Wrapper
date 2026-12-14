"""Offline contracts only. No outbound network, credentials or provider SDK."""
import json
import re
import sqlite3

PROVIDERS = frozenset(("openai","anthropic","gemini","grok","ollama"))
MAX_BYTES = 8192

def parse(raw):
    if len(raw)>MAX_BYTES: raise ValueError("request too large")
    def unique(pairs):
        out={}
        for k,v in pairs:
            if k in out: raise ValueError("duplicate key")
            out[k]=v
        return out
    def invalid_constant(value): raise ValueError("invalid number")
    return json.loads(raw,object_pairs_hook=unique,parse_constant=invalid_constant)

def add(args):
    if not isinstance(args,dict) or set(args)!={"a","b"}: raise ValueError("expected a,b")
    a,b=args["a"],args["b"]
    if type(a) is not int or type(b) is not int: raise ValueError("int32 required")
    if any(not -(2**31)<=x<2**31 for x in (a,b,a+b)): raise ValueError("int32 overflow")
    return a+b

def manifest(value):
    if not isinstance(value,dict) or set(value)!={"name","version","capability"}: raise ValueError("invalid manifest")
    if not isinstance(value["name"],str) or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]{0,63}",value["name"]): raise ValueError("invalid name")
    if type(value["version"]) is not int or value["version"]!=1 or value["capability"]!="local": raise ValueError("unsupported capability/version")
    return dict(value)

def provider_fixture(provider,prompt,*,live=False):
    if live: raise PermissionError("live providers disabled")
    if not isinstance(provider,str) or provider not in PROVIDERS or not isinstance(prompt,str) or len(prompt.encode("utf-8"))>4096: raise ValueError("invalid provider input")
    return {"provider":provider,"mode":"fixture","output":"fixture:"+prompt,"external_calls":0,"charged_units":0}

def sqlite_lookup(key):
    if not isinstance(key,str) or len(key)>128: raise ValueError("invalid key")
    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE TABLE registry (name TEXT PRIMARY KEY, version INTEGER)")
        db.execute("INSERT INTO registry VALUES (?,?)",("local_add",1))
        row=db.execute("SELECT version FROM registry WHERE name=?",(key,)).fetchone()
        return row[0] if row else None

def rest(method,path,raw=b""):
    if (method,path)!=("POST","/v1/add"): return 404,{"error":"not found"}
    try: return 200,{"value":add(parse(raw))}
    except (ValueError,TypeError,UnicodeError,RecursionError): return 400,{"error":"invalid input"}

class McpSession:
    """Small stdio-style JSON-RPC protocol subset; not MCP conformance."""
    def __init__(self): self.state="new"
    def handle(self,req):
        if not isinstance(req,dict) or req.get("jsonrpc")!="2.0": return self.error(None,-32600)
        ident=req.get("id")
        if "id" in req and type(ident) not in (str,int,type(None)): return self.error(None,-32600)
        method=req.get("method")
        params=req.get("params",{})
        if not isinstance(method,str) or not isinstance(params,dict): return self.error(ident,-32600)
        if "id" not in req:
            if method=="notifications/initialized" and self.state=="initializing": self.state="ready"
            return None
        if method=="initialize" and self.state=="new":
            if params.get("protocolVersion")!="2025-03-26": return self.error(ident,-32602)
            self.state="initializing"
            return self.result(ident,{"protocolVersion":"2025-03-26","capabilities":{"tools":{"listChanged":False}},"serverInfo":{"name":"crypg-local","version":"0.1.0"}})
        if method=="ping": return self.result(ident,{})
        if self.state!="ready": return self.error(ident,-32000)
        if method=="tools/list": return self.result(ident,{"tools":[{"name":"add","description":"Checked int32 addition","inputSchema":{"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"],"additionalProperties":False}}]})
        if method=="tools/call":
            if params.get("name")!="add": return self.error(ident,-32602)
            try: value=add(params.get("arguments"))
            except ValueError: return self.result(ident,{"content":[{"type":"text","text":"invalid input"}],"isError":True})
            return self.result(ident,{"content":[{"type":"text","text":str(value)}]})
        return self.error(ident,-32601)
    @staticmethod
    def result(ident,value): return {"jsonrpc":"2.0","id":ident,"result":value}
    @staticmethod
    def error(ident,code): return {"jsonrpc":"2.0","id":ident,"error":{"code":code,"message":"request rejected"}}
