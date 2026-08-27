from scapy.all import IP,ICMP,TCP,UDP,send,sr1
def send_icmp(dst): return sr1(IP(dst=dst)/ICMP(),timeout=2,verbose=False)
def send_tcp_syn(dst,port): return sr1(IP(dst=dst)/TCP(dport=port,flags="S"),timeout=2,verbose=False)
def send_udp(dst,port,payload=b"network-test"): send(IP(dst=dst)/UDP(dport=port)/payload,verbose=False)
