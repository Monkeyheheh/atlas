import subprocess


def run(cmd):
    """
    Runs a shell command and returns stdout as text
    """
    result = subprocess.run(
        cmd,
        shell=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    return result.stdout