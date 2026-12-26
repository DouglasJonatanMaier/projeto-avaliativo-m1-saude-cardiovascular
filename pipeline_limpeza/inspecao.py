
class InspecaoDados:
    """Responsável pela inspeção dos dados originais."""

    def __init__(self, dados):
        """
        Recebe e armazena o DataFrame para análise.
        """
        self.dados = dados

    def informacoes_gerais(self):
        """Apresenta as informações gerais do dataset."""

        print("\n--- Informações gerais ---")
        self.dados.info()

    def estatisticas_descritivas(self):
        """Apresenta as estatísticas das colunas numéricas."""

        print("\n--- Estatísticas descritivas ---")
        print(self.dados.describe())

    def valores_ausentes(self):
        """Identifica a quantidade de valores ausentes por coluna."""

        print("\n--- Valores ausentes ---")
        print(self.dados.isnull().sum())

    def registros_duplicados(self):
        """Identifica a quantidade de linhas duplicadas."""

        print("\n--- Registros duplicados ---")
        print(self.dados.duplicated().sum())

    def analisar_variavel_alvo(self):
        """Apresenta a frequência dos valores da variável alvo."""

        print("\n--- Variável alvo ---")
        print(self.dados["HeartDiseaseorAttack"].value_counts())

    
    def valores_distintos(self):
        """Apresenta os valores distintos das variáveis categóricas."""

        print("\n--- Valores distintos por coluna ---")

        colunas = [
            "HeartDiseaseorAttack", # Histórico de doença coronariana ou infarto
            "HighBP", # Pressão arterial alta
            "HighChol", # Colesterol alto
            "CholCheck", # Verificação de colesterol
            "Smoker", # Fumante
            "Stroke", # Acidente vascular cerebral
            "Diabetes", # Diabetes
            "PhysActivity", # Atividade física recente
            "Fruits", # Consumo diário de frutas
            "Veggies", # Consumo diário de vegetais
            "HvyAlcoholConsump", # Consumo pesado de álcool
            "AnyHealthcare", # Acesso a cuidados de saúde
            "NoDocbcCost", # Falta de acesso a cuidados de saúde por custo
            "GenHlth", # Saúde geral
            "DiffWalk", # Dificuldade para caminhar
            "Sex", # Sexo
            "Age", # Idade
            "Education", # Educação
            "Income" # Renda
        ]

        for coluna in colunas:
            print(coluna)
            print(self.dados[coluna].unique())

    def valores_invalidos(self):
        """Identifica a quantidade de valores categóricos inválidos."""

        print("\n--- Valores inválidos ---")

        print("HighBP:")
        print(self.dados["HighBP"].value_counts())

        print("\nAge:")
        print(self.dados["Age"].value_counts())

    def limites_numericos(self):
        """Apresenta os valores mínimos e máximos das colunas."""

        print("\n--- Limites numéricos ---")

        colunas = ["BMI", "MentHlth", "PhysHlth"]

        for coluna in colunas:
            print("\n", coluna)
            print("Mínimo:", self.dados[coluna].min())
            print("Máximo:", self.dados[coluna].max())

    def analisar_identificadores(self):
        """Verifica a repetição dos identificadores dos registros."""

        print("\n--- Identificadores repetidos ---")

        print(self.dados["id_registro_didatico"].duplicated().sum())

    def analisar_bmi(self):
        """Investiga valores inválidos e extremos de IMC."""

        print("\n--- Análise do BMI ---")

        print("Valores negativos ou iguais a zero:")
        print((self.dados["BMI"] <= 0).sum())

        print("\nValores acima de 100:")
        print((self.dados["BMI"] > 100).sum())

        print("\nDez menores valores:")
        print(self.dados["BMI"].nsmallest(10))

        print("\nDez maiores valores:")
        print(self.dados["BMI"].nlargest(10))

        print("\nMediana do BMI:")
        print(self.dados["BMI"].median())



