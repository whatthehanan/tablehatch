# A stand-in AI provider for the tests and screenshots. It plays fixed answers and only listens on 127.0.0.1.
import json,sys,time
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
log=open(sys.argv[2],"a") if len(sys.argv)>2 else None
def call(i,n,a): return {"choices":[{"finish_reason":"tool_calls","message":{"role":"assistant","content":None,"tool_calls":[{"id":i,"type":"function","function":{"name":n,"arguments":json.dumps(a)}}]}}]}
def say(t): return {"choices":[{"finish_reason":"stop","message":{"role":"assistant","content":t}}]}
class H(BaseHTTPRequestHandler):
    def log_message(s,*a): pass
    def out(s,code,o,raw=False):
        b=(o if raw else json.dumps(o)).encode(); s.send_response(code); s.send_header("Content-Length",str(len(b))); s.end_headers(); s.wfile.write(b)
    def ok(s):
        if s.headers.get("Authorization") not in (None,"Bearer test-key-1"): s.out(401,{"error":{"message":"Incorrect API key provided."}}); return False
        return True
    def do_GET(s):
        if s.ok(): s.out(200,{"data":[{"id":"small-model"},{"id":"big-model"}]})
    def do_POST(s):
        d=json.loads(s.rfile.read(int(s.headers["Content-Length"])))
        if log: log.write(json.dumps(d)+"\n"); log.flush()
        if not s.ok(): return
        if s.path=="/echo": return s.out(200,{"content":d["messages"][0]["content"]})
        q=[m for m in d["messages"] if m["role"]=="user"][-1]["content"]; k=len([m for m in d["messages"][[i for i,m in enumerate(d["messages"]) if m["role"]=="user"][-1]:] if m["role"]=="tool"])
        if "slow" in q: time.sleep(20)
        if "html" in q: return s.out(502,"<html>Bad gateway</html>",True)
        if "moved" in q:
            steps=[call("a","describe_table",{"table":"customers"}),call("b","run_query",{"sql":"select id, name, city from customers where id in (1, 2)"}),call("c","propose_change",{"sql":"update customers set city = 'Oslo' where id in (1, 2)","reason":"Customers 1 and 2 moved to Oslo."}),say("I've proposed changing the city to Oslo for customers 1 and 2. They are in Lisbon and Kyoto now.")]
        else:
            steps=[call("a","list_tables",{}),call("b","describe_table",{"table":"orders"}),call("c","run_query",{"sql":"select city, count(*) n from customers group by city order by n desc"}),call("d","show_query",{"sql":"select city, count(*) as customers\nfrom customers\ngroup by city\norder by customers desc"}),say("Your customers are spread evenly over the cities. The query below lists them all.")]
        s.out(200,steps[min(k,len(steps)-1)])
ThreadingHTTPServer(("127.0.0.1",int(sys.argv[1])),H).serve_forever()
