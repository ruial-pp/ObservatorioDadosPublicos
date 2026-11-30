# Observatório de Dados Públicos

Projeto final do Módulo 5 da UFCD 10806, realizado por Rui Pereira.

## Objetivo

Consultar os utilizadores fictícios de JSONPlaceholder e recolher as citações da primeira página de Quotes to Scrape. Apresentar os registos e guardar duas tabelas CSV para análise no Excel.

## Requisitos

Python 3, Spyder, requests e beautifulsoup4. Git e Git Bash são usados para o controlo de versões. Os scripts precisam de ligação à Internet para recolher os dados.

Na consola do Spyder, confirme o ambiente:

```python
import sys
print(sys.executable)
import requests
from bs4 import BeautifulSoup
print("Ambiente preparado")
```

O ambiente confirmado nas capturas usa o interpretador:
`C:\Users\ruial\AppData\Local\spyder-6\envs\spyder-runtime\python.exe`.

Os imports de requests e BeautifulSoup terminaram com a mensagem "Ambiente preparado". Não foi necessário instalar bibliotecas. Comandos PowerShell não devem ser colados num ficheiro Python.

## Execução

1. Abra a pasta ObservatorioDadosPublicos no Spyder e selecione-a como diretório de trabalho.
2. Abra api_utilizadores.py e execute com F5.
3. Abra scraping_citacoes.py e execute com F5.
4. Confirme as mensagens e os CSV na pasta dos scripts. Guarde capturas da consola para a entrega.
5. Abra cada CSV no Excel. Se necessário, use Dados > De Texto/CSV, selecione UTF-8 e o separador ponto e vírgula. Verifique duas colunas e a contagem de linhas de dados.

Também pode executar no PowerShell, dentro da pasta do projeto:

```powershell
& "$env:USERPROFILE\anaconda3\python.exe" api_utilizadores.py
& "$env:USERPROFILE\anaconda3\python.exe" scraping_citacoes.py
```

Os scripts gravam os ficheiros junto ao código, mesmo se a pasta de trabalho do Spyder for diferente. Cada execução bem-sucedida substitui o CSV correspondente. Uma falha no pedido preserva o CSV que já existe, por isso um ficheiro existente pode corresponder a uma recolha anterior.

## Ficheiros

- api_utilizadores.py consulta a API e grava utilizadores.csv com as colunas nome e email.
- scraping_citacoes.py extrai texto e autor e grava citacoes.csv.
- exportar_csv.py fica reservado, conforme a nota técnica do enunciado.
- utilizadores.csv e citacoes.csv contêm dez registos de cada fonte de demonstração. A recolha online e a abertura dos CSV no Excel foram confirmadas pelas capturas do formando.
- Respostas.txt contém as respostas e a reflexão.
- Evidencias.txt contém o contexto e os resultados dos testes.

## Melhoria autónoma

Escolhi a opção B, estatísticas de citações. Após recolher a página, o programa reutiliza a lista registos e chama apresentar_estatisticas(registos).

A função conta as citações de cada autor num dicionário. Apresenta as contagens por ordem de primeira ocorrência do autor na página e mostra o total de autores. Se a lista estiver vazia, mostra uma mensagem.

A melhoria corre automaticamente com scraping_citacoes.py. Para repetir o teste sem resultados na consola do Spyder, depois de executar o script:

```python
apresentar_estatisticas([])
```

Testes registados:

- Dez citações de referência da primeira página dão três citações de Albert Einstein e uma de cada um dos restantes sete autores, num total de oito autores.
- Uma lista vazia dá a mensagem de ausência de citações e um dicionário vazio.
- Uma lista de teste com duas citações de Ana e uma de Rui dá Ana com duas e Rui com uma.

## Verificações e recolha online

Em 30/11/2026, as capturas enviadas pelo formando confirmaram:
- Execução online no Spyder: dez utilizadores e criação de utilizadores.csv.
- Scraping online: dez citações, criação de citacoes.csv e resumo de oito autores.
- Albert Einstein com três citações e os outros sete autores com uma cada.
- Teste apresentar_estatisticas([]) com a mensagem de ausência de citações.
- Abertura dos dois CSV no Excel, cada um com duas colunas e dez linhas de dados.

Os testes técnicos iniciais usaram respostas HTTP controladas e HTML reconstruído. A limitação de DNS desse ambiente de teste não impediu a recolha online posterior no computador do formando. Evidencias.txt distingue os dois contextos.

## Fontes

- API de utilizadores fictícios: https://jsonplaceholder.typicode.com/users
- Citações de treino: https://quotes.toscrape.com/

A recolha HTML abrange a primeira página.

## Git e GitHub

Repositório público: https://github.com/ruial-pp/ObservatorioDadosPublicos

Os dois commits da atividade foram publicados na branch main, conforme as capturas do GitHub e do PowerShell:
- [41e71fa - Criar observatorio de dados publicos](https://github.com/ruial-pp/ObservatorioDadosPublicos/commit/41e71fa)
- [dcd01ab - Adicionar melhoria autonoma ao observatorio](https://github.com/ruial-pp/ObservatorioDadosPublicos/commit/dcd01ab)

Consulte o [histórico completo](https://github.com/ruial-pp/ObservatorioDadosPublicos/commits/main) para atualizações posteriores.

Para obter o projeto com o histórico:

```powershell
git clone https://github.com/ruial-pp/ObservatorioDadosPublicos.git
cd ObservatorioDadosPublicos
git log --oneline
```

O bundle incluído no pacote inicial preserva os dois commits da atividade. Esta atualização dos textos deve ser publicada antes de gerar o ZIP final. As capturas apresentadas na conversa ainda precisam de ser incluídas no pacote.
