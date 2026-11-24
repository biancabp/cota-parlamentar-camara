# Mapeamento Integrado de Linhas de Pesquisa, Docentes e Editais das Pós-Graduações em Computação da UFRN

Trabalho da disciplina IMD1152 - Coleta e Raspagem de Dados (UFRN), 3ª unidade, professora Francimaria Nascimento.

Equipe: Alan de Castro Oliveira, Bianca Bezerra Pires, Bruna Caroliny Custódio da Silva, Dimitri Amaral de Lima e George Antonio dos Santos Bezerra.

## Problema

Quem quer saber sobre linhas de pesquisa, docentes e projetos das pós-graduações em Computação da UFRN (IMD, DIMAp e Engenharia de Computação/DCA) acaba tendo que procurar em vários sites diferentes, cada um com um formato. Não tem um lugar só onde dá pra ver isso tudo junto. A ideia desse projeto é juntar esses dados pra ajudar quem tá procurando um orientador ou uma linha de pesquisa num tema específico.

## Métodos de coleta

| Método | Descrição |
| --- | --- |
| Download de CSV | Arquivos baixados direto do Portal de Dados Abertos da UFRN ([dados.ufrn.br](https://dados.ufrn.br)) |
| API HTTP/JSON (CKAN) | Consulta ao endpoint `package_show` da API CKAN do [dados.ufrn.br](https://dados.ufrn.br) |
| Web scraping | Dados extraídos das páginas públicas dos programas de pós-graduação no SIGAA |

## Divisão de tarefas

| Integrante | Fonte | Método | Notebook | Entrega |
| --- | --- | --- | --- | --- |
| Alan | Programas e cursos de pós-graduação | CSV | `01_programas_cursos.ipynb` | `programas_limpos.csv`, `cursos_limpos.csv` |
| Bianca | Projetos de pesquisa | CSV | `02_projetos.ipynb` | `projetos_limpos.csv` |
| Bruna | Docentes e indicadores de produção | CSV | `03_docentes_indicadores.ipynb` | `docentes_limpos.csv`, `indicadores_limpos.csv` |
| Dimitri | Linhas de pesquisa e docentes vinculados | Web scraping | `04_linhas_scraping.ipynb` | `linhas_pesquisa_limpos.csv` |
| George | Metadados dos datasets | API CKAN | `05_api_metadados.ipynb` | `metadados_api.json`, `recursos_api.csv` |
| Todos | Integração e dataset final | `pd.merge` | `06_integracao.ipynb` | `dataset_final.csv` |

## Cronograma

| Data | Entrega |
| --- | --- |
| 24/11 | Identificação das fontes e primeira leitura |
| 26/11 | Coleta e limpeza concluídas, integração e rascunho dos slides |
