import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# --- LISTA DE CIDADES E SUAS URLs ---
# Aqui colocamos os links diretos para a pesquisa de temperatura de cada cidade.
cidades_para_pesquisar = {
    "Itabira": "https://gestorseller.com.br/google/?utm_source=google&utm_campaign=22821872630&utm_medium=&utm_content=&utm_term=&keyword=&device=c&network=x&gad_source=1&gad_campaignid=22816093146&gbraid=0AAAAAqE8lqR_7S5F1m4GicZPU06baImRE&gclid=EAIaIQobChMI_p298MXSjwMVAFRIAB0YuSxrEAAYASAAEgI9qvD_BwE",
    "Manhuaçu": "https://previsao.inmet.gov.br/3139409"
}

# --- ENDEREÇO DO ELEMENTO DE TEMPERATURA ---
# Após inspecionar a página do Google, vemos que a temperatura fica
# dentro de um elemento com o ID "wob_tm".
SELETOR_TEMPERATURA = (By.ID, "wob_tm")


# --- INÍCIO DA AUTOMAÇÃO ---

print("--- INICIANDO ROBÔ DE TEMPERATURA ---")

# 1. Configura e inicia o navegador
servico = Service(ChromeDriverManager().install())
navegador = webdriver.Chrome(service=servico)

try:
    # 2. Loop para pesquisar cada cidade da nossa lista
    for cidade, url in cidades_para_pesquisar.items():
        print(f"\nBuscando temperatura para: {cidade}...")
        
        # 3. Abre a URL direta da pesquisa de temperatura
        navegador.get(url)
        time.sleep(10) # Uma pequena pausa para a página carregar

        try:
            # 4. Encontra o elemento da temperatura usando o ID "wob_tm"
            elemento_temperatura = navegador.find_element(SELETOR_TEMPERATURA[0], SELETOR_TEMPERATURA[1])
            
            # 5. Pega o texto (o número) de dentro do elemento
            temperatura_atual = elemento_temperatura.text
            
            # 6. Exibe o resultado no terminal
            print(f"SUCESSO! A temperatura em {cidade} é: {temperatura_atual}°C")

        except Exception as e:
            # Se não encontrar o elemento, avisa sobre o erro
            print(f"ERRO: Não foi possível encontrar a temperatura para {cidade}.")

finally:
    # 7. Fecha o navegador ao final de tudo
    print("\n--- Automação concluída. Fechando o navegador. ---")
    navegador.quit()