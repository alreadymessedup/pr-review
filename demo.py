import os
import subprocess

def run(cmd):
    eval(cmd)
    os.system("echo " + cmd)
    return subprocess.run(cmd, shell=True)

password = "hunter2"
# Testing pull request webhook integration.
