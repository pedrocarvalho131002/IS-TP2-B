import pandas as pd
import xml.etree.ElementTree as ET
from xml.dom import minidom
import os

def convert_csv_to_xml(csv_path, xml_path):
    #Ler o CSV
    print(f"A ler {csv_path}...")
    df = pd.read_csv(csv_path)
    
    df_subset = df.head(500)

    #Estrutura XML
    root = ET.Element("FraudDetectionData")

    for _, row in df_subset.iterrows():
        transacao = ET.SubElement(root, "Transaction")
        
        ET.SubElement(transacao, "TransactionID").text = str(row['transaction_id'])
        ET.SubElement(transacao, "UserID").text = str(row['user_id'])
        ET.SubElement(transacao, "Amount").text = str(row['amount'])
        ET.SubElement(transacao, "Country").text = str(row['country'])
        ET.SubElement(transacao, "Category").text = str(row['merchant_category'])
        ET.SubElement(transacao, "Time").text = str(row['transaction_time'])
        ET.SubElement(transacao, "IsFraud").text = str(row['is_fraud'])

    #Guardar XML
    xml_str = minidom.parseString(ET.tostring(root)).toprettyxml(indent="  ")
    
    os.makedirs(os.path.dirname(xml_path), exist_ok=True)
    
    with open(xml_path, "w", encoding="utf-8") as f:
        f.write(xml_str)
    
    print(f"Sucesso! XML gerado em: {xml_path}")

if __name__ == "__main__":
    convert_csv_to_xml("data/fraud_detection.csv", "data/fraud_detection.xml")