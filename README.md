# 🏷️ Barcode Generator

Gerador de códigos de barras EAN-13 desenvolvido para uso no dia a dia, permitindo criar rapidamente novos códigos de barras válidos (com dígito verificador correto).

🔗 **Aplicação online:** [barcode-generator-z12y.onrender.com](https://barcode-generator-z12y.onrender.com)

## 📋 Sobre o projeto

O projeto nasceu de uma necessidade real da drogaria onde trabalho: gerar códigos de barras novos de forma rápida, sem precisar recorrer a geradores externos ou processos manuais.

A lógica principal é simples: um laço de repetição gera 12 dígitos aleatórios, e usa a biblioteca [`python-barcode`](https://python-barcode.readthedocs.io/) para renderizar o código em SVG.

## 🛠️ Tecnologias utilizadas

- **Python 3** — lógica de geração e cálculo do dígito verificador
- **Flask** — API/back-end 
- **python-barcode** — geração do código de barras em SVG (padrão EAN-13)
- **HTML/CSS** — front-end (interface de geração e exibição do código)
- **Render** — hospedagem da aplicação

## 📁 Estrutura do projeto

```
BARCODE_GENERATOR/
├── app.py              # API Flask (rota principal /generate)
├── index.html           # Interface web
├── style.css             # Estilos do front-end
├── requirements.txt   # Dependências do projeto
├── Procfile               # Configuração para deploy (Render/Heroku)
└── vercel.json          # Configuração alternativa para deploy na Vercel
```


## 💡 Possíveis melhorias futuras

- Permitir escolher o tipo de código de barras (EAN-8, Code128, etc.)
- Histórico dos últimos códigos gerados
- Validação para evitar geração de códigos já existentes no estoque

## 👤 Autor

Desenvolvido por **Gabriel** — farmacêutico em transição para a área de tecnologia
