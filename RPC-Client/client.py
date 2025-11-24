from xmlrpc.client import ServerProxy
import socket

def connect_server():
    hosts = [
        "http://localhost:8000",   # Localhost
        "http://rpc-server:8000",  # Docker
    ]

    for url in hosts:
        try:
            print(f"A tentar conectar ao servidor: {url}")
            server = ServerProxy(url, allow_none=True)

            # Teste rápido: chamar um método do servidor
            server.system.listMethods()

            print(f"🟢 Conectado via {url}\n")
            return server
        
        except Exception:
            print(f"❌ Falha ao conectar a {url}")

    raise ConnectionError("Nenhum servidor RPC encontrado.")


def main():
    try:
        server = connect_server()

        print("A pedir relatório ao servidor...")
        resposta = server.relatorio_dataset()

        print("\nResposta do Servidor:\n")
        print(resposta)

    except Exception as e:
        print(f"❌ Erro: {e}")


if __name__ == "__main__":
    main()
