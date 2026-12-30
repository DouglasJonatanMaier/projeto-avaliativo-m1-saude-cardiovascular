
from sklearn.model_selection import train_test_split

class DivisaoDados:
    """Responsável pela divisão dos dados em treino e teste."""

    def __init__(self, dados):
        """Recebe o DataFrame após a limpeza inicial."""

        self.dados = dados

    def dividir_dados(self):
        """Divide os dados e retorna os conjuntos de treino e teste."""

        treino, teste = train_test_split(
            self.dados,
            test_size=0.20,
            random_state=42,
            stratify=self.dados["HeartDiseaseorAttack"]
        )

        return treino, teste

    def apresentar_resultados(self, treino, teste):
        """Recebe os conjuntos e apresenta suas dimensões e proporções."""

        print("\n--- Divisão dos dados ---")
        print("Total de registros:", len(self.dados))

        print("\nConjunto de treinamento:")
        print("Linhas:", treino.shape[0])
        print("Colunas:", treino.shape[1])

        print("\nConjunto de teste:")
        print("Linhas:", teste.shape[0])
        print("Colunas:", teste.shape[1])

        print("\nDistribuição da variável alvo no treino:")
        print(
            treino["HeartDiseaseorAttack"]
            .value_counts(normalize=True) * 100
        )

        print("\nDistribuição da variável alvo no teste:")
        print(
            teste["HeartDiseaseorAttack"]
            .value_counts(normalize=True) * 100
        )

    def executar_divisao(self):
        """Coordena a divisão e retorna os conjuntos gerados."""

        print("\nIniciando divisão dos dados...")

        treino, teste = self.dividir_dados()

        self.apresentar_resultados(treino, teste)

        print("\nDivisão dos dados concluída!")

        return treino, teste
