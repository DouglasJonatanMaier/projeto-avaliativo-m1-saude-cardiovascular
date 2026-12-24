
from pipeline_limpeza.leitor import LeitorDados


class PipelineLimpeza:
    """Coordena as etapas da pipeline de dados."""

    def __init__(self, caminho_arquivo):
        """
        Inicializa a pipeline.

        Parâmetro:
            caminho_arquivo: Caminho do dataset original.
        """
        self.leitor = LeitorDados(caminho_arquivo)

    def executar(self):
        """Executa a etapa inicial de leitura dos dados."""

        print("Iniciando pipeline de saúde cardiovascular...")

        dados = self.leitor.carregar_dados()

        print("\nDados carregados com sucesso!")

        print(f"Quantidade de linhas: {dados.shape[0]}")
        print(f"Quantidade de colunas: {dados.shape[1]}")

        print("\nPrimeiras cinco linhas:")
        print(dados.head())

        print("\nColunas do dataset:")
        print(dados.columns.tolist())


if __name__ == "__main__":

    caminho_arquivo = "dados/brutos/Dataset_indicadores_cardiovasculares.csv"

    pipeline = PipelineLimpeza(caminho_arquivo)
    pipeline.executar()
