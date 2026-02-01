from atlas.functions.checkpath.checkpath import checkpath


def writeinline(path, line, content):
    """
    Write content to a specific line in a file.
    Extends the file with empty lines if necessary.
    """
    checkpath(path)

    # Read existing lines
    with open(path, "r") as f:
        lines = f.read().splitlines()

    # Extend the list with empty lines if needed
    while len(lines) <= line:
        lines.append("")

    # Replace the specific line
    lines[line] = content

    # Write back all lines
    with open(path, "w") as f:
        f.write("\n".join(lines))