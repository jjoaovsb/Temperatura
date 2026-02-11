# Automação de Web Scraping: Monitoramento de Temperatura Real-time

Este repositório contém um robô de automação desenvolvido em Python utilizando a biblioteca Selenium. O script é projetado para realizar Web Scraping em motores de busca, extraindo dados meteorológicos específicos de múltiplas cidades de forma sequencial e automatizada.



## Descrição Técnica

A aplicação utiliza o WebDriver para simular o comportamento humano em um navegador Chrome, navegando por URLs parametrizadas e interagindo com o Document Object Model (DOM) para capturar informações dinâmicas.

### Componentes Principais

1. **Selenium WebDriver:** Orquestração do navegador e simulação de eventos de navegação.
2. **WebDriver Manager:** Gerenciamento automatizado de binários do ChromeDriver, garantindo compatibilidade com a versão local do navegador.
3. **Seletores por ID:** Utilização de estratégias de localização de elementos via ID para garantir maior precisão e performance na captura de dados.

## Funcionalidades

* **Execução Multi-alvo:** Processamento em loop de um dicionário de cidades e URLs pré-definidas.
* **Gestão de Sincronismo:** Implementação de tempos de espera (sleep) para garantir o carregamento completo de elementos renderizados via JavaScript.
* **Tratamento de Exceções:** Blocos try-except para lidar com falhas de carregamento ou mudanças repentinas na estrutura do site alvo (XPath/ID).
* **Encerramento Seguro:** Garantia de fechamento da instância do driver (navegador) ao final do processo através do bloco finally, otimizando o consumo de memória do sistema.

## Tecnologias Utilizadas

* **Python 3.x**
* **Selenium:** Framework de automação de navegadores.
* **Webdriver Manager:** Biblioteca para automação da instalação do driver.
* **Chrome Engine:** Motor de renderização utilizado para a raspagem.

## Instalação e Dependências

Para executar este robô, instale as dependências necessárias através do pip:

```bash
pip install selenium webdriver-manager
