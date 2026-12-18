"""CLI + local server (stdlib only, 127.0.0.1)."""
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import plan, demo_data, chart_svg, show
from .web import PAGE
PORT=18940; AGENT="ara1894"; CMD="route"
def serve():
    class H(BaseHTTPRequestHandler):
        def log_message(self,*a): pass
        def send_body(self,code,ctype,body):
            b=body.encode(); self.send_response(code)
            self.send_header("Content-Type",ctype); self.send_header("Content-Length",str(len(b)))
            self.end_headers(); self.wfile.write(b)
        def do_GET(self):
            if self.path=="/api/health": self.send_body(200,"application/json",json.dumps({"ok":True,"agente":AGENT,"porta":PORT}))
            elif self.path=="/api/demo": self.send_body(200,"application/json",json.dumps(plan(demo_data())))
            elif self.path in ("/","/index.html"): self.send_body(200,"text/html; charset=utf-8",PAGE)
            else: self.send_body(404,"application/json",'{"error":"not found"}')
        def do_POST(self):
            if self.path!="/api/"+CMD: return self.send_body(404,"application/json",'{"error":"not found"}')
            try:
                data=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
                self.send_body(200,"application/json",json.dumps(plan(data)))
            except Exception as e: self.send_body(400,"application/json",json.dumps({"error":str(e)}))
    print(f"ARA 1894 at http://127.0.0.1:{PORT}")
    HTTPServer(("127.0.0.1",PORT),H).serve_forever()
def main(argv=None):
    args=list(sys.argv[1:] if argv is None else argv)
    lang="en"
    if "--lang" in args:
        i=args.index("--lang"); lang=args[i+1] if i+1<len(args) else "en"; del args[i:i+2]
    cmd=args[0] if args else "demo"
    try:
        if cmd in ("--version","version"): print(AGENT+" 1.0.0")
        elif cmd=="demo": print(show(plan(demo_data()),lang))
        elif cmd==CMD:
            if len(args)<2: raise ValueError(f"usage: {AGENT} {CMD} exemplo/wineries.json")
            with open(args[1],encoding="utf-8") as f: print(show(plan(json.load(f)),lang))
        elif cmd=="grafico":
            out=args[1] if len(args)>1 else "assets/grafico.svg"
            with open(out,"w",encoding="utf-8",newline="\n") as f: f.write(chart_svg(plan(demo_data())))
            print("wrote "+out)
        elif cmd=="serve": serve()
        else:
            print(f"commands: demo | {CMD} <file.json> | grafico [out.svg] | serve | --version [--lang en|pt|es]",file=sys.stderr); return 2
    except (ValueError,KeyError,TypeError) as e:
        print("error: "+str(e),file=sys.stderr); return 1
    return 0
