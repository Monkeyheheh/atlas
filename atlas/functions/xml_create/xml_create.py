import xml.etree.ElementTree as ET


def xml_create(data, root_name="root"):
    """Create XML from dictionary."""
    root = ET.Element(root_name)
    for key, value in data.items():
        child = ET.SubElement(root, key)
        child.text = str(value)
    return ET.tostring(root, encoding='unicode')