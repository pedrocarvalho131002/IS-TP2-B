from xmlrpc.server import SimpleXMLRPCServer
from xmlrpc.server import SimpleXMLRPCRequestHandler
import xml.etree.ElementTree as ET
import os

class RequestHandler(SimpleXMLRPCRequestHandler):
    rpc_paths = ('/RPC2',)

def start_server():
    # O caminho do XML funciona tanto localmente como no Docker
    base_dir = os.path.dirname(os.path.abspath(__file__))

    # Se existe a pasta local "data", usa-a
    local_xml = os.path.join(base_dir, "..", "data", "output.xml")

    # Se estiver dentro do Docker, a pasta montada será /app/data/output.xml
    docker_xml = "/app/data/output.xml"

    # Escolher automaticamente qual existe
    xml_path = local_xml if os.path.exists(local_xml) else docker_xml

    print("SERVER: A iniciar...")
    print(f"XML carregado de: {xml_path}")

    def relatorio_dataset():
        if not os.path.exists(xml_path):
            return f"❌ Erro: Base de dados XML não encontrada.\nProcurado em: {xml_path}"

        try:
            tree = ET.parse(xml_path)
            root = tree.getroot()

            records = root.findall(".//Record")
            total_records = len(records)

            if total_records == 0:
                return "⚠️ XML válido mas sem registos."

            first = records[0]
            colunas = [elem.tag for elem in first]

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

    # Escutar em todas as interfaces = funciona local + Docker
    with SimpleXMLRPCServer(('0.0.0.0', 8000), requestHandler=RequestHandler) as server:
        server.register_introspection_functions()
        server.register_function(relatorio_dataset, 'relatorio_dataset')

        print("✅ Servidor RPC Online na porta 8000! (Ctrl+C para parar)")
        server.serve_forever()


if __name__ == "__main__":
    start_server()
