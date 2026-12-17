"""Reuse the normal Audit preview handler with an explicit, loopback-only port."""
import argparse
import functools
import http.server
import importlib.machinery
import importlib.util
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
parser=argparse.ArgumentParser()
parser.add_argument("--mosaic",required=True)
parser.add_argument("--port",type=int,default=4330)
args=parser.parse_args()
loader=importlib.machinery.SourceFileLoader("koa_audit_preview_launcher",str(ROOT/"kOA_GitHub_Audit_Launcher.pyw"))
spec=importlib.util.spec_from_loader(loader.name,loader)
module=importlib.util.module_from_spec(spec);sys.modules[spec.name]=module
loader.exec_module(module)
# Never serve arbitrary symlink targets outside docs from the dedicated preview.
class Preview(module._NoConsolePreviewHandler):
    def do_GET(self):
        from urllib.parse import urlsplit
        if self.headers.get("Host")!=f"127.0.0.1:{self.server.server_port}":
            self.send_error(403);return
        p=urlsplit(self.path).path
        private = p.startswith(("/api/","/local/")) or p=="/data/local-qualification.json"
        if not private:
            dest=Path(self.translate_path(p)).resolve()
            if not dest.is_relative_to((ROOT/"docs").resolve()) or dest.is_dir() and not (dest/"index.html").is_file():
                self.send_error(404);return
        super().do_GET()
    def do_HEAD(self):
        self.send_error(405)
server=http.server.ThreadingHTTPServer(("127.0.0.1",args.port),functools.partial(Preview,directory=str(ROOT/"docs")))
server.ksm_mosaic_root=Path(args.mosaic).resolve()
print(f"Audit KSM preview: http://127.0.0.1:{args.port}/?parcours=decision#cartographie",flush=True)
try:server.serve_forever()
except KeyboardInterrupt:pass
finally:server.server_close()
