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

Se faltar uma biblioteca, use o interpretador que o comando anterior mostrou. Exemplo no PowerShell com o ambiente Anaconda deste computador:

```powershell
& "$env:USERPROFILE\anaconda3\python.exe" -m pip install requests beautifulsoup4
```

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
- utilizadores.csv e citacoes.csv contêm os dados de referência das fontes de demonstração.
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

Os testes de lógica, exportação e execução no kernel do Spyder usaram respostas de referência, com substituição do transporte HTTP durante o teste. As fontes foram consultadas pela pesquisa Web em 30 de novembro de 2026. O HTML usado no teste foi reconstruído com os seletores indicados no enunciado e os textos observados na página.

Os CSV foram escritos pelos scripts nestes testes. A chamada direta de requests à Internet ficou por confirmar no ambiente de execução, onde a resolução de nomes falhou. Execute os dois scripts no seu computador para confirmar a recolha online e substituir os CSV. A abertura visual no Excel e as capturas da aplicação Spyder também devem ser confirmadas na entrega.

## Fontes

- API de utilizadores fictícios: https://jsonplaceholder.typicode.com/users
- Citações de treino: https://quotes.toscrape.com/

A recolha HTML abrange a primeira página.

## Git e GitHub

O repositório local tem duas versões, a parte orientada e a melhoria autónoma. O ficheiro ObservatorioDadosPublicos.bundle, entregue ao lado da pasta, permite restaurar o histórico:

```bash
git clone --branch main ObservatorioDadosPublicos.bundle ObservatorioDadosPublicos-git
cd ObservatorioDadosPublicos-git
git log --oneline
```

Crie um repositório GitHub vazio e copie o URL HTTPS. Dentro da cópia obtida pelo comando anterior, substitua URL_DO_REPOSITORIO:

```bash
git remote set-url origin URL_DO_REPOSITORIO
git push -u origin main
```

Registe o URL na entrega e guarde uma captura do histórico no GitHub.
