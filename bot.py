import os, stat, subprocess, urllib.request

p = "/home/container/neotenet"
url = "https://github.com/SAMSERVICA/NEOTerminal/releases/download/latest/neotenet"

if not os.path.exists(p):
    urllib.request.urlretrieve(url, p)

os.chmod(p, stat.S_IRWXU)
subprocess.run([p])
