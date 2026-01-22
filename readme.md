# 🤖 GitHub Scraper com Selenium

Projeto simples de web scraping usando Selenium e Python para automatizar login, navegação e captura de dados no GitHub.

## 📋 Funcionalidades

- ✅ Login automático no GitHub
- ✅ Navegação pelos repositórios do usuário
- ✅ Captura de dados (nome, descrição, linguagem, stars)
- ✅ Exportação para CSV com timestamp

## 🚀 Instalação

### Pré-requisitos

- Python 3.7+
- Google Chrome instalado
- ChromeDriver compatível com sua versão do Chrome

### Passos

1. Clone o repositório:
```bash
git clone https://github.com/David-Henriqu3/selenium-github-scraper-py.git
cd selenium-github-scraper-py
```

2. Instale as dependências:
```bash
pip install selenium
```

3. Baixe o ChromeDriver:
- Acesse: [ChromeDriver Downloads](https://chromedriver.chromium.org/)
- Baixe a versão compatível com seu Chrome
- Adicione ao PATH do sistema ou coloque na pasta do projeto

## ⚙️ Configuração

Edite o arquivo `scraper.py` e configure suas credenciais:

```python
USERNAME = "seu_username_github"
PASSWORD = "sua_senha_github"
```

## 💻 Uso

Execute o script:

```bash
python scraper.py
```

O programa irá:
1. Fazer login no GitHub
2. Navegar até seus repositórios
3. Capturar os dados
4. Salvar em arquivo CSV (ex: `repos_20260122_143025.csv`)

## 📊 Dados Capturados

O script extrai as seguintes informações de cada repositório:

- Nome do repositório
- Link/URL
- Descrição
- Linguagem principal
- Número de stars

## 📁 Estrutura do Projeto

```
selenium-github-scraper/
│
├── scraper.py          # Script principal
├── README.md           # Este arquivo
└── repos_*.csv         # Arquivos CSV gerados
```

## ⚠️ Avisos Importantes

- **Segurança**: Nunca compartilhe suas credenciais no código
- **Rate Limiting**: Respeite os limites de requisições do GitHub
- **Termos de Uso**: Use responsavelmente e conforme os termos de serviço
- **2FA**: Se tiver autenticação de dois fatores habilitada, ajuste o código

## 🛠️ Tecnologias Utilizadas

- [Python](https://www.python.org/)
- [Selenium WebDriver](https://www.selenium.dev/)
- ChromeDriver

## 📝 Melhorias Futuras

- [ ] Suporte para autenticação de dois fatores (2FA)
- [ ] Paginação para capturar todos os repositórios
- [ ] Filtros por linguagem e data
- [ ] Interface gráfica (GUI)
- [ ] Exportação para outros formatos (JSON, Excel)

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues e pull requests.

## 👨‍💻 Autor

[@David-Henriqu3](https://github.com/David-Henriqu3)

---

⭐ Se este projeto foi útSil, considere dar uma estrela!