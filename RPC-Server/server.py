from xmlrpc.server import SimpleXMLRPCServer
from xmlrpc.server import SimpleXMLRPCRequestHandler
import xml.etree.ElementTree as ET
import os

class RequestHandler(SimpleXMLRPCRequestHandler):
    rpc_paths = ('/RPC2',)

def start_server():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    xml_path = os.path.join(base_dir, "..", "data", "output.xml")  # XML genérico

    print("SERVER: A iniciar...")
    print(f"A carregar base de dados: {xml_path}")

    # Função RPC exposta ao cliente
    def relatorio_dataset():
        if not os.path.exists(xml_path):
            return "❌ Erro: Base de dados XML não encontrada."

        try:
            tree = ET.parse(xml_path)
            root = tree.getroot()

            # Cada linha do CSV virou um <Record>
            records = root.findall(".//Record")
            total_records = len(records)

            if total_records == 0:
                return "⚠️ XML válido mas sem registos."

            # Extrair colunas dinamicamente
            first = records[0]
            colunas = [elem.tag for elem in first]

            # Construir relatório
            msg = "\n📊 --- RELATÓRIO DO DATASET ---\n"
            msg += f"Total de Registos: {total_records}\n"
            msg += f"Total de Colunas: {len(colunas)}\n"
            msg += "Colunas Detetadas:\n"

            for c in colunas:
                msg += f"  - {c}\n"

            msg += "\n✔️ Relatório concluído.\n"
            return msg

        except Exception as e:
            return f"❌ Erro interno no servidor: {str(e)}"

    # Iniciar servidor na porta 8000
    with SimpleXMLRPCServer(('0.0.0.0', 8000), requestHandler=RequestHandler) as server:
        server.register_introspection_functions()
        server.register_function(relatorio_dataset, 'relatorio_dataset')

        print("✅ Servidor RPC Online na porta 8000! (Ctrl+C para parar)")
        server.serve_forever()


if __name__ == "__main__":
    start_server()
