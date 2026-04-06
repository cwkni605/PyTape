from http.server import HTTPServer, BaseHTTPRequestHandler
import json
from pathlib import Path
import os

SERVERPORTNUMBER = 6250

class ServerHandlerClass(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()

            with open("PyTapeProgramData/Index.html", "r") as f:
                self.wfile.write(f.read().encode())

        else:
            data = {"status": "ok", "Path": self.path, "body":[]}
            for entry in Path('./PyTapeProgramData/TapeDB').iterdir():
                if entry.is_file():
                    data["body"].append(entry.name)
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(data).encode())

    def do_POST(self):
        if self.path == "/auth":
            content_length = int(self.headers['Content-Length'])
            data = json.loads(self.rfile.read(content_length).decode())
            if "../" in data.get("UN"):
                self.send_response(403)
                self.send_header("Content-type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps({"status": "Failed"}).encode())
            else:
                try:
                    with open(f"PyTapeProgramData/PassKeys/{data.get("UN")}.PTPSKY", "r") as AuthFile:
                        Password = AuthFile.read().encode()
                        if data.get("PW") == Password.decode():
                            self.send_response(200)
                            self.send_header("Content-type", "application/json")
                            self.end_headers()
                            self.wfile.write(json.dumps({"status": "Authenticated"}).encode())
                        else:
                            self.send_response(403)
                            self.send_header("Content-type", "application/json")
                            self.end_headers()
                            self.wfile.write(json.dumps({"status": "Failed"}).encode())
                except FileNotFoundError:
                    self.send_response(403)
                    self.send_header("Content-type", "application/json")
                    self.end_headers()
                    self.wfile.write(json.dumps({"status": "Failed"}).encode())
                except Exception as e:
                    print(f"An unexpected error occurred: {e}")
                    self.send_response(500)
                    self.send_header("Content-type", "application/json")
                    self.end_headers()
                    self.wfile.write(json.dumps({"status": "Error"}).encode())
        elif self.path == "/listEntry":
            content_length = int(self.headers['Content-Length'])
            data = json.loads(self.rfile.read(content_length).decode())
            if "../" in data.get("UN"):
                self.send_response(403)
                self.send_header("Content-type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps({"status": "Failed"}).encode())
            else:
                try:
                    with open(f"PyTapeProgramData/PassKeys/{data.get("UN")}.PTPSKY", "r") as AuthFile:
                        Password = AuthFile.read().encode()
                        if data.get("PW") == Password.decode():
                            Response = {"status": "Authenticated", "body":[]}
                            for entry in Path('./PyTapeProgramData/TapeDB').iterdir():
                                if entry.is_file():
                                    Response["body"].append(entry.name)
                            self.send_response(200)
                            self.send_header("Content-type", "application/json")
                            self.end_headers()
                            self.wfile.write(json.dumps(Response).encode())
                        else:
                            self.send_response(403)
                            self.send_header("Content-type", "application/json")
                            self.end_headers()
                            self.wfile.write(json.dumps({"status": "Failed"}).encode())
                except FileNotFoundError as e:
                    self.send_response(403)
                    self.send_header("Content-type", "application/json")
                    self.end_headers()
                    self.wfile.write(json.dumps({"status": "Failed"}).encode())
                except Exception as e:
                    print(f"An unexpected error occurred: {e}")
                    self.send_response(500)
                    self.send_header("Content-type", "application/json")
                    self.end_headers()
                    self.wfile.write(json.dumps({"status": "Error"}).encode())
        elif self.path == "/openEntry":
            content_length = int(self.headers['Content-Length'])
            data = json.loads(self.rfile.read(content_length).decode())
            if "../" in data.get("UN"):
                self.send_response(403)
                self.send_header("Content-type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps({"status": "Failed"}).encode())
            else:
                try:
                    with open(f"PyTapeProgramData/PassKeys/{data.get("UN")}.PTPSKY", "r") as AuthFile:
                        Password = AuthFile.read().encode()
                        if data.get("PW") == Password.decode():
                            with open(f"PyTapeProgramData/TapeDB/{data.get("CD")}", "r") as TapeEntryFileData:
                                tempData = TapeEntryFileData.read()
                                self.send_response(200)
                                self.send_header("Content-type", "application/json")
                                self.end_headers()
                                self.wfile.write(json.dumps({"status": "Authenticated", "body":tempData}).encode())
                        else:
                            self.send_response(403)
                            self.send_header("Content-type", "application/json")
                            self.end_headers()
                            self.wfile.write(json.dumps({"status": "Failed"}).encode())
                except FileNotFoundError:
                    self.send_response(403)
                    self.send_header("Content-type", "application/json")
                    self.end_headers()
                    self.wfile.write(json.dumps({"status": "Failed"}).encode())
                except Exception as e:
                    print(f"An unexpected error occurred: {e}")
                    self.send_response(500)
                    self.send_header("Content-type", "application/json")
                    self.end_headers()
                    self.wfile.write(json.dumps({"status": "Error"}).encode())
        elif self.path == "/newEntry":
            content_length = int(self.headers['Content-Length'])
            data = json.loads(self.rfile.read(content_length).decode())
            if "../" in data.get("UN"):
                self.send_response(403)
                self.send_header("Content-type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps({"status": "Failed"}).encode())
            else:
                try:
                    with open(f"PyTapeProgramData/PassKeys/{data.get("UN")}.PTPSKY", "r") as AuthFile:
                        Password = AuthFile.read().encode()
                        if data.get("PW") == Password.decode():
                            with open(f"PyTapeProgramData/TapeDB/{data.get("FN")}", "w") as newTapeManifestFile:#create file
                                newTapeData = data.get("FN")[:-5].split("-")
                                print(newTapeData[2].lstrip("0"))
                                newTapeManifestFile.write(f'{{"TapeLTOVersion":{newTapeData[1]},"TapeCapacityGB":{data.get("TS")},"TapeNumber":{newTapeData[2].lstrip("0")},"TapeName":"{data.get("TN")}","Body":[]}}')
                            with open(f"PyTapeProgramData/TapeDB/{data.get("FN")}", "r") as TapeEntryFileData:
                                tempData = TapeEntryFileData.read()
                                self.send_response(200)
                                self.send_header("Content-type", "application/json")
                                self.end_headers()
                                self.wfile.write(json.dumps({"status": "Authenticated", "body":tempData}).encode())
                        else:
                            self.send_response(403)
                            self.send_header("Content-type", "application/json")
                            self.end_headers()
                            self.wfile.write(json.dumps({"status": "Failed"}).encode())
                except FileNotFoundError:
                    self.send_response(403)
                    self.send_header("Content-type", "application/json")
                    self.end_headers()
                    self.wfile.write(json.dumps({"status": "Failed"}).encode())
                except Exception as e:
                    print(f"An unexpected error occurred: {e}")
                    self.send_response(500)
                    self.send_header("Content-type", "application/json")
                    self.end_headers()
                    self.wfile.write(json.dumps({"status": "Error"}).encode())
        elif self.path == "/removeEntry":
            content_length = int(self.headers['Content-Length'])
            data = json.loads(self.rfile.read(content_length).decode())
            if "../" in data.get("UN"):
                self.send_response(403)
                self.send_header("Content-type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps({"status": "Failed"}).encode())
            else:
                try:
                    with open(f"PyTapeProgramData/PassKeys/{data.get("UN")}.PTPSKY", "r") as AuthFile:
                        Password = AuthFile.read().encode()
                        if data.get("PW") == Password.decode():
                            try:
                                if os.path.isfile(f"PyTapeProgramData/TapeDB/{data.get("FN")}"):
                                    os.remove(f"PyTapeProgramData/TapeDB/{data.get("FN")}")
                                self.send_response(200)
                                self.send_header("Content-type", "application/json")
                                self.end_headers()
                                self.wfile.write(json.dumps({"status": "Authenticated"}).encode())
                            except FileNotFoundError:
                                print("File already deleted.")
                                self.send_response(200)
                                self.send_header("Content-type", "application/json")
                                self.end_headers()
                                self.wfile.write(json.dumps({"status": "Authenticated"}).encode())
                            except PermissionError:
                                print("Permission denied or file is in use.")
                                self.send_response(500)
                                self.send_header("Content-type", "application/json")
                                self.end_headers()
                                self.wfile.write(json.dumps({"status": "Failed"}).encode())
                        else:
                            self.send_response(403)
                            self.send_header("Content-type", "application/json")
                            self.end_headers()
                            self.wfile.write(json.dumps({"status": "Failed"}).encode())
                except FileNotFoundError:
                    self.send_response(403)
                    self.send_header("Content-type", "application/json")
                    self.end_headers()
                    self.wfile.write(json.dumps({"status": "Failed"}).encode())
                except Exception as e:
                    print(f"An unexpected error occurred: {e}")
                    self.send_response(500)
                    self.send_header("Content-type", "application/json")
                    self.end_headers()
                    self.wfile.write(json.dumps({"status": "Error"}).encode())


server = HTTPServer(("0.0.0.0", SERVERPORTNUMBER), ServerHandlerClass)
print(f"Server running on port {SERVERPORTNUMBER}...")
server.serve_forever()
