#!/usr/bin/env python3
"""Serve the locally built site (site/dist) on localhost, as a local mirror of
the live site at https://tqf2vg2zct-max.github.io .

  python3 tools/serve.py            # 默认 8765 端口
  python3 tools/serve.py 9000       # 自定义端口
"""
import http.server
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "site" / "dist"


def main():
    if not DIST.exists():
        sys.exit(f"未找到 {DIST}，请先运行：python3 site/build.py")
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    os.chdir(DIST)
    handler = http.server.SimpleHTTPRequestHandler
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), handler) as httpd:
        print(f"✅ 本地站点已启动：http://localhost:{port}/")
        print(f"   粘贴台：        http://localhost:{port}/paste/")
        print("   Ctrl+C 停止")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n已停止")


if __name__ == "__main__":
    main()
