from lxml import etree
import os

def criar_xml_apenas_fraudes():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(script_dir, "..", "data", "fraud_detection.xml")
    output_path = os.path.join(script_dir, "..", "data", "sub_FRAUDES.xml")

    if not os.path.exists(input_path):
        print("Erro: fraud_detection.xml não encontrado.")
        return

    try:
        print("A carregar o XML original...")
        tree = etree.parse(input_path)
        
        xpath_query = "//Transaction[IsFraud='1']"
        
        print("A filtrar por: //Transaction[IsFraud='1']")
        fraudes = tree.xpath(xpath_query)
        
        quantidade = len(fraudes)
        print(f"Encontradas {quantidade} transações fraudulentas!")

        if quantidade > 0:
            # Cria a raiz do novo ficheiro
            nova_raiz = etree.Element("FraudAlerts")
            
            # Adiciona as transações encontradas
            for transacao in fraudes:
                nova_raiz.append(transacao)
                
            # Grava o ficheiro
            print(f"A gravar em: {output_path}")
            nova_arvore = etree.ElementTree(nova_raiz)
            nova_arvore.write(output_path, pretty_print=True, xml_declaration=True, encoding="utf-8")
            print("SUCESSO! O ficheiro 'sub_FRAUDES.xml' foi criado.")
        else:
            print("Deu ERRO!!")

    except Exception as e:
        print(f"❌ Erro: {e}")

if __name__ == "__main__":
    criar_xml_apenas_fraudes()