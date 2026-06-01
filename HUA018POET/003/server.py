import http.server
import socketserver
import os
import posixpath
import urllib

PORT = 8000

class MultiDirectoryHandler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        # 默认处理 003 目录
        original_path = path
        path = super().translate_path(path)
        
        # 特殊处理图片路径：/001/illustrations/ -> 映射到同级的 001 目录
        # 我们的前端请求是 ../001/illustrations/，但在服务器看来是相对 003 的
        # 如果请求以 /001/ 开头，我们重定向到父目录的 001
        if original_path.startswith('/001/'):
            # 计算 001 的绝对路径
            base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            parts = original_path.split('/')
            relative = os.path.join(*parts[1:])
            return os.path.join(base, '001', *parts[2:])
            
        return path

if __name__ == "__main__":
    # 确保在 003 目录下运行
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    Handler = MultiDirectoryHandler
    
    # 允许端口重用，防止快速重启端口未释放的错误
    socketserver.TCPServer.allow_reuse_address = True
    
    while True:
        try:
            with socketserver.TCPServer(("", PORT), Handler) as httpd:
                print(f"服务器已启动: http://localhost:{PORT}")
                print("请在浏览器中打开上述链接查看古诗词平台。")
                httpd.serve_forever()
            break
        except OSError as e:
            # 处理端口占用报错 (Linux: 98, Windows: 10048)
            if "already in use" in str(e).lower() or (hasattr(e, 'winerror') and e.winerror == 10048):
                print(f"端口 {PORT} 已被占用，尝试下一个端口 {PORT + 1}...")
                PORT += 1
            else:
                raise e
