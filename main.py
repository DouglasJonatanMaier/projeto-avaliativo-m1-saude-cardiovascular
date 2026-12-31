
from pipeline_limpeza.leitor import LeitorDados
from pipeline_limpeza.inspecao import InspecaoDados
from pipeline_limpeza.limpeza import LimpezaDados, PreencherDados
from pipeline_limpeza.divisao import DivisaoDados
from pipeline_limpeza.exportacao import ValidacaoDados, ExportacaoDados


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
        """Executa a etapa inicial de leitura e inspeção dos dados."""

        print("Iniciando pipeline de saúde cardiovascular...")
    # leitura dos dados.
        dados = self.leitor.carregar_dados()

        print("\nDados carregados com sucesso!")

        print(f"Quantidade de linhas: {dados.shape[0]}")
        print(f"Quantidade de colunas: {dados.shape[1]}")

        print("\nPrimeiras cinco linhas:")
        print(dados.head())

        print("\nColunas do dataset:")
        print(dados.columns.tolist())
    
    # Inspeção dos dados.
        inspecao = InspecaoDados(dados)

        inspecao.informacoes_gerais()
        inspecao.estatisticas_descritivas()
        inspecao.valores_ausentes()
        inspecao.registros_duplicados()
        inspecao.analisar_variavel_alvo()
        inspecao.valores_distintos()
        inspecao.valores_invalidos()
        inspecao.limites_numericos()
        inspecao.analisar_identificadores()
        inspecao.analisar_bmi()
        inspecao.gerar_graficos()
        print("\nInspeção dos dados concluída!")

    # Limpeza dos dados.
        limpeza = LimpezaDados(dados)
        dados_limpos = limpeza.executar_limpeza()
        divisao = DivisaoDados(dados_limpos)
        treino, teste = divisao.executar_divisao()
        preencher = PreencherDados(treino, teste)
        treino_limpo, teste_limpo = preencher.executar_preenchimento()
        preenchimento = PreencherDados(treino, teste)
        treino_limpo, teste_limpo = preenchimento.executar_preenchimento()
        
    # Validação e exportação dos dados.
        validacao = ValidacaoDados(treino_limpo, teste_limpo)
        validacao.executar_validacao()
        exportacao = ExportacaoDados(treino_limpo, teste_limpo)
        exportacao.executar_exportacao()


if __name__ == "__main__":

    caminho_arquivo = "dados/brutos/Dataset_indicadores_cardiovasculares.csv"

    pipeline = PipelineLimpeza(caminho_arquivo)
    pipeline.executar()
