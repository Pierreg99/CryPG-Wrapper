"""Explicit per-request approval; only OpenAI transport is enabled.
Estimates are operator inputs, NOT a provider-enforced financial ceiling.
No calls at import; no retries, fallback, tools, or streaming.
"""
from dataclasses import dataclass
import hashlib
import http.client
import json
import re
import threading
import time

@dataclass(frozen=True)
class Request:
    provider: str
    model: str
    prompt: str
    max_tokens: int
    def validate(self):
        if self.provider!="openai": raise ValueError("live transport unsupported")
        if not isinstance(self.model,str) or not re.fullmatch(r"[A-Za-z0-9_.-]{1,100}",self.model): raise ValueError("model")
        if not isinstance(self.prompt,str) or not 1<=len(self.prompt.encode())<=4096: raise ValueError("prompt")
        if type(self.max_tokens) is not int or not 16<=self.max_tokens<=512: raise ValueError("tokens")
    def body(self):
        self.validate()
        return json.dumps({"model":self.model,"input":self.prompt,"max_output_tokens":self.max_tokens,"store":False},separators=(",",":")).encode()
    def fingerprint(self):
        return hashlib.sha256(self.body()).hexdigest()

@dataclass(frozen=True)
class Approval:
    fingerprint: str
    estimate_micros: int
    expires_at: float

class Ledger:
    def __init__(self, budget_micros=0):
        if type(budget_micros) is not int or budget_micros<0: raise ValueError("budget")
        self.remaining=budget_micros
        self._used=set()
        self._lock=threading.Lock()
    def reserve(self,request,approval):
        with self._lock:
            if not isinstance(approval,Approval) or approval.fingerprint!=request.fingerprint(): raise PermissionError("request-specific approval required")
            if not time.time()<approval.expires_at<=time.time()+300: raise PermissionError("expired or invalid approval")
            if type(approval.estimate_micros) is not int or not 0<approval.estimate_micros<=self.remaining: raise PermissionError("estimated budget exceeded")
            if approval.fingerprint in self._used: raise PermissionError("approval already used")
            self._used.add(approval.fingerprint)
            self.remaining-=approval.estimate_micros

def _https(body,key):
    # Fixed endpoint, TLS certificate validation by default, no proxy/redirect handling.
    conn=http.client.HTTPSConnection("api.openai.com",timeout=10)
    try:
        conn.request("POST","/v1/responses",body,{"Authorization":"Bearer "+key,"Content-Type":"application/json"})
        response=conn.getresponse()
        raw=response.read(1024*1024+1)
        if response.status!=200 or len(raw)>1024*1024: raise RuntimeError("provider response rejected")
        return json.loads(raw)
    finally: conn.close()

def invoke(request,approval,ledger,*,key=None,live=False,transport=None):
    body=request.body()
    if not live: raise PermissionError("live mode disabled")
    if not isinstance(key,str) or not key or any(c in key for c in "\r\n"): raise PermissionError("credential required")
    ledger.reserve(request,approval)
    # Reserve even when transport fails: billing may have occurred.
    return (transport or _https)(body,key)
