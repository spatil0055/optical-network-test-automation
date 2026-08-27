import socket
class TCPClient:
    def __init__(self,host,port,timeout=5): self.host=host; self.port=port; self.timeout=timeout
    def connect(self):
        s=socket.socket(); s.settimeout(self.timeout)
        try: s.connect((self.host,self.port)); return {"success":True}
        except OSError as e: return {"success":False,"error":str(e)}
        finally: s.close()
class UDPClient:
    def __init__(self,host,port,timeout=3): self.host=host; self.port=port; self.timeout=timeout
    def send(self,payload=b"network-test"):
        s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM); s.settimeout(self.timeout)
        try: s.sendto(payload,(self.host,self.port)); return {"success":True}
        except OSError as e: return {"success":False,"error":str(e)}
        finally: s.close()
