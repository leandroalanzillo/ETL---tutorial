# Importação de bibliotecas:
import requests
import json
import pandas as pd 

# Limite
limit = 10

#BLOCO 2
# Extração
# Requisição dos endpoints para extrair dados da API dummyJSON:
def extract_data(endpoint): 
    response = requests.get(endpoint)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Erro ao extrair os dados da API: {response.status_code}")
        return None

#BLOCO 3
# Carregamento
# Recebe o JSON e salva como: "id.JSON"
def load_data(data, path):
    id = data["id"]
    with open(f"{path}/{id}.json", "w") as file:
        json.dump(data, file)

#BLOCO 4
# Busca e salva dado por dado até encontrar todos
def loop_load_data(endpoint):
    url = "https://dummyjson.com/" + endpoint
    i = 1
    while True:
        data = extract_data(url + "/" + str(i))
        if data and i <= limit:
            load_data(data, "raw/" + endpoint)
        elif i > limit:
            break
        else:
            print(f"Erro ao extrair os dados da API: {data}")
            break
        i += 1

def transform_data(data):
    pass

#BLOCO 5
# Essa lista é o parâmetro pelo qual ocorrem os loops
endpoints = ["users", "products"]

for endpoint in endpoints:
    loop_load_data(endpoint)

#BLOCO 6
# Transformação
def transform_data_json_to_csv(endpoint, i):
    print(f"Transformando {endpoint}/{i}.json para csv")
    with open(f"raw/{endpoint}/{i}.json", "r") as file:
        data = json.load(file)
    # Convertendo o JSON para CSV (json_normalize achata campos aninhados):
    df = pd.json_normalize(data)
    df.to_csv(f"curated/{endpoint}/{i}.csv", index=False)

for endpoint in endpoints:
    for i in range(1, limit + 1):
        transform_data_json_to_csv(endpoint, i)