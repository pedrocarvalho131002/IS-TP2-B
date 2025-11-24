from xmlrpc.server import SimpleXMLRPCServer
from xmlrpc.server import SimpleXMLRPCRequestHandler
import xml.etree.ElementTree as ET
import os

# Permite que o servidor aceite pedidos
class RequestHandler(SimpleXMLRPCRequestHandler):
    rpc_paths = ('/RPC2',)

def start_server():
    # 1. Configurar caminho para a pasta data (que está dois níveis acima/ao lado)
    base_dir = os.path.dirname(os.path.abspath(__file__))
    xml_path = os.path.join(base_dir, "..", "data", "fraud_detection.xml")

    print(f"SERVER: A iniciar...")
    print(f"A ler base de dados: {xml_path}")

    # --- FUNÇÃO DISPONÍVEL PARA O CLIENTE ---
    def get_fraud_report():
        if not os.path.exists(xml_path):
            return "❌ Erro: Base de dados XML não encontrada."
        
        try:
            tree = ET.parse(xml_path)
            root = tree.getroot()
            
            # ATUALIZADO: Usando as tags corretas (Transaction, IsFraud)
            all_transactions = root.findall(".//Transaction")
            
            fraudes = []
            for t in all_transactions:
                fraud_tag = t.find('IsFraud')
                # Verifica se a tag existe e se é '1'
                if fraud_tag is not None and fraud_tag.text == '1':
                    fraudes.append(t)
            
            total = len(fraudes)
            msg = f"--- RELATÓRIO DE SEGURANÇA ---\n"
            msg += f"Total de Transações Analisadas: {len(all_transactions)}\n"
            msg += f"FRAUDES DETETADAS: {total}\n"
            msg += "--------------------------------\n"

            if total > 0:
                msg += "Últimas 3 Fraudes detetadas:\n"
                # Mostra as últimas 3 (ou todas se forem menos de 3)
                for i, f in enumerate(fraudes[-3:]):
                    cat = f.find('Category').text
                    amount = f.find('Amount').text
                    msg += f" {i+1}. Categoria: {cat} | Valor: {amount}€\n"
            else:
                msg += "Sistema Seguro. Nenhuma anomalia detetada.\n"
                
            return msg

        except Exception as e:
            return f"Erro interno no servidor: {str(e)}"

    # 2. Iniciar servidor na porta 8000
    with SimpleXMLRPCServer(('0.0.0.0', 8000), requestHandler=RequestHandler) as server:
        server.register_introspection_functions()
        server.register_function(get_fraud_report, 'relatorio_seguranca')
        
        print("✅ Servidor RPC Online na porta 8000! (Ctrl+C para parar)")
        server.serve_forever()

if __name__ == "__main__":
    start_server()