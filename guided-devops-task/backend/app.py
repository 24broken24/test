from http.server import BaseHTTPRequestHandler, HTTPServer
HOST = "0.0.0.0"
PORT = 8080
MESSAGE = b"Hello from Effective Mobile!"
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type","text/plain; charset=utf-8")
            self.send_header("Content-Lenght", str(len(MESSAGE)))
            self.end_headers()
            self.wfile.write(MESSAGE)
            return
        self.send_response(404)
        self.send_header("Content-Type","text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"Not found")
    def log_message(self,format, *args):
        return
def main():
    server = HTTPServer((HOST,PORT),Handler)
    server.serve_forever()
if __name__ == "__main__":
    main()