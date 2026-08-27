import paramiko
class SSHClient:
    def __init__(self,hostname,username,password,port=22): self.hostname=hostname; self.username=username; self.password=password; self.port=port; self.client=None
    def connect(self):
        self.client=paramiko.SSHClient(); self.client.set_missing_host_key_policy(paramiko.AutoAddPolicy()); self.client.connect(self.hostname,username=self.username,password=self.password,port=self.port,timeout=10)
    def execute(self,command):
        if not self.client: raise RuntimeError("SSH connection is not established")
        _,out,err=self.client.exec_command(command); return out.read().decode(errors="replace"),err.read().decode(errors="replace")
    def close(self):
        if self.client: self.client.close(); self.client=None
