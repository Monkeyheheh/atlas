import os
import shutil


def rm_tree(path):
    if os.path.exists(path):
        shutil.rmtree(path, ignore_errors=True)