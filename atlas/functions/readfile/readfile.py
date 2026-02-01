from atlas.functions.checkpath.checkpath import checkpath


def readfile(path):
    checkpath(path)
    with open(path, "r") as f:
        return f.read().strip()