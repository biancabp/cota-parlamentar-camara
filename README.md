# Análise Integrada dos Gastos da Cota Parlamentar dos Deputados Federais (CEAP)

Trabalho da disciplina IMD1152 - Coleta e Raspagem de Dados (UFRN), 3ª unidade, professora Francimaria Nascimento.

Equipe:

- Bianca Bezerra Pires
- Alan de Castro Oliveira
- Bruna Caroliny Custódio da Silva
- Dimitri Amaral de Lima
- George Antonio dos Santos Bezerra

## Problema

Os deputados federais recebem a Cota para Exercício da Atividade Parlamentar (CEAP) para custear despesas ligadas ao mandato, mas esses gastos ficam espalhados em fontes diferentes (arquivos CSV, API e páginas de perfil) e não é simples comparar entre partidos, estados e tipos de despesa. A pergunta central deste projeto é: **como os deputados gastam a cota parlamentar, por tipo de despesa, partido, estado e mês?**

Meta: reunir mais de 100 mil registros de despesas, combinando três métodos de coleta (CSV, API e web scraping).

## Fontes de dados

| Método | Fonte | Endereço | O que traz |
| --- | --- | --- | --- |
| CSV | Arquivos anuais da cota parlamentar (Câmara dos Deputados) | https://www.camara.leg.br/cotas/Ano-2025.csv.zip | Uma linha por despesa (deputado, fornecedor, tipo de despesa, valor, data) |
| API | API de Dados Abertos da Câmara dos Deputados | https://dadosabertos.camara.leg.br/api/v2/deputados | Id, nome, partido e UF de cada deputado; retorno em JSON com paginação |
| Web scraping | Página de perfil do deputado | https://www.camara.leg.br/deputados/{id} | Presença em plenário, verba de gabinete, salário |

## Divisão de tarefas

| Integrante | Parte | Notebook | Entrega | Prazo |
| --- | --- | --- | --- | --- |
| Bruna | Coleta das despesas (CSV) | `01_coleta_despesas.ipynb` | `despesas_limpas.csv` | 26/11 |
| George | Deputados e partidos (API) | `02_deputados_api.ipynb` | `deputados_api.csv` | 26/11 |
| Bianca | Tratamento das despesas (categorias, CPF, outliers IQR, encoding) | `03_tratamento_despesas.ipynb` | `despesas_tratadas.csv` | 27/11 |
| Alan | Web scraping dos perfis | `04_perfis_scraping.ipynb` | `perfis_scraping.csv` | 27/11 |
| Dimitri | Integração, validação e gráficos | `06_integracao_analise_v2.ipynb` | `dataset_final_v2.csv` | 28/11 |

## Integração

As três fontes se ligam pelo id do deputado: no CSV da cota, a coluna `ideCadastro` (confirmado na documentação da CEAP — não usar `nuDeputadoId`); na API e no scraping, o campo `id`. O fluxo é: API + web scraping ligados pelo id do deputado, depois despesas agregadas por deputado, unindo tudo com `pd.merge`.

## Cronograma

| Data | Atividade |
| --- | --- |
| 25/11 | Troca de tema e teste das fontes |
| 26/11 | Coleta e limpeza individuais no GitHub e reunião com a professora |
| 27/11 e 28/11 | Integração, gráficos e slides |
| 29/11 | Revisão e ensaio |
| 30/11 | Entrega no SIGAA |
| A partir de 01/12 | Apresentação |

## Sobre os dados brutos

Os arquivos CSV descompactados da cota parlamentar podem passar de 100 MB, limite de arquivo do GitHub. Por isso, `dados/brutos/*.csv` está no `.gitignore`: o dado bruto é guardado localmente como o `.zip` baixado direto do portal da Câmara, e não é versionado no repositório.
