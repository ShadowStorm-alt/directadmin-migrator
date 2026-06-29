import shutil

def check_free(path):
    total, used, free = shutil.disk_usage(path)
    return free
