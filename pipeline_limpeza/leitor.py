
import os
import pandas as pd


class LeitorDados:
    """Responsável pela leitura dos dados originais."""

    def __init__(self, caminho_arquivo):
        """
        Inicializa o leitor de dados.

        Parâmetro:
            caminho_arquivo: Caminho do arquivo CSV.
        """
        self.caminho_arquivo = caminho_arquivo

    def carregar_dados(self):
        """
        Realiza a leitura do arquivo CSV.

        Retorno:
            DataFrame contendo os dados originais.
        """
        if not os.path.isfile(self.caminho_arquivo):
            raise FileNotFoundError(
                f"Arquivo não encontrado: {self.caminho_arquivo}"
            )

        dados = pd.read_csv(self.caminho_arquivo)
        

        return dados
