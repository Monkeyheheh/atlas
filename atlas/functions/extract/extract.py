from atlas.functions.checkpath.checkpath import checkpath


def extract(path, line=-1):
    """
    Extract a specific line from a file
    """
    checkpath(path)
    with open(path, "r") as f:
        lines = f.read().splitlines()

    if not lines:
        return ""

    return lines[line]