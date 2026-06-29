import subprocess

def rsync(src, dst):
    cmd = f"rsync -avz {src} {dst}"
    return subprocess.call(cmd, shell=True)
