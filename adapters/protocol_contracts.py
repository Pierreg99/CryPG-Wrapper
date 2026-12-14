"""Transport-neutral handlers. GraphQL/gRPC/WebSocket servers not included."""
from .local import add
def graphql_add(a,b):return {"data":{"add":add({"a":a,"b":b})}}
def grpc_add(a,b):return {"value":add({"a":a,"b":b})}
def websocket_message(value):
    if not isinstance(value,dict) or set(value)!={"id","a","b"} or not isinstance(value["id"],str) or not 1<=len(value["id"])<=64:raise ValueError("invalid message")
    return {"id":value["id"],"value":add({"a":value["a"],"b":value["b"]})}
