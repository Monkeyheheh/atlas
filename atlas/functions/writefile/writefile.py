from atlas.functions.checkpath.checkpath import checkpath


def writefile(path, content):
    checkpath(path)
    with open(path, "w") as f:
        f.write(content)