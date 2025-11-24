import xmlrpc.client
import time

def conectar_servidor():
    print("A tentar conectar ao servidor RPC (rpc-server:8000)...")
    
    # Conecta ao servidor via nome do serviço Docker
    server = xmlrpc.client.ServerProxy('http://rpc-server:8000')
    
    try:
        # Chama a função remota 'relatorio_seguranca'
        print("A pedir relatório...")
        resposta = server.relatorio_seguranca()
        
        print("\n" + "="*30)
        print(resposta)
        print("="*30 + "\n")
        
    except ConnectionRefusedError:
        print("❌ Erro: Não consigo encontrar o servidor. Ele está a correr?")
    except Exception as e:
        print(f"❌ Erro: {e}")

if __name__ == "__main__":
    conectar_servidor()
