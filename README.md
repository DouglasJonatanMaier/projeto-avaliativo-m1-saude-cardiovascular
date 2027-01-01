# Projeto Avaliativo M1 — Saúde Cardiovascular

## 1. Objetivo do projeto

Este projeto foi desenvolvido como atividade avaliativa do Módulo 1 do curso de Desenvolvimento de IA para Análise Preditiva — Turma 05.

O objetivo é desenvolver uma pipeline de processamento de dados orientada a objetos, realizando a leitura, inspeção, limpeza, divisão, validação e exportação de um dataset de indicadores de saúde cardiovascular.

O projeto busca preparar dados para futuras aplicações de análise preditiva e aprendizado de máquina, garantindo organização, qualidade e reprodutibilidade do processamento.

## 2. Dataset

O dataset utilizado contém informações relacionadas a indicadores de saúde cardiovascular, hábitos de vida e características dos participantes.

- Quantidade inicial de registros: 254.880.
- Quantidade inicial de colunas: 23.
- Variável-alvo: `HeartDiseaseorAttack`.

A variável-alvo indica a presença ou ausência de histórico de doença coronariana ou infarto.

## 3. Tecnologias utilizadas

- Python 3.12.10
- Pandas 2.2.3
- NumPy 2.1.3
- Matplotlib 3.9.2
- Scikit-learn 1.5.2
- Seaborn 0.13.2
- Visual Studio Code
- Git e GitHub

Também foram utilizadas as bibliotecas nativas `os` e `logging` do Python.

## 4. Estrutura do projeto

```text
projeto-avaliativo-m1-saude-cardiovascular/
├── dados/
│   ├── brutos/
│   │   └── Dataset_indicadores_cardiovasculares.csv
│   └── processados/
│       ├── treino_limpo.csv
│       └── teste_limpo.csv
├── pipeline_limpeza/
│   ├── __init__.py
│   ├── leitor.py
│   ├── inspecao.py
│   ├── limpeza.py
│   ├── divisao.py
│   └── exportacao.py
├── docs/
│   └── decisoes_limpeza.md
├── logs/
│   └── pipeline.log
├── saidas/
│   └── graficos/
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

Os arquivos de dados processados e os registros de execução são gerados automaticamente pela pipeline.

## 5. Instalação e configuração

### 5.1 Clonar o repositório

```bash
git clone https://github.com/DouglasJonatanMaier/projeto-avaliativo-m1-saude-cardiovascular.git
```

Acessar a pasta do projeto:

```bash
cd projeto-avaliativo-m1-saude-cardiovascular
```

### 5.2 Criar o ambiente virtual

```powershell
python -m venv .venv
```

### 5.3 Ativar o ambiente virtual no Windows

```powershell
.venv\Scripts\Activate.ps1
```

Caso exista uma restrição de execução no PowerShell, utilizar:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

### 5.4 Instalar as dependências

```powershell
pip install -r requirements.txt
```

## 6. Obtenção dos dados
A base de dados tem origem na pesquisa Behavioral Risk
Factor Surveillance System (BRFSS), de 2015, do CDC.

Fonte original:
https://www.cdc.gov/brfss/annual_data/annual_2015.html

A versão didática utilizada foi disponibilizada
pelo professor para a atividade avaliativa.

Link para obtenção da base didática:
https://drive.google.com/drive/folders/15bagiIt2SeZ_EyRaU-1euQY_719w97wc?usp=drive_link

Obter o dataset disponibilizado para a atividade avaliativa e inserir o arquivo na pasta `dados/brutos/`, mantendo o seguinte nome:

```text
Dataset_indicadores_cardiovasculares.csv
```

O arquivo bruto deve ser obtido separadamente, respeitando suas condições de utilização e compartilhamento.

## 7. Execução da pipeline

Com o ambiente virtual ativo e as dependências instaladas, executar o seguinte comando na pasta raiz do projeto:

```powershell
python main.py
```

A classe principal `PipelineLimpeza` é responsável por coordenar as etapas do processamento.

## 8. Etapas da pipeline

### 8.1 Leitura dos dados

Carregamento do dataset bruto utilizando a biblioteca pandas.

### 8.2 Inspeção e diagnóstico

Identificação das dimensões, tipos de dados, valores ausentes, registros duplicados, valores inválidos e distribuição das variáveis.

Também foram gerados gráficos exploratórios para auxiliar na compreensão dos dados.

### 8.3 Limpeza inicial

- Remoção de 1.200 registros duplicados.
- Remoção da coluna de identificação.
- Tratamento de valores inválidos nas variáveis HighBP, Age e BMI.
- Conversão dos valores inválidos identificados em valores ausentes para posterior preenchimento.

### 8.4 Divisão estratificada

Os dados foram divididos em:

- 80% para treinamento.
- 20% para teste.

Foi utilizada a variável HeartDiseaseorAttack como referência para a estratificação e o parâmetro `random_state=42` para garantir a reprodutibilidade da divisão.

### 8.5 Preenchimento dos valores ausentes

| Variável | Estratégia | Valor utilizado |
|---|---|---:|
| BMI | Mediana | 27 |
| MentHlth | Mediana | 0 |
| PhysHlth | Mediana | 0 |
| HighBP | Moda | 0 |
| Age | Moda | 9 |

As medidas estatísticas foram calculadas exclusivamente no conjunto de treinamento e aplicadas aos dois conjuntos, evitando o vazamento de dados nessa etapa.

### 8.6 Validação final

Foram realizadas verificações relacionadas às dimensões dos conjuntos, valores ausentes, valores permitidos, índices compartilhados e distribuição da variável-alvo.

### 8.7 Exportação

Os conjuntos processados foram exportados no formato CSV, sem a inclusão dos índices dos DataFrames.

### 8.8 Registro de execução

Foi implementado um sistema de logs utilizando a biblioteca logging, registrando as principais etapas da execução, seus resultados e possíveis exceções.

## 9. Resultados obtidos

### 9.1 Resultados gerais

| Indicador | Resultado |
|---|---:|
| Registros iniciais | 254.880 |
| Duplicatas removidas | 1.200 |
| Registros após a limpeza | 253.680 |
| Colunas após a limpeza | 22 |
| Valores ausentes tratados | 9.250 |
| Valores ausentes restantes | 0 |

### 9.2 Conjuntos processados

| Indicador | Treinamento | Teste |
|---|---:|---:|
| Registros | 202.944 | 50.736 |
| Colunas | 22 | 22 |
| Proporção | 80% | 20% |
| Valores ausentes | 0 | 0 |

### 9.3 Distribuição da variável-alvo

| Classe | Treinamento (%) | Teste (%) |
|---|---:|---:|
| 0 | 90,581638 | 90,580653 |
| 1 | 9,418362 | 9,419347 |

A diferença entre as proporções foi de aproximadamente 0,000985 ponto percentual, demonstrando a preservação da distribuição das classes.

## 10. Saídas geradas

| Arquivo ou diretório | Descrição |
|---|---|
| `dados/processados/treino_limpo.csv` | Conjunto de treinamento processado |
| `dados/processados/teste_limpo.csv` | Conjunto de teste processado |
| `logs/pipeline.log` | Histórico de execução da pipeline |
| `saidas/graficos/` | Gráficos exploratórios |
| `docs/decisoes_limpeza.md` | Documentação das decisões metodológicas |

Os arquivos CSV são sobrescritos a cada execução, enquanto o arquivo de log mantém o histórico das execuções anteriores.

## 11. Limitações do projeto

- A variável-alvo apresenta desbalanceamento entre as classes.
- O preenchimento pela mediana e pela moda pode reduzir a variabilidade dos dados.
- Para MentHlth e PhysHlth, a mediana e a moda apresentaram o mesmo valor, mantendo a limitação relacionada à concentração de zeros.
- Valores extremos de BMI superiores a 100 foram mantidos devido à ausência de evidências suficientes para sua exclusão.
- Registros com características idênticas, mas originalmente associados a identificadores distintos, foram mantidos.
- A validação por índices não garante a ausência de registros com características idênticas entre treinamento e teste.
- O projeto não contempla o treinamento de modelos preditivos nesta etapa.

## 12. Melhorias futuras

- Avaliar outras estratégias de preenchimento de valores ausentes.
- Investigar alternativas para o tratamento de valores extremos.
- Avaliar técnicas de tratamento do desbalanceamento das classes.
- Implementar testes automatizados.
- Tornar a validação das dimensões mais flexível para futuras versões do dataset.
- Desenvolver e avaliar modelos de aprendizado de máquina.

## 13. Documentação complementar

As justificativas, análises e decisões tomadas durante o desenvolvimento estão disponíveis no arquivo [decisoes_limpeza.md](docs/decisoes_limpeza.md).

## 14. Controle de versão

O desenvolvimento foi realizado utilizando Git e GitHub, com commits organizados por etapas, branches de funcionalidades e integração por meio de Pull Requests.

Foram utilizadas as branches main, develop e branches específicas para as funcionalidades implementadas.

## 15. Autor

**Douglas Jonatan Maier**

Desenvolvimento de IA para Análise Preditiva

Módulo 1 — Turma 05

Projeto avaliativo — 2026.

## 16. Uso de inteligência artificial

Durante o desenvolvimento do projeto, foi utilizado o ChatGPT como ferramenta de apoio para a compreensão dos conceitos, organização das etapas, elaboração e revisão do código, resolução de erros, utilização do Git e GitHub e elaboração da documentação.

As sugestões foram analisadas e testadas durante o desenvolvimento, considerando os conteúdos estudados no Módulo 1 e os requisitos da atividade avaliativa.