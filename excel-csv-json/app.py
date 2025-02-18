import script as s

# Create a new instance of the script class
script = s.Scripts()

# json to excel
json_data = script.load_data('credenciados-saude.json')
script.json_to_excel(json_data, 'credenciados-saude.xlsx')
print('JSON to Excel done!')

# Funcao para colocar todos os nomes das especialidades dos credenciados no json
# import json

# def map_specialties(data, categories):
#     """ Mapeia os IDs das especialidades para seus respectivos nomes e garante que ID_CATEGORIA seja string. """
#     for item in data:
#         item["ID_CATEGORIA"] = str(item.get("ID_CATEGORIA", ""))  # Converte para string
#         ids = item["ID_CATEGORIA"].split(",")  # Garante que seja tratado como string e dividido por vírgulas
#         specialties = [categories.get(int(i.strip()), {"nome": "Desconhecido"})["nome"] for i in ids if i.strip().isdigit()]
#         item["ESPECIALIDADES"] = ", ".join(specialties)
#     return data

# # Dicionário de categorias
# categorias =  { 
#   1: { "id": "1", "nome": "Supermercado" }, 
#   2: { "id": "2", "nome": "Lanchonete" }, 
#   3: { "id": "3", "nome": "Barbearia" }, 
#   4: { "id": "4", "nome": "Restaurante" },
#   5: { "id": "5", "nome": "Farmácia" }, 
#   6: { "id": "6", "nome": "Padaria" }, 
#   7: { "id": "7", "nome": "Loja de Roupas" }, 
#   8: { "id": "8", "nome": "Loja de Calçados" }, 
#   9: { "id": "9", "nome": "Pet Shop" }, 
#   10: { "id": "10", "nome": "Posto de Combustível" }, 
#   11: { "id": "11", "nome": "Casa de Ração" }, 
#   12: { "id": "12", "nome": "Loja de Móveis" }, 
#   13: { "id": "13", "nome": "Assistência Técnica" }, 
#   14: { "id": "14", "nome": "Churrascaria" }, 
#   15: { "id": "15", "nome": "Sorveteria" }, 
#   16: { "id": "16", "nome": "Loja de Brinquedos" }, 
#   17: { "id": "17", "nome": "Distribuidora de Cesta Básica" }, 
#   18: { "id": "18", "nome": "Despachante" }, 
#   19: { "id": "19", "nome": "Peixaria" }, 
#   20: { "id": "20", "nome": "Joalheiria" }, 
#   21: { "id": "21", "nome": "Mercearia" }, 
#   22: { "id": "22", "nome": "Empório" }, 
#   23: { "id": "23", "nome": "Beleza e Estética" }, 
#   24: { "id": "24", "nome": "Doceria" }, 
#   25: { "id": "25", "nome": "Ótica" }, 
#   26: { "id": "26", "nome": "Pizzaria" }, 
#   27: { "id": "27", "nome": "Loja de Informática" }, 
#   28: { "id": "28", "nome": "Loja de Salgados" }, 
#   29: { "id": "29", "nome": "Loja de Motos" }, 
#   30: { "id": "30", "nome": "Bar" }, 
#   31: { "id": "31", "nome": "Papelaria" }, 
#   32: { "id": "32", "nome": "Loja Esportiva" }, 
#   33: { "id": "33", "nome": "Boliche" }, 
#   34: { "id": "34", "nome": "Casa de Carnes" }, 
#   35: { "id": "35", "nome": "Material de Construção" },
#   # Ids "de" c"ateg""orias" referentes a credenciados beOne Saúde 
#   36: { "id": "36", "nome": "Ultrassonografia" }, 
#   37: { "id": "37", "nome": "Cardiologia" }, 
#   38: { "id": "38", "nome": "Neurologia" }, 
#   39: { "id": "39", "nome": "Nutrição" }, 
#   40: { "id": "40", "nome": "Psicologia" }, 
#   41: { "id": "41", "nome": "Dermatologia" }, 
#   42: { "id": "42", "nome": "Oftalmologia" }, 
#   43: { "id": "43", "nome": "Ortopedia" }, 
#   44: { "id": "44", "nome": "Fisioterapia" }, 
#   45: { "id": "45", "nome": "Odontologia" }, 
#   46: { "id": "46", "nome": "Ginecologia" }, 
#   47: { "id": "47", "nome": "Fonoaudiologia" }, 
#   48: { "id": "48", "nome": "Endocrinologia" }, 
#   49: { "id": "49", "nome": "Urologia" }, 
#   50: { "id": "50", "nome": "Otorrinolaringologia" }, 
#   51: { "id": "51", "nome": "Pediatria" }, 
#   52: { "id": "52", "nome": "Neuropsicopedagogia" }, 
#   53: { "id": "53", "nome": "Clínico Geral" }, 
#   54: { "id": "54", "nome": "Psicologia Infantil" }, 
#   55: { "id": "55", "nome": "Psicopedagogia" }, 
#   56: { "id": "56", "nome": "Psiquiatria" }, 
#   57: { "id": "57", "nome": "Cirurgia Vascular" }, 
#   58: { "id": "58", "nome": "Reumatologia" }, 
#   59: { "id": "59", "nome": "Cirurgia Plástica" }, 
#   60: { "id": "60", "nome": "Coloprocotologia" }, 
#   61: { "id": "61", "nome": "Cirurgia Geral" }, 
#   62: { "id": "62", "nome": "Oncologia Clínico" }, 
#   63: { "id": "63", "nome": "Oncologia Hematológica" }, 
#   64: { "id": "64", "nome": "Geriatria" }, 
#   65: { "id": "65", "nome": "Ortodontia" }, 
#   66: { "id": "66", "nome": "Homeopatia" }, 
#   67: { "id": "67", "nome": "Mastologia" }, 
#   68: { "id": "68", "nome": "Gastroenterologia" }, 
#   69: { "id": "69", "nome": "Hepatologia" }, 
#   70: { "id": "70", "nome": "Cirurgia do Aparelho Digestivo" }, 
#   71: { "id": "71", "nome": "Endoscopia" }, 
#   72: { "id": "72", "nome": "Cirurgia Quadril" }, 
#   73: { "id": "73", "nome": "Cirurgia Joelho" }, 
#   74: { "id": "74", "nome": "Cirurgia Mãos" }, 
#   75: { "id": "75", "nome": "Cirurgia Ombro" }, 
#   76: { "id": "76", "nome": "Cirurgia da Coluna" }, 
#   77: { "id": "77", "nome": "Cirurgia do Pé e Tornozelo" }, 
#   78: { "id": "78", "nome": "Anestesiologia" }, 
#   79: { "id": "79", "nome": "Angiologia" }, 
#   80: { "id": "80", "nome": "Pneumologia" }, 
#   81: { "id": "81", "nome": "Nutrologia" }, 
#   82: { "id": "82", "nome": "Mamografia" }, 
#   83: { "id": "83", "nome": "Raio X" }, 
#   84: { "id": "84", "nome": "Hemograma" }, 
#   85: { "id": "85", "nome": "Ressonância Magnética" }, 
#   86: { "id": "86", "nome": "Tomografia" }, 
#   87: { "id": "87", "nome": "Exames de Sangue" }, 
#   88: { "id": "88", "nome": "Exames Laboratoriais" }, 
#   99: { "id": "99", "nome": "Outros" }
# }

# # Exemplo de JSON de entrada
# data = script.load_data("credenciados-saude.json")

# # Processamento
# data_with_specialties = map_specialties(data, categorias)

# # Salvar JSON atualizado
# with open("dados_atualizados.json", "w", encoding="utf-8") as f:
#     json.dump(data_with_specialties, f, ensure_ascii=False, indent=4)

# print("Arquivo JSON atualizado com especialidades gerado com sucesso!")