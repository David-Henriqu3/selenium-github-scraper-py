"""
Projeto de Web Scraping com Selenium
Funcionalidades:
- Login automático no GitHub
- Navegação pelos repositórios
- Captura de dados (nome, descrição, linguagem, stars)
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time
import csv
from datetime import datetime

class GitHubScraper:
    def __init__(self):
        self.driver = webdriver.Chrome()
        self.wait = WebDriverWait(self.driver, 10)
        
    def login(self, username, password):
        """Realiza login automático no GitHub"""
        print("Acessando GitHub...")
        self.driver.get("https://github.com/login")
        
        try:
            # Preenche username
            username_field = self.wait.until(
                EC.presence_of_element_located((By.ID, "login_field"))
            )
            username_field.send_keys(username)
            
            # Preenche password
            password_field = self.driver.find_element(By.ID, "password")
            password_field.send_keys(password)
            
            # Clica no botão de login
            password_field.send_keys(Keys.RETURN)
            
            print("Login realizado com sucesso!")
            time.sleep(3)
            
        except TimeoutException:
            print("Erro: Timeout ao fazer login")
            return False
        
        return True
    
    def navegar_para_repositorios(self, username):
        """Navega até a página de repositórios do usuário"""
        print(f"Navegando para repositórios de {username}...")
        url = f"https://github.com/{username}?tab=repositories"
        self.driver.get(url)
        time.sleep(2)
    
    def capturar_dados_repositorios(self):
        """Captura dados dos repositórios"""
        print("Capturando dados dos repositórios...")
        repositorios = []
        
        try:
            # Localiza todos os repositórios na página
            repos_list = self.wait.until(
                EC.presence_of_all_elements_located(
                    (By.CSS_SELECTOR, "#user-repositories-list li")
                )
            )
            
            for repo in repos_list:
                try:
                    # Nome do repositório
                    nome = repo.find_element(
                        By.CSS_SELECTOR, "h3 a"
                    ).text.strip()
                    
                    # Link do repositório
                    link = repo.find_element(
                        By.CSS_SELECTOR, "h3 a"
                    ).get_attribute("href")
                    
                    # Descrição (pode não existir)
                    try:
                        descricao = repo.find_element(
                            By.CSS_SELECTOR, "p[itemprop='description']"
                        ).text.strip()
                    except:
                        descricao = "Sem descrição"
                    
                    # Linguagem (pode não existir)
                    try:
                        linguagem = repo.find_element(
                            By.CSS_SELECTOR, "[itemprop='programmingLanguage']"
                        ).text.strip()
                    except:
                        linguagem = "N/A"
                    
                    # Stars (pode não existir)
                    try:
                        stars = repo.find_element(
                            By.CSS_SELECTOR, "a[href*='stargazers']"
                        ).text.strip()
                    except:
                        stars = "0"
                    
                    repo_data = {
                        'nome': nome,
                        'link': link,
                        'descricao': descricao,
                        'linguagem': linguagem,
                        'stars': stars
                    }
                    
                    repositorios.append(repo_data)
                    print(f"✓ {nome} - {linguagem}")
                    
                except Exception as e:
                    print(f"Erro ao processar repositório: {e}")
                    continue
            
        except TimeoutException:
            print("Erro: Timeout ao buscar repositórios")
        
        return repositorios
    
    def salvar_csv(self, dados, filename="repositorios.csv"):
        """Salva os dados capturados em CSV"""
        if not dados:
            print("Nenhum dado para salvar")
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"repos_{timestamp}.csv"
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=dados[0].keys())
            writer.writeheader()
            writer.writerows(dados)
        
        print(f"\n✓ Dados salvos em: {filename}")
    
    def fechar(self):
        """Fecha o navegador"""
        print("\nFechando navegador...")
        self.driver.quit()


def main():
    """Função principal"""
    print("="*50)
    print("GITHUB SCRAPER COM SELENIUM")
    print("="*50)
    
    # Configurações
    # IMPORTANTE: Substitua com suas credenciais
    USERNAME = "seu_username"
    PASSWORD = "sua_senha"
    
    # Inicializa o scraper
    scraper = GitHubScraper()
    
    try:
        # 1. Login
        if not scraper.login(USERNAME, PASSWORD):
            print("Falha no login. Encerrando...")
            return
        
        # 2. Navegação
        scraper.navegar_para_repositorios(USERNAME)
        
        # 3. Captura de dados
        dados = scraper.capturar_dados_repositorios()
        
        # 4. Exibe resumo
        print(f"\n{'='*50}")
        print(f"Total de repositórios capturados: {len(dados)}")
        print(f"{'='*50}")
        
        # 5. Salva em CSV
        if dados:
            scraper.salvar_csv(dados)
        
    except Exception as e:
        print(f"Erro na execução: {e}")
    
    finally:
        scraper.fechar()


if __name__ == "__main__":
    main()