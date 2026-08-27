import platform, re, socket, subprocess, time, yaml

def load_config(path="config/test_config.yaml"):
    with open(path, encoding="utf-8") as f: return yaml.safe_load(f)

def ping_statistics(host, count=4):
    cmd = (["ping","-n",str(count),host] if platform.system().lower()=="windows" else ["ping","-c",str(count),host])
    r = subprocess.run(cmd, capture_output=True, text=True); out=r.stdout
    m = re.search(r"(\d+(?:\.\d+)?)%.*(?:loss|lost)", out, re.I) or re.search(r"(\d+(?:\.\d+)?)% packet loss", out, re.I)
    loss=float(m.group(1)) if m else None
    m = re.search(r"Average = (\d+)ms", out, re.I) or re.search(r"=\s*[\d.]+/([\d.]+)/[\d.]+/", out)
    latency=float(m.group(1)) if m else None
    return {"reachable":r.returncode==0,"loss_percent":loss,"avg_latency_ms":latency,"raw":out}

def ping_host(host,count=4): return ping_statistics(host,count)["reachable"]

def check_tcp_port(host,port,timeout=3):
    s=socket.socket(); s.settimeout(timeout); start=time.perf_counter()
    try:
        s.connect((host,port)); return {"success":True,"latency_ms":(time.perf_counter()-start)*1000}
    except OSError as e: return {"success":False,"error":str(e)}
    finally: s.close()
