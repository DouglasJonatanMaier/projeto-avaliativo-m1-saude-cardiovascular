import os

class ValidacaoDados:
    """Responsável pela validação final dos dados processados."""

    def __init__(self, treino, teste):
        """Recebe os conjuntos de treinamento e teste."""

        self.treino = treino
        self.teste = teste

    def validar_dimensoes(self):
        """Verifica as dimensões dos conjuntos de dados."""

        print("\n--- Validação das dimensões ---")

        print("Dimensões do treino:", self.treino.shape)

        print("Dimensões do teste:", self.teste.shape)

        total = len(self.treino) + len(self.teste)

        print("Total de registros:", total)

        if self.treino.shape != (202944, 22):
            raise ValueError("Dimensões do treino incorretas.")

        if self.teste.shape != (50736, 22):
            raise ValueError("Dimensões do teste incorretas.")

        print("Dimensões validadas com sucesso!")

    def validar_ausentes(self):
        """Verifica se existem valores ausentes nos conjuntos."""

        print("\n--- Validação dos valores ausentes ---")

        ausentes_treino = self.treino.isnull().sum().sum()

        ausentes_teste = self.teste.isnull().sum().sum()

        print("Ausentes no treino:", ausentes_treino)

        print("Ausentes no teste:", ausentes_teste)

        if ausentes_treino > 0 or ausentes_teste > 0:
            raise ValueError("Existem valores ausentes.")

        print("Valores ausentes validados com sucesso!")
    
    def validar_valores(self):
        """Verifica os valores das variáveis tratadas na limpeza."""

        print("\n--- Validação dos valores permitidos ---")

        for dados in [self.treino, self.teste]:

            if not dados["HighBP"].isin([0, 1]).all():
                raise ValueError("HighBP possui valores inválidos.")

            if not dados["Age"].isin(range(1, 14)).all():
                raise ValueError("Age possui valores inválidos.")

            if (dados["BMI"] <= 0).any():
                raise ValueError("BMI possui valores inválidos.")

            if not dados["MentHlth"].isin(range(31)).all():
                raise ValueError("MentHlth possui valores inválidos.")

            if not dados["PhysHlth"].isin(range(31)).all():
                raise ValueError("PhysHlth possui valores inválidos.")

            if not dados["HeartDiseaseorAttack"].isin([0, 1]).all():
                raise ValueError("Variável-alvo possui valores inválidos.")

        print("Valores verificados com sucesso!")

    def validar_separacao(self):
        """Verifica se existem índices compartilhados."""

        print("\n--- Validação da separação dos dados ---")

        indices_comuns = self.treino.index.intersection(
            self.teste.index
        )

        print("Índices compartilhados:", len(indices_comuns))

        if len(indices_comuns) > 0:
            raise ValueError("Existem índices compartilhados.")

        print("Separação dos conjuntos validada!")

    def validar_distribuicao(self):
        """Compara as proporções da variável-alvo."""

        print("\n--- Validação da variável-alvo ---")

        proporcao_treino = self.treino[
            "HeartDiseaseorAttack"
        ].value_counts(normalize=True).sort_index() * 100

        proporcao_teste = self.teste[
            "HeartDiseaseorAttack"
        ].value_counts(normalize=True).sort_index() * 100

        print("\nDistribuição no treino (%):")
        print(proporcao_treino)

        print("\nDistribuição no teste (%):")
        print(proporcao_teste)

        diferenca = (proporcao_treino - proporcao_teste).abs()

        print("\nDiferença em pontos percentuais:")
        print(diferenca)

        if diferenca.isnull().any() or (diferenca > 0.1).any():
            raise ValueError("Distribuição da variável-alvo incorreta.")

        print("Distribuição validada com sucesso!")

    def executar_validacao(self):
        """Coordena as etapas de validação dos dados."""

        print("\nIniciando validação final dos dados...")

        self.validar_dimensoes()

        self.validar_ausentes()

        self.validar_valores()

        self.validar_separacao()

        self.validar_distribuicao()

        print("\nValidação final concluída com sucesso!")


class ExportacaoDados:
    """Responsável pela exportação dos dados processados."""

    def __init__(self, treino, teste):
        """Recebe os conjuntos de treinamento e teste."""

        self.treino = treino
        self.teste = teste

        self.pasta_destino = "dados/processados"

    def criar_pasta(self):
        """Garante a existência da pasta de destino."""

        os.makedirs(self.pasta_destino, exist_ok=True)

    def exportar_treino(self):
        """Exporta o conjunto de treinamento."""

        caminho = self.pasta_destino + "/treino_limpo.csv"

        self.treino.to_csv(caminho, index=False)

        print("Treino exportado:", caminho)

    def exportar_teste(self):
        """Exporta o conjunto de teste."""

        caminho = self.pasta_destino + "/teste_limpo.csv"

        self.teste.to_csv(caminho, index=False)

        print("Teste exportado:", caminho)

    def executar_exportacao(self):
        """Coordena a exportação dos dados processados."""

        print("\n--- Exportação dos dados ---")

        self.criar_pasta()

        self.exportar_treino()

        self.exportar_teste()

        print("\nExportação concluída com sucesso!")
