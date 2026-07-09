import json
import uuid
import copy
import random
from datetime import datetime, timedelta

MOCK_DATA_PATH = "profiles.json"
TARGET_VOLUME = 1500

def generate_random_date(start_year=1990, end_year=2005):
    """Gera datas de nascimento dinâmicas para pulverizar as idades (18 a ~34 anos)"""
    start_date = datetime(start_year, 1, 1)
    end_date = datetime(end_year, 12, 31)
    time_between_dates = end_date - start_date
    days_between_dates = time_between_dates.days
    random_number_of_days = random.randrange(days_between_dates)
    random_date = start_date + timedelta(days=random_number_of_days)
    return random_date.strftime("%Y-%m-%dT%H:%M:%S.%fZ")

def seed_data():
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Iniciando engine de Seed de Dados...")
    
    with open(MOCK_DATA_PATH, "r", encoding="utf-8") as file:
         original_data = json.load(file)
         
    # Extrair a array principal
    if "data" in original_data and "results" in original_data["data"]:
         profiles_array = original_data["data"]["results"]
    else:
         print("Formato JSON não suportado para o seeder automatizado.")
         return
         
    if not profiles_array:
        print("Array base vazio. Abortando.")
        return

    # Cache de templates base para duplicação com mutação
    base_templates = copy.deepcopy(profiles_array)
    new_profiles = []
    
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Mutacionando base. Volume alvo: {TARGET_VOLUME}...")
    
    # Gerando os dados em lote
    for _ in range(TARGET_VOLUME):
        # Clona aleatoriamente um dos perfis originais para herdar a estrutura aninhada
        mutated_profile = copy.deepcopy(random.choice(base_templates))
        
        # Resolve estrutura aninhada se existir ("user": {})
        target_obj = mutated_profile["user"] if "user" in mutated_profile else mutated_profile
        
        # Mutações para garantir unicidade no Frontend e Backend (Prevenção de key duplication)
        target_obj["_id"] = str(uuid.uuid4())
        
        # Mutações nos campos processados analiticamente
        target_obj["birth_date"] = generate_random_date()
        target_obj["name_length"] = random.randint(3, 15)
        
        # Aleatorizar atividade
        target_obj["recently_active"] = random.choice([True, False])
        
        # Opcional: Adicionar "bios" dinâmicas para simular processamento NLP/Filtro
        target_obj["bio"] = random.choice([
            "Amante de café e boas conversas.",
            "Procurando aventuras e trilhas novas no final de semana.",
            "Desenvolvedor nas horas vagas. Gamer sempre.",
            "Apenas vivendo um dia de cada vez.",
            "Dog person! 🐶",
            "Música ao vivo e barzinho na sexta.",
            "" # Perfil sem bio
        ])
        
        new_profiles.append(mutated_profile)
        
    # Salvar estrutura
    new_json_structure = {"data": {"results": new_profiles}}
    
    with open(MOCK_DATA_PATH, "w", encoding="utf-8") as file:
         json.dump(new_json_structure, file, indent=4)
         
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Engine Finalizada com Sucesso! {TARGET_VOLUME} registros blindados em {MOCK_DATA_PATH}.")

if __name__ == "__main__":
    seed_data()
