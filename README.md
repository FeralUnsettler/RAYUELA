# 🌬️ RAYUELA: Ventos do Quadrante - Antigravity

<div align="center">

![Rayuela Banner](https://img.shields.io/badge/Rayuela-Julio%20Cortázar-cyan?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-yellow?style=for-the-badge&logo=javascript)
![Pygame](https://img.shields.io/badge/Pygame-CE-green?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-purple?style=for-the-badge)

**Um Jardim de Garfos Forcantes**

_Experiência artística interativa inspirada em Rayuela de Julio Cortázar_

[🎮 Jogar Online](#-demo-web) • [📥 Download](#-instalação) •
[📖 Sobre](#-conceito) • [🎵 Ventos do Quadrante](#-inspiração)

</div>

---

## 🎥 Preview

```
╔═══════════════════════════════════════════════════════════════════════╗
║                     VENTOS DO QUADRANTE: ANTIGRAVITY                  ║
╠═══════════════════════════════════════════════════════════════════════╣
║                                                                       ║
║              "Andávamos sem nos procurar, mas sabendo                 ║
║               que andávamos para nos encontrar."                      ║
║                                        — Julio Cortázar               ║
║                                                                       ║
╚═══════════════════════════════════════════════════════════════════════╝
```

## 📖 Conceito

**RAYUELA** é uma experiência artística e interativa que mistura:

- 🎭 **Literatura**: A estrutura não-linear de _Rayuela_ (O Jogo da Amarelinha)
  de Julio Cortázar
- 🎵 **Música**: Inspiração na banda _Ventos do Quadrante_ e sua música
  "Hopeless"
- 🎮 **Interatividade**: Um sandbox de física zero-gravity estilo "arte
  generativa"
- ✨ **Filosofia**: O labirinto, o acaso, e a busca pelo encontro

### O Labirinto de Cortázar

Em _Rayuela_, Cortázar propõe uma leitura alternativa: em vez de ler linearmente
(1, 2, 3...), o leitor pode seguir uma sequência especial (73, 1, 2, 116, 3,
84...) que revela camadas ocultas da narrativa.

**Neste jogo, você é o vento que guia os capítulos.**

---

## 🎮 Gameplay

### Controles

| Ação                        | Desktop        | Mobile |
| --------------------------- | -------------- | ------ |
| **Atrair** (Gravidade)      | Click Esquerdo | Toque  |
| **Repelir** (Antigravidade) | Click Direito  | -      |
| **Reiniciar**               | Tecla `R`      | -      |
| **Som On/Off**              | Tecla `M`      | -      |

### Objetivo

1. **Conecte os números** na ordem correta da leitura alternativa de Rayuela:
   ```
   73 → 1 → 2 → 116 → 3 → 84 → 4 → 71 → 5 → ...
   ```

2. **3 conexões corretas** = 🌈 **EFEITO ARCO-ÍRIS!**

3. **Ordem errada** = 💥 **CAOS!** (os objetos explodem)

### Elementos Visuais

| Elemento                  | Descrição                                           |
| ------------------------- | --------------------------------------------------- |
| 🔵 **Bolhas Cianas**      | Números dos capítulos de Rayuela                    |
| ⬜ **Retângulos Brancos** | Fragmentos de "Hopeless" (Blurred, Lost, Circle...) |
| 🧭 **Rosa dos Ventos**    | Padrão de fundo esmaecido                           |
| ✨ **Trails**             | Rastros visuais que seguem cada objeto              |
| 🌈 **Arco-íris**          | Explosão de cores ao fazer combos                   |

---

## 📥 Instalação

### Versão Web (Recomendada)

Simplesmente abra `web/index.html` no navegador - **zero dependências!**

```bash
# Ou sirva localmente
cd web
python -m http.server 8080
# Abra: http://localhost:8080
```

### Versão Desktop (Python)

```bash
# Clone o repositório
git clone https://github.com/SEU_USUARIO/RAYUELA.git
cd RAYUELA

# Crie ambiente virtual
python -m venv .venv

# Ative o ambiente
# Windows:
.\.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# Instale dependências
pip install pygame-ce

# Execute
python ventos_antigravity.py
```

---

## 📁 Estrutura do Projeto

```
RAYUELA/
├── 📄 README.md              # Este arquivo
├── 🎮 ventos_antigravity.py  # Versão desktop completa (Python/Pygame)
├── 🌐 main.py                # Versão compatível com Pygbag (WebAssembly)
├── 📁 web/
│   ├── 📄 index.html         # Versão web (JavaScript puro)
│   └── 📖 README.md          # Instruções de hospedagem
├── 📁 build/                 # Build Pygbag (se compilado)
│   └── web/
├── 📄 requirements.txt       # Dependências Python
├── 📄 .gitignore             # Arquivos ignorados
└── 📄 LICENSE                # Licença MIT
```

---

## 🌐 Demo Web

### Hospedagem

A versão web (`web/index.html`) pode ser hospedada em:

- ✅ **GitHub Pages** (grátis)
- ✅ **WordPress** (compartilhado)
- ✅ **Netlify** / **Vercel** (grátis)
- ✅ **Qualquer servidor estático**

### GitHub Pages

1. Vá em **Settings → Pages**
2. Selecione branch `main`, folder `/web`
3. Seu jogo estará em: `https://usuario.github.io/RAYUELA/`

---

## ✨ Features

### Versão Desktop (Python)

- 🎵 **Som ambiente procedural** - Vento gerado em tempo real (pink noise)
- 🎨 **Trails completos** - Rastros visuais em todos objetos
- 📜 **30+ frases poéticas** - Cortázar, Rayuela, Ventos do Quadrante
- 🌈 **Efeito arco-íris** - Anéis coloridos expandindo
- 🔊 **4 tipos de sons**: ambiente, conexão, caos, arco-íris
- ⚙️ **Física vetorial** - Inércia, colisão elástica, fricção

### Versão Web (JavaScript)

- 📱 **Responsivo** - Funciona em desktop e mobile
- 👆 **Suporte touch** - Controles adaptados para telas sensíveis
- 🔊 **Web Audio API** - Sons via síntese de áudio
- ⚡ **Zero dependências** - Arquivo único autocontido
- 🚀 **Leve** - ~30KB total

---

## 🎵 Inspiração

### Julio Cortázar - Rayuela (1963)

> _"Andávamos sem nos procurar, mas sabendo que andávamos para nos encontrar."_

Rayuela é um dos romances mais experimentais do século XX. Cortázar propõe que o
leitor abandone a leitura linear e siga "instruções de montagem" que revelam uma
narrativa oculta.

### Ventos do Quadrante - Hopeless

A banda Ventos do Quadrante inspira a estética sonora e visual do projeto.
Fragmentos da letra de "Hopeless" flutuam pelo void:

- _Blurred faces, lost in time_
- _The circle never ends_
- _Behind the silence, echoes remain_
- _Drifting through the void_

---

## 🛠️ Tecnologias

| Componente        | Tecnologia                                    |
| ----------------- | --------------------------------------------- |
| **Desktop**       | Python 3.10+, Pygame-CE                       |
| **Web**           | Vanilla JavaScript, Canvas API, Web Audio API |
| **Física**        | Vetores 2D customizados, Colisão elástica     |
| **Áudio Desktop** | Síntese procedural (pink noise, oscillators)  |
| **Áudio Web**     | Web Audio API (OscillatorNode, GainNode)      |

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Algumas ideias:

- [ ] Adicionar mais frases de Cortázar
- [ ] Implementar a sequência completa de Rayuela (155 capítulos)
- [ ] Modo multiplayer (cada jogador é um vento)
- [ ] Trilha sonora original
- [ ] Versão mobile nativa (React Native / Flutter)

---

## 📜 Licença

Este projeto é distribuído sob a licença MIT. Veja `LICENSE` para mais
informações.

---

## 🙏 Créditos

- **Julio Cortázar** - Pela obra-prima _Rayuela_
- **Ventos do Quadrante** - Pela inspiração musical
- **Pygame Community** - Pelo Pygame-CE
- **Você** - Por jogar e explorar o labirinto

---

<div align="center">

**✧ O labirinto se abre... ✧**

_Feito com 💙 e antigravidade_

</div>
