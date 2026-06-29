import subprocess

def pkgacct(user):
    cmd = f"/scripts/pkgacct {user}"
    return subprocess.call(cmd, shell=True)
