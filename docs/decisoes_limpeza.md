# Decisões de limpeza dos dados

## 1. Objetivo

Este documento apresenta os problemas identificados durante a análise exploratória do dataset de saúde cardiovascular, bem como as estratégias propostas para o tratamento dos dados e suas justificativas.

## 2. Características do dataset original

- Quantidade de registros: 254.880.
- Quantidade de colunas: 23.
- Variável alvo: HeartDiseaseorAttack.
- Fonte de referência para interpretação: dicionário de dados fornecido na atividade.

## 3. Valores ausentes

Durante a inspeção, foram identificados 8.038 valores ausentes, distribuídos em três colunas:

| Coluna | Quantidade | Percentual |
|---|---:|---:|
| BMI | 5.025 | 1,97% |
| MentHlth | 804 | 0,32% |
| PhysHlth | 2.209 | 0,87% |

**Decisão proposta:** preencher os valores ausentes utilizando a mediana de cada coluna, calculada exclusivamente no conjunto de treinamento.

**Justificativa:** preservar os registros e reduzir a influência dos valores extremos sobre o preenchimento.

## 4. Registros duplicados

Foram identificadas 1.200 duplicatas completas excedentes, representando aproximadamente 0,47% dos registros originais.

**Decisão:** remover as duplicatas completas, mantendo a primeira ocorrência.

**Justificativa:** evitar a redundância de informações e reduzir o risco de registros idênticos aparecerem nos conjuntos de treino e teste.

## 5. Valores categóricos inválidos

### 5.1 HighBP

A coluna representa o relato de pressão arterial alta, sendo permitidos os valores 0 e 1.

Foram identificadas 652 ocorrências do valor inválido 9.

**Decisão proposta:** transformar os valores inválidos em valores ausentes e realizar o preenchimento pela moda do conjunto de treinamento.

**Justificativa:** manter os valores dentro das categorias previstas pelo dicionário de dados.

### 5.2 Age

A coluna representa faixas etárias codificadas de 1 a 13.

Foram identificadas 402 ocorrências do valor inválido 99.

**Decisão proposta:** transformar os valores inválidos em valores ausentes e realizar o preenchimento pela moda do conjunto de treinamento.

**Justificativa:** o valor 99 não pertence às categorias previstas pelo dicionário de dados. A coluna não representa idade em anos.

## 6. Valores inválidos e extremos de BMI

A análise do índice de massa corporal apresentou os seguintes resultados:

- Valor mínimo: -5.
- Valor máximo: 160.
- Mediana original: 27.
- Valores menores ou iguais a zero: 201.
- Valores superiores a 100: 505.

**Decisão:** transformar os valores menores ou iguais a zero em valores ausentes, pois são incompatíveis com a definição do IMC.

Os valores superiores a 100 serão considerados suspeitos e investigados antes da definição do tratamento definitivo.

**Justificativa:** nem todo valor extremo representa um erro. O dicionário de dados não estabelece um limite superior para o BMI.

## 7. Identificador didático

A coluna id_registro_didatico apresentou 1.200 identificadores repetidos.

**Decisão proposta:** verificar a unicidade dos identificadores após a remoção das duplicatas e retirar essa coluna dos dados destinados à análise preditiva.

**Justificativa:** o identificador não representa diretamente uma característica de saúde e pode introduzir relações artificiais na modelagem.

## 8. Desbalanceamento da variável alvo

| Classe | Quantidade | Percentual |
|---|---:|---:|
| 0 — Não | 230.861 | 90,57% |
| 1 — Sim | 24.019 | 9,43% |

**Decisão:** utilizar divisão estratificada dos dados, com 80% para treinamento e 20% para teste.

**Justificativa:** preservar aproximadamente a proporção das classes nos dois conjuntos.

## 9. Prevenção de vazamento de dados

A remoção de duplicatas e a identificação de valores inválidos com base no dicionário serão realizadas antes da divisão dos dados.

As estatísticas utilizadas para preenchimento, como mediana e moda, serão calculadas somente no conjunto de treinamento e aplicadas aos conjuntos de treino e teste.

Essa estratégia busca evitar que informações do conjunto de teste influenciem o processamento dos dados de treinamento.

## 10. Visualização exploratória

Foram desenvolvidos quatro gráficos utilizando a biblioteca Matplotlib:

- Distribuição da variável alvo.
- Quantidade de valores ausentes por coluna.
- Histograma do BMI.
- Boxplot do BMI.

Os gráficos foram armazenados no diretório saidas/graficos e representam os dados antes da limpeza.

## 11. Validação após a limpeza

Após a implementação dos tratamentos, serão verificadas:

- Quantidade final de registros e colunas.
- Ausência de valores nulos.
- Ausência de duplicatas completas.
- Validade das categorias.
- Tratamento dos valores inválidos de BMI.
- Distribuição da variável alvo.
- Proporção dos conjuntos de treinamento e teste.

## 12. Considerações finais

As decisões foram fundamentadas na análise exploratória e no dicionário de dados fornecido na atividade.

As estratégias propostas serão implementadas na pipeline orientada a objetos e avaliadas após sua execução. Os resultados finais serão registrados posteriormente neste documento.

## 13. Resultados da limpeza inicial

Após a implementação da classe LimpezaDados, foram obtidos os seguintes resultados:

| Indicador | Antes | Depois |
|---|---:|---:|
| Quantidade de registros | 254.880 | 253.680 |
| Quantidade de colunas | 23 | 22 |
| Identificadores repetidos | 1.200 | 0 |
| Valores ausentes | 8.038 | 9.250 |
| Valores de BMI superiores a 100 | 505 | 500 |

### 13.1 Valores ausentes após a limpeza inicial

| Coluna | Quantidade |
|---|---:|
| BMI | 5.200 |
| MentHlth | 800 |
| PhysHlth | 2.200 |
| HighBP | 650 |
| Age | 400 |
| Total | 9.250 |

O aumento da quantidade de valores ausentes ocorreu devido à conversão dos valores inválidos em NaN.

O preenchimento será realizado após a divisão dos dados, utilizando exclusivamente as estatísticas calculadas no conjunto de treinamento.

### 13.2 Registros com características idênticas

Após a remoção do identificador didático e o tratamento dos valores inválidos, foram identificadas 22.834 ocorrências excedentes de linhas com características idênticas.

Optou-se por preservar esses registros, pois indivíduos diferentes podem apresentar as mesmas características categóricas e indicadores de saúde.

A exclusão desses registros sem evidências de duplicação real poderia alterar a representatividade do dataset.

### 13.3 Valores extremos de BMI

Após a remoção das duplicatas, permaneceram 500 registros com BMI superior a 100.

Optou-se por preservar esses valores nesta versão da pipeline, pois o dicionário de dados não estabelece um limite superior para essa variável.

Esses valores serão considerados uma limitação da qualidade dos dados e poderão ser investigados em melhorias futuras.

### 13.4 Conclusão da limpeza inicial

A limpeza inicial foi concluída com a remoção das duplicatas completas, conversão de valores inválidos em valores ausentes e retirada do identificador didático.

A próxima etapa consiste na divisão estratificada dos dados em treinamento e teste, seguida pelo preenchimento dos valores ausentes, evitando o vazamento de dados.

## 14. Divisão estratificada dos dados

Após a limpeza inicial, o dataset apresentou 253.680 registros e 22 colunas.

A divisão dos dados foi implementada na classe DivisaoDados, utilizando a função train_test_split da biblioteca Scikit-learn.

### 14.1 Parâmetros utilizados

- test_size=0.20: destina 20% dos registros ao conjunto de teste.
- random_state=42: garante a reprodutibilidade da divisão nas mesmas condições de execução.
- stratify: utiliza a variável alvo HeartDiseaseorAttack para preservar a proporção das classes.

### 14.2 Resultados da divisão

| Conjunto | Registros | Colunas | Percentual |
|---|---:|---:|---:|
| Treinamento | 202.944 | 22 | 80% |
| Teste | 50.736 | 22 | 20% |
| Total | 253.680 | 22 | 100% |

Nenhum registro foi perdido durante a divisão.

### 14.3 Distribuição da variável alvo

| Classe | Treinamento | Teste |
|---|---:|---:|
| 0 — Não | 90,581638% | 90,580653% |
| 1 — Sim | 9,418362% | 9,419347% |

A divisão estratificada preservou aproximadamente a mesma proporção das classes nos conjuntos de treinamento e teste.

### 14.4 Justificativa metodológica

A estratificação foi utilizada devido ao desbalanceamento da variável alvo, evitando diferenças relevantes na distribuição das classes entre os conjuntos.

A divisão foi realizada antes do preenchimento dos valores ausentes, com o objetivo de evitar o vazamento de dados decorrente do cálculo das estatísticas de preenchimento.

Os registros com identificadores originalmente distintos e características idênticas foram preservados. A possível similaridade entre registros de treinamento e teste permanece como uma limitação metodológica.

### 14.5 Próxima etapa

Calcular a mediana das colunas numéricas e a moda das colunas categóricas exclusivamente no conjunto de treinamento.

Os valores calculados serão utilizados para preencher os dados ausentes nos conjuntos de treinamento e teste.

## 15. Preenchimento dos valores ausentes

### 15.1 Revisão da estratégia de preenchimento

Inicialmente, foi testado o preenchimento dos valores ausentes das variáveis MentHlth e PhysHlth utilizando a moda.

Devido à preocupação com o aumento da concentração de valores iguais a zero, optou-se por testar também a mediana.

Após a comparação das duas medidas estatísticas no conjunto de treinamento, verificou-se que ambas apresentaram o valor zero para as duas variáveis.

Apesar de os resultados serem iguais, decidiu-se manter a mediana por se tratar de uma medida de tendência central adequada para variáveis numéricas e menos sensível a valores extremos.

### 15.2 Estratégias adotadas e resultados

| Variável | Estratégia | Valor utilizado |
|---|---|---:|
| BMI | Mediana | 27 |
| MentHlth | Mediana | 0 |
| PhysHlth | Mediana | 0 |
| HighBP | Moda | 0 |
| Age | Moda | 9 |

As medidas estatísticas foram calculadas exclusivamente no conjunto de treinamento e aplicadas aos dois conjuntos, evitando o vazamento de dados nessa etapa.

### 15.3 Resultados do preenchimento

| Conjunto | Ausentes antes | Ausentes depois |
|---|---:|---:|
| Treinamento | 7368 | 0 |
| Teste | 1882 | 0 |
| Total | 9250 | 0 |

Todos os valores ausentes foram preenchidos com sucesso.

### 15.4 Limitações da estratégia

Embora a mediana tenha sido escolhida para MentHlth e PhysHlth, verificou-se que sua utilização produz o mesmo resultado que a moda nessas variáveis.

Portanto, permanece a limitação relacionada ao aumento da concentração de valores iguais a zero e à possível redução da variabilidade dos dados.

Como melhoria futura, poderão ser avaliadas outras técnicas de preenchimento que considerem as relações entre as variáveis do dataset.

## 16. Validação final dos dados

Após as etapas de limpeza, divisão estratificada e preenchimento dos valores ausentes, foi implementada uma classe responsável pela validação final dos dados, localizada no arquivo `exportacao.py`.

### 16.1 Resultados da validação

| Verificação | Resultado |
|---|---|
| Registros de treinamento | 202944 |
| Registros de teste | 50736 |
| Total de registros | 253680 |
| Colunas por conjunto | 22 |
| Valores ausentes | 0 |
| Valores inválidos conforme as regras verificadas | 0 |
| Índices compartilhados | 0 |

### 16.2 Validação da distribuição da variável-alvo

| Classe | Treinamento (%) | Teste (%) |
|---|---:|---:|
| 0 | 90,581638 | 90,580653 |
| 1 | 9,418362 | 9,419347 |

A diferença entre as proporções foi de aproximadamente 0,000985 ponto percentual, permanecendo abaixo da tolerância estabelecida de 0,1 ponto percentual.

### 16.3 Conclusão e limitações

Todas as verificações implementadas foram concluídas com sucesso, permitindo prosseguir para a etapa de exportação dos dados processados.

A ausência de índices compartilhados confirma a separação dos registros pelos índices originais, mas não garante a ausência de registros com características idênticas entre os conjuntos.

Foram mantidas as decisões metodológicas estabelecidas nas etapas anteriores de limpeza.

### 17.3 Validação dos arquivos exportados

Após a exportação, os arquivos CSV foram novamente carregados utilizando o método `read_csv()` da biblioteca pandas.

A verificação confirmou que as dimensões dos conjuntos de treinamento e teste foram preservadas e que nenhum valor ausente foi encontrado.

Os resultados obtidos foram:

- Treinamento: 202.944 registros e 22 colunas.
- Teste: 50.736 registros e 22 colunas.
- Total de registros: 253.680.
- Valores ausentes: 0.

Dessa forma, foi confirmada a leitura correta dos arquivos exportados e a preservação das dimensões esperadas.

## 18. Registro de execução da pipeline (logs)

Foi implementado um sistema de logs utilizando a biblioteca nativa `logging` do Python, com o objetivo de acompanhar a execução da pipeline e facilitar a identificação de possíveis erros.

Os registros são armazenados no arquivo `logs/pipeline.log`, contendo a data, o horário, o nível de registro e a descrição de cada etapa.

### 18.1 Informações registradas

- Início e término da execução.
- Conclusão das etapas de leitura, inspeção e limpeza.
- Dimensões dos dados processados.
- Divisão dos conjuntos de treinamento e teste.
- Quantidade de valores ausentes após o preenchimento.
- Conclusão da validação final.
- Exportação dos arquivos CSV.

### 18.2 Decisões de implementação

Foi utilizado o nível INFO para registrar os principais acontecimentos da pipeline.

O arquivo foi configurado no modo de adição (`filemode="a"`), permitindo manter o histórico das execuções anteriores.

A implementação também prevê o registro de possíveis exceções durante a execução.

### 18.3 Resultados

A execução da pipeline foi concluída com sucesso, confirmando a criação do arquivo de log e o registro das principais etapas do processamento.