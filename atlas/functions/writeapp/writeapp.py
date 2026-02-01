from atlas.functions.checkpath.checkpath import checkpath


def writeapp(path, content):
    checkpath(path)
    with open(path, "a") as f:
        f.write("\n" + content)