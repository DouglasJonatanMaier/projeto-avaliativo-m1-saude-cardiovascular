import numpy as np

class LimpezaDados:
    """ Responsável por realizar a limpeza dos dados. """

    def __init__(self, dados):
        """ Recebe o DataFrame e cria uma cópia de limpeza."""
        self.dados = dados.copy()

    def remover_duplicatas(self):
        """ Remove linhas duplicadas do DataFrame. """
        
        quantidade_antes = len(self.dados)
        
        self.dados = self.dados.drop_duplicates()
        
        quantidade_depois = len(self.dados)
        
        removidos = quantidade_antes - quantidade_depois

        print(f"\n--- Remoção de duplicatas ---")
        print("Registros antes:", quantidade_antes)
        print("Registros depois:", quantidade_depois)
        print("Registros removidos:", removidos)


    def tratar_categorias_invalidas(self):
        """Converte categorias inválidas em valores ausentes."""

        highbp_invalidos = (~self.dados["HighBP"].isin([0, 1]))

        age_invalidos = (~self.dados["Age"].isin(range(1, 14)))

        print("\n--- Tratamento de categorias inválidas ---")

        print("HighBP inválidos:", highbp_invalidos.sum())
        print("Age inválidos:", age_invalidos.sum())

        self.dados.loc[highbp_invalidos, "HighBP"] = np.nan

        self.dados.loc[age_invalidos, "Age"] = np.nan


    def tratar_bmi_invalido(self):
        """Converte valores de BMI menores ou iguais a zero em nulos."""

        invalidos = self.dados["BMI"] <= 0

        print("\n--- Tratamento do BMI ---")

        print("Valores inválidos:", invalidos.sum())

        self.dados.loc[invalidos, "BMI"] = np.nan

        extremos = self.dados["BMI"] > 100

        print("Valores extremos mantidos:", extremos.sum())


    def remover_identificador(self):
        """Verifica a unicidade e remove o identificador didático."""

        repetidos = self.dados["id_registro_didatico"].duplicated().sum()

        print("\n--- Verificação do identificador ---")

        print("Identificadores repetidos:", repetidos)

        if repetidos > 0:
            raise ValueError("Ainda existem identificadores repetidos.")

        self.dados = self.dados.drop(columns=["id_registro_didatico"])

        print("Coluna de identificação removida.")

    
    def apresentar_resultados(self):
        """Apresenta a situação dos dados após a limpeza inicial."""

        print("\n--- Resultados da limpeza inicial ---")

        print("Quantidade de linhas:", self.dados.shape[0])

        print("Quantidade de colunas:", self.dados.shape[1])

        print("\nValores ausentes por coluna:")
        print(self.dados.isnull().sum())

        print("\nDuplicatas após a remoção do identificador:")
        print(self.dados.duplicated().sum())


    def executar_limpeza(self):
        """Coordena os tratamentos iniciais e retorna o DataFrame limpo."""

        print("\nIniciando limpeza dos dados...")

        self.remover_duplicatas()

        self.tratar_categorias_invalidas()

        self.tratar_bmi_invalido()

        self.remover_identificador()

        self.apresentar_resultados()

        print("\nLimpeza inicial concluída!")

        return self.dados


        