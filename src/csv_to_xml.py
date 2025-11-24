import pandas as pd
import xml.etree.ElementTree as ET
from xml.dom import minidom
import os

def convert_csv_to_xml(csv_path, xml_path):
    print(f"A ler {csv_path}...")
    df = pd.read_csv(csv_path)

    df_subset = df.head(500)

    root = ET.Element("Data")

    for _, row in df_subset.iterrows():
        item = ET.SubElement(root, "Record")

        # Criar elementos XML dinamicamente a partir das colunas do CSV
        for col in df.columns:
            value = row[col]
            ET.SubElement(item, col).text = "" if pd.isna(value) else str(value)

    xml_str = minidom.parseString(
        ET.tostring(root, encoding="utf-8")
    ).toprettyxml(indent="  ")

    os.makedirs(os.path.dirname(xml_path), exist_ok=True)

    with open(xml_path, "w", encoding="utf-8") as f:
        f.write(xml_str)

    print(f"Sucesso! XML criado em {xml_path}")

if __name__ == "__main__":
    convert_csv_to_xml("data/input.csv", "data/output.xml")
