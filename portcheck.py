#!/usr/bin/env python3
"""PortCheck — Quick TCP port scanner. Check if ports are open. Author: HamdenTwins Digital. MIT. v1.0.0"""
import sys, socket, argparse, time, concurrent.futures
V="1.0.0"

COMMON_PORTS = {21:"FTP",22:"SSH",23:"Telnet",25:"SMTP",53:"DNS",80:"HTTP",110:"POP3",143:"IMAP",443:"HTTPS",993:"IMAPS",995:"POP3S",3306:"MySQL",3389:"RDP",5432:"PostgreSQL",6379:"Redis",8080:"HTTP-Alt",8443:"HTTPS-Alt",27017:"MongoDB"}

def check_port(host, port, timeout=2):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            service = COMMON_PORTS.get(port, "unknown")
            return (port, True, service)
    except: return (port, False, COMMON_PORTS.get(port,"?"))

def main():
    p = argparse.ArgumentParser(description=f"PortCheck v{V}")
    p.add_argument("host")
    p.add_argument("-p","--ports",default="common",help="Ports: common, all, or comma-separated")
    p.add_argument("-t","--timeout",type=float,default=2)
    a = p.parse_args()
    
    if a.ports == "common": ports = list(COMMON_PORTS.keys())
    elif a.ports == "all": ports = list(range(1,1025))
    else: ports = [int(x) for x in a.ports.split(",")]
    
    print(f"PortCheck v{V} — {a.host}\n")
    open_ports = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=50) as ex:
        futures = {ex.submit(check_port, a.host, p, a.timeout): p for p in ports}
        for f in concurrent.futures.as_completed(futures):
            port, is_open, svc = f.result()
            if is_open: 
                open_ports.append((port, svc))
                print(f"  {port:6d}  OPEN    {svc}")
    
    print(f"\n  {len(open_ports)} open ports found")

if __name__=="__main__": main()
