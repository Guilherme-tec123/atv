import qrcode
import time as t



nome = input("Nome do cliente: ")
cidade = input("Cidade destino: ")
data_viagem = input("Data da viagem (dd/mm/aaaa): ")
telefone = input("Telefone (+55...): ")
hora = datetime.now().hour

if hora < 12:
    saudacao = "Bom dia"
elif hora < 18:
    saudacao = "Boa tarde"
else:
    saudacao = "Boa noite"


roteiros = {
    "rio de janeiro": "Cristo Redentor, Pão de Açúcar, Copacabana",
    "são paulo": "Ubatuba, MASP, Parque Ibirapuera",
    "salvador": "Pelourinho, Elevador Lacerda, Farol da Barra",
    "curitiba": "Jardim Botânico, Ópera de Arame, Parque Tanguá"
}

roupas = {
    "rio de janeiro": "Roupas leves e protetor solar",
    "são paulo": "Roupas confortáveis e casaco leve",
    "salvador": "Roupas leves e chapéu",
    "curitiba": "Casaco e roupas quentes"
}

cidade_lower = cidade.lower()

pontos = roteiros.get(cidade_lower, "Pontos turísticos locais")
roupa = roupas.get(cidade_lower, "Roupas adequadas ao clima")


mensagem = f"""
{saudacao}, Sr(a). {nome}!

Destino: {cidade}
Data da viagem: {data_viagem}

Pontos turísticos:
{pontos}

Sugestão de roupas:
{roupa}

Boa viagem!
"""


