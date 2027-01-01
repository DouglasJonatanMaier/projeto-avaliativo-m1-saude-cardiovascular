
from pipeline_limpeza.leitor import LeitorDados
from pipeline_limpeza.inspecao import InspecaoDados
from pipeline_limpeza.limpeza import LimpezaDados, PreencherDados
from pipeline_limpeza.divisao import DivisaoDados
from pipeline_limpeza.exportacao import ValidacaoDados, ExportacaoDados
import logging
import os

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%d/%m/%Y %H:%M:%S",
    encoding="utf-8",
    filemode="a",
    force=True
)
class PipelineLimpeza:
    """Coordena as etapas da pipeline de dados."""

    def __init__(self, caminho_arquivo):
        """
        Inicializa a pipeline.

        Parâmetro:
            caminho_arquivo: Caminho do dataset original.
        """
        logging.info("Inicio da execucao da pipeline")
        logging.info(f"Arquivo de entrada: {caminho_arquivo}")

        self.leitor = LeitorDados(caminho_arquivo)
    
    def executar(self):
        """Coordena todas as etapas do processamento dos dados."""
        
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

        logging.info("Leitura dos dados concluida")
        logging.info(f"Dimensoes dos dados brutos: {dados.shape}")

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

        logging.info("Inspecao dos dados concluida")

    # Limpeza dos dados.
        limpeza = LimpezaDados(dados)
        dados_limpos = limpeza.executar_limpeza()

        logging.info("Limpeza inicial concluida")
        logging.info(f"Dimensoes dos dados limpos: {dados_limpos.shape}")
        logging.info(f"Registros removidos: {len(dados) - len(dados_limpos)}")
        
        bmi_extremos = (dados_limpos["BMI"] > 100).sum()
        if bmi_extremos > 0:
            logging.warning(f"Valores de BMI superiores a 100 mantidos: {bmi_extremos}")
        
        divisao = DivisaoDados(dados_limpos)
        treino, teste = divisao.executar_divisao()

        logging.info("Divisao estratificada concluida")

        logging.info(f"Dimensoes do treino: {treino.shape}")
        logging.info(f"Dimensoes do teste: {teste.shape}")

        preenchimento = PreencherDados(treino, teste)
        treino_limpo, teste_limpo = preenchimento.executar_preenchimento()

        total_ausentes = treino.isnull().sum().sum() + teste.isnull().sum().sum()

        logging.info(f"Valores ausentes antes do preenchimento: {total_ausentes}")

        preencher = PreencherDados(treino, teste)
        treino_limpo, teste_limpo = preencher.executar_preenchimento()

        logging.info("Preenchimento dos valores ausentes concluido")

        logging.info(
            f"Ausentes no treino: {treino_limpo.isnull().sum().sum()}"
        )

        logging.info(
            f"Ausentes no teste: {teste_limpo.isnull().sum().sum()}"
        )
        
    # Validação e exportação dos dados.
        validacao = ValidacaoDados(treino_limpo, teste_limpo)
        validacao.executar_validacao()

        logging.info("Validacao final concluida com sucesso")

        exportacao = ExportacaoDados(treino_limpo, teste_limpo)
        exportacao.executar_exportacao()

        logging.info("Exportacao dos arquivos CSV concluida")

        logging.info("Arquivo gerado: dados/processados/treino_limpo.csv")
        logging.info("Arquivo gerado: dados/processados/teste_limpo.csv")

        logging.info("Execucao da pipeline finalizada com sucesso")



if __name__ == "__main__":

    caminho_arquivo = "dados/brutos/Dataset_indicadores_cardiovasculares.csv"
    try:

        pipeline = PipelineLimpeza(caminho_arquivo)

        pipeline.executar()

    except Exception:

        logging.exception("Erro durante a execucao da pipeline")

        raise