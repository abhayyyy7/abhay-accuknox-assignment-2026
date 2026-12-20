from http.server import BaseHTTPRequestHandler, HTTPServer
import json

students = [
    {"name": "Abhay", "score": 85},
    {"name": "Rahul", "score": 90},
    {"name": "Priya", "score": 78},
    {"name": "Sneha", "score": 92},
    {"name": "Arjun", "score": 88}
]


class StudentAPI(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/api/students":

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()

            response = json.dumps(students)
            self.wfile.write(response.encode())

        else:
            self.send_response(404)
            self.end_headers()


server = HTTPServer(("localhost", 8000), StudentAPI)

print("Student API running at http://localhost:8000/api/students")

server.serve_forever()