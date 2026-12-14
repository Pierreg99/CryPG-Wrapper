"""HMAC-authenticated local manifests. Shared-secret authentication, not public-key signatures."""
import hashlib
import hmac
import json
from .local import manifest

def _payload(value):
    return json.dumps(manifest(value),sort_keys=True,separators=(",",":")).encode()

def sign(value,key):
    if not isinstance(key,bytes) or len(key)<32: raise ValueError("32-byte minimum key")
    return hmac.new(key,_payload(value),hashlib.sha256).hexdigest()

def verify(value,tag,key):
    if not isinstance(tag,str) or len(tag)!=64: return False
    try: return hmac.compare_digest(sign(value,key),tag)
    except (ValueError,TypeError): return False
