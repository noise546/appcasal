#!/usr/bin/env python3
"""
Script de teste para verificar se o aplicativo está funcionando
"""

import requests
import sys

def test_app():
    """Testa se o aplicativo está respondendo"""
    try:
        # Testar a página inicial
        response = requests.get('http://localhost:5000', timeout=5)
        
        if response.status_code == 200:
            print("✅ Aplicativo está funcionando!")
            print(f"Status Code: {response.status_code}")
            print(f"Tamanho da resposta: {len(response.text)} bytes")
            
            # Verificar se contém elementos esperados
            if "Jogo de Casais" in response.text:
                print("✅ Título encontrado na página")
            else:
                print("❌ Título não encontrado")
                
            if "Iniciar Jogo" in response.text:
                print("✅ Botão de iniciar encontrado")
            else:
                print("❌ Botão de iniciar não encontrado")
                
            return True
        else:
            print(f"❌ Erro: Status Code {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Erro: Não foi possível conectar ao aplicativo")
        print("Verifique se o aplicativo está rodando em http://localhost:5000")
        return False
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testando aplicativo Jogo de Casais...")
    success = test_app()
    
    if success:
        print("\n🎉 Aplicativo está funcionando corretamente!")
        print("🌐 Acesse: http://localhost:5000")
    else:
        print("\n💥 Aplicativo não está funcionando corretamente")
        sys.exit(1) 