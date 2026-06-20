import xml.etree.ElementTree as ET

def extract_permissions(manifest_path):

    permissions = []

    tree = ET.parse(manifest_path)
    root = tree.getroot()

    for elem in root.iter():

        if "uses-permission" in elem.tag:

            for value in elem.attrib.values():
                permissions.append(value)

    return permissions