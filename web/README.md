# 🌬️ Ventos do Quadrante: Antigravity - Versão Web

Um Jardim de Garfos Forcantes inspirado em **Rayuela** de Julio Cortázar.

## 📦 Arquivos para WordPress

```
web/
└── index.html    ← Arquivo único! Tudo incluído.
```

## 🚀 Como hospedar no WordPress

### Método 1: Upload direto (Mais simples)

1. Acesse seu painel WordPress
2. Vá em **Mídia → Adicionar novo**
3. Faça upload do arquivo `index.html`
4. Copie o link do arquivo
5. Crie uma página e adicione um **iframe**:

```html
<iframe
    src="URL_DO_SEU_ARQUIVO_HTML"
    width="100%"
    height="750"
    frameborder="0"
    style="border: none; max-width: 1280px; margin: 0 auto; display: block"
>
</iframe>
```

### Método 2: Via FTP/SFTP (Recomendado)

1. Conecte-se ao seu servidor via FTP
2. Navegue até `public_html/wp-content/uploads/` ou crie uma pasta:
   `public_html/games/`
3. Faça upload do arquivo `index.html`
4. Acesse diretamente: `https://seusite.com/games/index.html`

### Método 3: Usando plugin (Mais fácil para iniciantes)

Instale o plugin **"File Manager"** ou **"WP File Manager"**:

1. Vá em **Plugins → Adicionar novo**
2. Busque "WP File Manager"
3. Instale e ative
4. Use o gerenciador para fazer upload do `index.html`

### Método 4: HTML Block (WordPress 5.0+)

1. Crie uma nova página
2. Adicione um bloco **HTML Personalizado**
3. Cole todo o conteúdo do `index.html`
4. Publique

## 📱 Suporte

- ✅ Desktop (Chrome, Firefox, Safari, Edge)
- ✅ Mobile (iOS Safari, Android Chrome)
- ✅ Tablets
- ✅ Touch screen

## 🎮 Controles

| Dispositivo | Ação       | Comando        |
| ----------- | ---------- | -------------- |
| Desktop     | Atrair     | Click esquerdo |
| Desktop     | Repelir    | Click direito  |
| Mobile      | Atrair     | Toque na tela  |
| Todos       | Reiniciar  | Tecla R        |
| Todos       | Som On/Off | Tecla M        |

## 🎯 Objetivo

Conecte os números na ordem da leitura alternativa de Rayuela: **73 → 1 → 2 →
116 → 3 → 84 → 4 → ...**

- **3 acertos consecutivos** = Efeito Arco-Íris! 🌈
- **Ordem errada** = CAOS! 💥

## ⚙️ Requisitos do Servidor

- Nenhum! É apenas HTML + JavaScript
- Funciona em qualquer hospedagem compartilhada
- Não requer PHP, Node.js, Python, etc.
- Não requer banco de dados

## 📐 Dimensões

- Canvas: 1280 x 720 pixels
- Responsivo: adapta-se ao container

## 🧪 Testando Localmente

```bash
# Com Python
python -m http.server 8000

# Abra: http://localhost:8000/web/index.html
```

## 📝 Licença

Inspirado em Rayuela de Julio Cortázar e na banda Ventos do Quadrante.

---

_"Andávamos sem nos procurar, mas sabendo que andávamos para nos encontrar."_
