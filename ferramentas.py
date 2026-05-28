"""""
Arquivo com as ferramentas de comunicação com APIs

"""""

import requests




#Função chamada buscar_cep(cep)
def buscar_cep(cep: str) -> dict:
    """
    A função recebe um cep, consulta uma API e devolve informações sobre um cep
    """
    respostas = requests.get(f"https://cep.awesomeapi.com.br/json/{cep}", timeout=10)
    return respostas.json()


print(buscar_cep("06501115"))
