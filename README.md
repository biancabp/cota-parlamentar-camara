# Análise Integrada dos Gastos da Cota Parlamentar dos Deputados Federais (CEAP)

Trabalho da disciplina IMD1152 - Coleta e Raspagem de Dados (UFRN), 3ª unidade, professora Francimaria Nascimento.

Equipe:

- Pessoa 1: Bruna Caroliny Custódio da Silva
- Pessoa 2: Alan de Castro Oliveira
- Pessoa 3: Bianca Bezerra Pires
- Pessoa 4: Dimitri Amaral de Lima
- Pessoa 5: George Antonio dos Santos Bezerra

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
| Bruna (Pessoa 1) | Coleta das despesas (CSV) | `01_despesas_csv.ipynb` | `despesas_limpas.csv` | 26/11 |
| Alan (Pessoa 2) | Deputados e partidos (API) | `02_deputados_api.ipynb` | `deputados_api.csv` | 26/11 |
| Bianca (Pessoa 3) | Tratamento das despesas (categorias, CPF, outliers IQR, encoding) | `03_tratamento_despesas.ipynb` | `despesas_tratadas.csv` | 27/11 |
| Dimitri (Pessoa 4) | Web scraping dos perfis | `04_perfis_scraping.ipynb` | `perfis_scraping.csv` | 27/11 |
| George (Pessoa 5) | Integração, validação e gráficos | `05_integracao_analise.ipynb` | `dataset_final.csv` | 28/11 |

## Integração

As três fontes se ligam pelo id do deputado: no CSV da cota, provavelmente a coluna `ideCadastro`; na API e no scraping, o id do deputado. O fluxo é: API + web scraping ligados pelo id do deputado, depois despesas agregadas por deputado, unindo tudo com `pd.merge`.

## Cronograma

| Data | Atividade |
| --- | --- |
| 25/11 | Troca de tema e teste das fontes |
| 26/11 | Coleta e limpeza individuais no GitHub e reunião com a professora |
| 27/11 e 28/11 | Integração, gráficos e slides |
| 29/11 | Revisão e ensaio |
| 30/11 | Entrega no SIGAA |
| A partir de 01/12 | Apresentação |

## Status

- [ ] Bruna (Pessoa 1): coleta
- [ ] Bruna (Pessoa 1): limpeza
- [ ] Bruna (Pessoa 1): CSV no repositório
- [ ] Bruna (Pessoa 1): linha no relatório

- [ ] Alan (Pessoa 2): coleta
- [ ] Alan (Pessoa 2): limpeza
- [ ] Alan (Pessoa 2): CSV no repositório
- [ ] Alan (Pessoa 2): linha no relatório

- [ ] Bianca (Pessoa 3): coleta
- [ ] Bianca (Pessoa 3): limpeza
- [ ] Bianca (Pessoa 3): CSV no repositório
- [ ] Bianca (Pessoa 3): linha no relatório

- [ ] Dimitri (Pessoa 4): coleta
- [ ] Dimitri (Pessoa 4): limpeza
- [ ] Dimitri (Pessoa 4): CSV no repositório
- [ ] Dimitri (Pessoa 4): linha no relatório

- [ ] George (Pessoa 5): coleta
- [ ] George (Pessoa 5): limpeza
- [ ] George (Pessoa 5): CSV no repositório
- [ ] George (Pessoa 5): linha no relatório

## Padrão de entrega

- Dado bruto preservado, sem alteração.
- Dado tratado em CSV (separador `;`, codificação UTF-8).
- Notebook executado e reproduzível do início ao fim.
- Relatório com fonte, URL, data da coleta, registros antes/depois, nulos e duplicatas.

## Como contribuir

1. No Colab, use **Arquivo > Salvar uma cópia no GitHub** e salve dentro da pasta `notebooks/`.
2. Edite apenas o seu próprio notebook.
3. Use Conventional Commits nas mensagens de commit, por exemplo:
   - `feat: adiciona coleta de despesas via CSV`
   - `fix: corrige parsing de valores monetários`
   - `docs: atualiza relatório de coleta`
   - `chore: atualiza requirements.txt`

## Ética

- Usar apenas dados públicos.
- Respeitar uma pausa entre requisições no web scraping.
- Remover e-mails dos deputados e CPFs de fornecedores pessoa física antes de publicar qualquer dado.
- Apresentar os resultados de forma neutra, sem viés político.

## Sobre os dados brutos

Os arquivos CSV descompactados da cota parlamentar podem passar de 100 MB, limite de arquivo do GitHub. Por isso, `dados/brutos/*.csv` está no `.gitignore`: o dado bruto é guardado localmente como o `.zip` baixado direto do portal da Câmara, e não é versionado no repositório.
