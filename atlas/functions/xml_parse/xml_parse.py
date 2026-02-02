import xml.etree.ElementTree as ET


def xml_parse(xml_string):
    """Parse XML string to dictionary."""
    root = ET.fromstring(xml_string)
    return {root.tag: root.text or {child.tag: child.text for child in root}}