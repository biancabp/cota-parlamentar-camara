# Relatório de Coleta

| Fonte | Responsável | URL | Método | Data da coleta | Registros antes | Registros depois | Nulos | Duplicatas removidas |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Despesas da cota parlamentar | Bruna | https://www.camara.leg.br/cotas/Ano-2025.csv.zip | CSV | 25/11/2026 | 170.615 | 161.837 | 0 | 0 |
| Deputados e partidos | George | https://dadosabertos.camara.leg.br/api/v2/deputados?dataInicio=2025-01-01&dataFim=2025-12-31&ordenarPor=id&ordem=ASC | API | 26/11/2026 12:36 (BRT) | 604 | 578 | 0 | 26 (IDs duplicados entre páginas) |
| Perfis dos deputados | Alan | https://www.camara.leg.br/deputados/{id} | Web scraping | 29/11/2026 | 513 | 513 (0 falhas, 0 bloqueios por robots.txt) | 516 (quase todos na coluna `salario_api_transparencia`, que ficou vazia para todos os deputados) | 0 |

*Data da coleta de despesas e de perfis estimada pela data do commit de cada branch; não há timestamp explícito no notebook — confirmar com Bruna e Alan se houver uma data mais exata.*

## Decisões de limpeza e integração

**Despesas da cota parlamentar (Bruna):**
- Removidas as colunas `txtPassageiro`, `txtTrecho` e `numRessarcimento` (dados de passagens de terceiros/restituição, fora do escopo do projeto).
- Removidos 8.778 registros com valor nulo em algum atributo essencial (`ideCadastro`, `nuCarteiraParlamentar`, `sgPartido` ou `datEmissao`), restando 161.837 registros sem nenhum nulo remanescente.
- Nenhuma linha totalmente duplicada encontrada.

**Deputados e partidos (George):**
- Coleta paginada na API trouxe 604 registros brutos; 26 IDs vieram repetidos entre páginas e foram removidos, restando 578 deputados únicos.
- Nenhum ID inválido encontrado.

**Perfis dos deputados (Alan):**
- Scraping cobriu os 513 deputados em exercício retornados pela API, sem nenhuma falha de acesso (404) nem bloqueio por `robots.txt`.
- A coluna `salario_api_transparencia` ficou vazia para todos os registros (fonte não disponível/não utilizada); 1 deputado sem dado de verba de gabinete.

**Tratamento das despesas (Bianca, notebook `03_tratamento_despesas.ipynb`):**
- CPF de fornecedor pessoa física removido e nome substituído por "PESSOA FÍSICA" por ser dado pessoal; mantido apenas o CNPJ de empresas (dado público).
- Categorias de despesa padronizadas em nomes curtos a partir de `txtDescricao`.
- Valores negativos identificados como estornos de passagem aérea e marcados (coluna `estorno`), não removidos.
- Outliers calculados via IQR **por categoria** (coluna `outlier_iqr`) e apenas marcados, não removidos — despesas naturalmente maiores (ex.: aluguel de veículos, divulgação) não são erro.
- Documentos que aparecem mais de uma vez não são duplicata real: são notas parceladas em meses diferentes ou divididas entre categorias.
- Gerado também `despesas_modelo.csv`, com one-hot encoding da categoria e normalização do valor (min-max e z-score), para uma eventual etapa de modelagem.

**Integração (Dimitri, notebook `06_integracao_analise_v2.ipynb`):**
- Chave de ligação: `id` da API = `ideCadastro` do arquivo de despesas (não `nuDeputadoId`); o scraping usa o mesmo `id` na URL do perfil.
- Base da integração é `despesas_tratadas.csv` (saída do tratamento da Bianca), já com `categoria`, tipo de fornecedor (PF/PJ), `estorno` e `outlier_iqr` prontos — por isso a v2 substitui a v1, que usava o arquivo ainda sem esse tratamento (e sem máscara de CPF).
- Merge com a API e o scraping feito com `how="left"` a partir dos deputados com despesa (para não perder nenhum gasto) e `validate="one_to_one"` (garante que nenhuma linha foi duplicada no merge).
- Todo deputado com despesa existe na API; nem todo deputado com despesa tem dado de scraping, porque o scraping só cobre quem estava em exercício no momento da coleta — presença e verba de gabinete ficam `NaN` nesses casos, sem valor inventado (`tem_scraping` marca essa situação).
- Partido e UF usados na análise são os do último mês com despesa (não o da API), porque a filiação pode mudar durante o ano; o partido da API fica numa coluna à parte só para comparação (`mudou_partido` sinaliza a divergência).
- Validação: a soma do dataset final bate com a soma das despesas, e a soma das colunas de categoria e de mês também batem com o total.
- Limitações registradas no notebook: o dataset é agregado por deputado (perde o detalhe de cada nota — para isso, usar `despesas_tratadas.csv`); `outlier_iqr` é só um alerta estatístico, não indica irregularidade; estornos (valores negativos) entram na soma, reduzindo o total, como na prestação de contas oficial.
- `dataset_final.csv` (v1) foi removido do repositório depois da v2 ficar pronta, para não manter duas versões do mesmo resultado; o dashboard (`app/app.py`) já lê `dataset_final_v2.csv`.
