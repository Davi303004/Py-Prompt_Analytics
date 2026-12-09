# Importando as bibliotecas que serão usadas

from faker import Faker
import random
import pandas as pd

'''
- Categoria do Modelo
- Tempo de Execução
- Tipo de Prompt
- Categoria do Prompt
- Tokens Gastos
- Plano do Usuário
- Custo de Requisição
- Data e Hora da Requisição
'''

# Dados a serem Selecionados

model_select = [
    "Rápido",
    "Intermediário",
    "Avançado"
]

prompt_type_select = [
    "Raso",
    "Intermediário",
    "Complexo"
]

promt_category_select = [
    "Pesquisa na Web",
    "Correção de Código",
    "Criação de Código",
    "Criação de Imagem",
    "Análise de Dados",
    "Tradução de Textos",
    "Resumo de Textos",
    "Resolução de Problemas Lógicos"
]

user_plan_select = ["Gratuito", "Premium"]

# Inicializando o Faker
fake = Faker('pt_BR')

# Função de Geração de Dados
def generate_data():

  # Escolhas dentro dos Arrays já criados
  model_type = random.choice(model_select)
  prompt_type = random.choice(prompt_type_select)
  prompt_category = random.choice(promt_category_select)
  user_plan = random.choice(user_plan_select)

  # Condição de escolha "Tokens Gastos"
  match prompt_type:
    case "Raso":

      match model_type:
        case "Rápido":
          variation = 1.35
          match prompt_category:
            case "Pesquisa na Web":
              tokens_spent = random.randint(1700, round(1700 * variation))
            case "Correção de Código":
              tokens_spent = random.randint(650, round(650 * variation))
            case "Criação de Código":
              tokens_spent = random.randint(375, round(375 * variation))
            case "Criação de Imagem":
              tokens_spent = random.randint(40, round(40 * variation))
            case "Análise de Dados":
              tokens_spent = random.randint(1250, round(1250 * variation))
            case "Tradução de Textos":
              tokens_spent = random.randint(300, round(300 * variation))
            case "Resumo de Textos":
              tokens_spent = random.randint(1100, round(1100 * variation))
            case "Resolução de Problemas Lógicos":
              tokens_spent = random.randint(450, round(450 * variation))

        case "Intermediário":
          variation = 1.47
          match prompt_category:
            case "Pesquisa na Web":
              tokens_spent = random.randint(1850, round(1850 * variation))
            case "Correção de Código":
              tokens_spent = random.randint(900, round(900 * variation))
            case "Criação de Código":
              tokens_spent = random.randint(725, round(725 * variation))
            case "Criação de Imagem":
              tokens_spent = random.randint(78, round(78 * variation))
            case "Análise de Dados":
              tokens_spent = random.randint(1500, round(1500 * variation))
            case "Tradução de Textos":
              tokens_spent = random.randint(625, round(625 * variation))
            case "Resumo de Textos":
              tokens_spent = random.randint(1200, round(1200 * variation))
            case "Resolução de Problemas Lógicos":
              tokens_spent = random.randint(1000, round(1000 * variation))

        case "Avançado":
          variation = 1.52
          match prompt_category:
            case "Pesquisa na Web":
              tokens_spent = random.randint(2000, round(2000 * variation))
            case "Correção de Código":
              tokens_spent = random.randint(1150, round(1150 * variation))
            case "Criação de Código":
              tokens_spent = random.randint(1075, round(1075 * variation))
            case "Criação de Imagem":
              tokens_spent = random.randint(115, round(115 * variation))
            case "Análise de Dados":
              tokens_spent = random.randint(1750, round(1750 * variation))
            case "Tradução de Textos":
              tokens_spent = random.randint(950, round(950 * variation))
            case "Resumo de Textos":
              tokens_spent = random.randint(1300, round(1300 * variation))
            case "Resolução de Problemas Lógicos":
              tokens_spent = random.randint(1550, round(1550 * variation))

    case "Intermediário":

      match model_type:
        case "Rápido":
          variation = 1.35
          match prompt_category:
            case "Pesquisa na Web":
              tokens_spent = random.randint(3450, round(3450 * variation))
            case "Correção de Código":
              tokens_spent = random.randint(1200, round(1200 * variation))
            case "Criação de Código":
              tokens_spent = random.randint(488, round(488 * variation))
            case "Criação de Imagem":
              tokens_spent = random.randint(70, round(70 * variation))
            case "Análise de Dados":
              tokens_spent = random.randint(4500, round(4500 * variation))
            case "Tradução de Textos":
              tokens_spent = random.randint(600, round(600 * variation))
            case "Resumo de Textos":
              tokens_spent = random.randint(2600, round(2600 * variation))
            case "Resolução de Problemas Lógicos":
              tokens_spent = random.randint(550, round(550 * variation))

        case "Intermediário":
          variation = 1.47
          match prompt_category:
            case "Pesquisa na Web":
              tokens_spent = random.randint(3600, round(3600 * variation))
            case "Correção de Código":
              tokens_spent = random.randint(1450, round(1450 * variation))
            case "Criação de Código":
              tokens_spent = random.randint(838, round(838 * variation))
            case "Criação de Imagem":
              tokens_spent = random.randint(108, round(108 * variation))
            case "Análise de Dados":
              tokens_spent = random.randint(4750, round(4750 * variation))
            case "Tradução de Textos":
              tokens_spent = random.randint(925, round(925 * variation))
            case "Resumo de Textos":
              tokens_spent = random.randint(2700, round(2700 * variation))
            case "Resolução de Problemas Lógicos":
              tokens_spent = random.randint(1100, round(1100 * variation))

        case "Avançado":
          variation = 1.52
          match prompt_category:
            case "Pesquisa na Web":
              tokens_spent = random.randint(3750, round(3750 * variation))
            case "Correção de Código":
              tokens_spent = random.randint(1750, round(1750 * variation))
            case "Criação de Código":
              tokens_spent = random.randint(1188, round(1188 * variation))
            case "Criação de Imagem":
              tokens_spent = random.randint(145, round(145 * variation))
            case "Análise de Dados":
              tokens_spent = random.randint(5000, round(5000 * variation))
            case "Tradução de Textos":
              tokens_spent = random.randint(1250, round(1250 * variation))
            case "Resumo de Textos":
              tokens_spent = random.randint(2800, round(2800 * variation))
            case "Resolução de Problemas Lógicos":
              tokens_spent = random.randint(1650, round(1650 * variation))

    case "Complexo":

      match model_type:
        case "Rápido":
          variation = 1.35
          match prompt_category:
            case "Pesquisa na Web":
              tokens_spent = random.randint(5200, round(5200 * variation))
            case "Correção de Código":
              tokens_spent = random.randint(1750, round(1750 * variation))
            case "Criação de Código":
              tokens_spent = random.randint(600, round(600 * variation))
            case "Criação de Imagem":
              tokens_spent = random.randint(100, round(100 * variation))
            case "Análise de Dados":
              tokens_spent = random.randint(7750, round(7750 * variation))
            case "Tradução de Textos":
              tokens_spent = random.randint(900, round(900 * variation))
            case "Resumo de Textos":
              tokens_spent = random.randint(4100, round(4100 * variation))
            case "Resolução de Problemas Lógicos":
              tokens_spent = random.randint(650, round(650 * variation))

        case "Intermediário":
          variation = 1.47
          match prompt_category:
            case "Pesquisa na Web":
              tokens_spent = random.randint(5350, round(5350 * variation))
            case "Correção de Código":
              tokens_spent = random.randint(2000, round(2000 * variation))
            case "Criação de Código":
              tokens_spent = random.randint(950, round(950 * variation))
            case "Criação de Imagem":
              tokens_spent = random.randint(138, round(138 * variation))
            case "Análise de Dados":
              tokens_spent = random.randint(8000, round(8000 * variation))
            case "Tradução de Textos":
              tokens_spent = random.randint(1225, round(1225 * variation))
            case "Resumo de Textos":
              tokens_spent = random.randint(4200, round(4200 * variation))
            case "Resolução de Problemas Lógicos":
              tokens_spent = random.randint(1200, round(1200 * variation))

        case "Avançado":
          variation = 1.52
          match prompt_category:
            case "Pesquisa na Web":
              tokens_spent = random.randint(5500, round(5500 * variation))
            case "Correção de Código":
              tokens_spent = random.randint(2250, round(2250 * variation))
            case "Criação de Código":
              tokens_spent = random.randint(1300, round(1300 * variation))
            case "Criação de Imagem":
              tokens_spent = random.randint(175, round(175 * variation))
            case "Análise de Dados":
              tokens_spent = random.randint(8250, round(8250 * variation))
            case "Tradução de Textos":
              tokens_spent = random.randint(1550, round(1550 * variation))
            case "Resumo de Textos":
              tokens_spent = random.randint(4300, round(4300 * variation))
            case "Resolução de Problemas Lógicos":
              tokens_spent = random.randint(1750, round(1750 * variation))

  # Condição de escolha "Custo da Requisição"
  match model_type:
    case "Rápido":
     token_cost = 1.2
     request_cost = round(tokens_spent * token_cost, 2)
    case "Intermediário":
      token_cost = 6.7
      request_cost = round(tokens_spent * token_cost, 2)
    case "Avançado":
      token_cost = 21
      request_cost = round(tokens_spent * token_cost, 2)

  # Condição de escolha "Tempo de Execução"
  match model_type:
    case "Rápido":
      # Time to First Token (Tempo que o Modelo Leva para ler e começar a escrever)
      TTFT = 0.055
      vel = 160 # Quantidade de Tokens lidos por segundo

      execution_time = round((tokens_spent / vel) + TTFT,2)
    case "Intermediário":
      # Time to First Token (Tempo que o Modelo Leva para ler e começar a escrever)
      TTFT = 1.15
      vel = 80 # Quantidade de Tokens lidos por segundo

      execution_time = round((tokens_spent / vel) + TTFT,2)
    case "Avançado":
      # Time to First Token (Tempo que o Modelo Leva para ler e começar a escrever)
      TTFT = 2.75
      vel = 45 # Quantidade de Tokens lidos por segundo

      execution_time = round((tokens_spent / vel) + TTFT,2)

  # Geração do Horário da Requisição
  request_date = fake.date_time_between(
    start_date='-1y',
    end_date='now'
)

  # Adicionando no Array
  data = {
        'Tipo do Modelo': model_type,
        'Tempo de Execução': execution_time,
        'Tipo de Prompt': prompt_type,
        'Categoria do Prompt': prompt_category,
        'Tokens Gastos': tokens_spent,
        'Custo de Requisição': request_cost,
        'Plano do Usuário': user_plan,
        'Data e Hora da Requisição': request_date
    }

  return data

# Função de Preenchimento do DataFrame
def populating_df(quant):

  data = []

  for _ in range(quant):
      data.append(generate_data())

  df = pd.DataFrame(data, columns=[
        'Tipo do Modelo',
        'Tempo de Execução',
        'Tipo de Prompt',
        'Categoria do Prompt',
        'Tokens Gastos',
        'Custo de Requisição',
        'Plano do Usuário',
        'Data e Hora da Requisição'
    ])

  # Alterando o tipo das colunas para melhor análise
  colunas_categoria = [
    'Tipo do Modelo',
    'Tipo de Prompt',
    'Categoria do Prompt',
    'Plano do Usuário'
  ]
  df[colunas_categoria] = df[colunas_categoria].astype('category')

  return df