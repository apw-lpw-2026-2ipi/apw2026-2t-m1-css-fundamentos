# Módulo 1 — CSS Fundamentos e Box Model

**APW 2026 — 2º Trimestre**

---

## Aula 1 — Seletores CSS e Hierarquia

### O que é CSS?

CSS (Cascading Style Sheets) é a linguagem que controla a **aparência visual** do HTML. Com ele você define cores, tamanhos, espaçamentos e posicionamento dos elementos.

```html
<!-- No HTML, você linka o arquivo CSS externo: -->
<link rel="stylesheet" href="estilo.css">
```

### Tipos de seletores

```css
/* Seletor de TAG — seleciona todos os elementos daquele tipo */
p { color: #333; }
h1 { font-size: 2rem; }

/* Seletor de CLASSE — usa ponto (.) antes do nome */
.destaque { background-color: yellow; }
.btn-primario { color: white; }

/* Seletor de ID — usa # antes do nome (único na página) */
#cabecalho { background-color: #1e40af; }

/* Seletor descendente */
nav a { color: white; text-decoration: none; }

/* Seletor múltiplo */
h1, h2, h3 { font-family: 'Inter', sans-serif; }
```

### Especificidade

Quando dois seletores conflitam, o mais **específico** vence:
```
ID (#) > Classe (.) > Tag (h1, p) > Universal (*)
```

---

## Aula 2 — Box Model

### Modelo de Caixa

Todo elemento HTML é uma caixa com 4 camadas:

```
┌─────────────────────────────┐
│         MARGIN              │  ← espaço externo
│  ┌───────────────────────┐  │
│  │       BORDER          │  │  ← borda visível
│  │  ┌─────────────────┐  │  │
│  │  │    PADDING       │  │  │  ← espaço interno
│  │  │  ┌───────────┐  │  │  │
│  │  │  │  CONTENT  │  │  │  │  ← conteúdo real
│  │  │  └───────────┘  │  │  │
│  │  └─────────────────┘  │  │
│  └───────────────────────┘  │
└─────────────────────────────┘
```

```css
/* Reset — aplicar box-sizing a todos é boa prática */
*, *::before, *::after {
    box-sizing: border-box;  /* border e padding entram no width */
    margin: 0;
    padding: 0;
}

.card {
    width: 300px;
    padding: 1rem;          /* espaço interno */
    border: 2px solid #ddd; /* borda */
    margin: 1rem;           /* espaço externo */
}
```

---

## Aula 3 — Cores, Tipografia e Variáveis CSS

### Variáveis CSS (Custom Properties)

```css
/* Defina no :root para acesso global */
:root {
    --cor-primaria: #2563eb;
    --cor-texto: #1f2937;
    --fonte-principal: 'Inter', sans-serif;
    --espaco-4: 1rem;
    --espaco-8: 2rem;
}

/* Use com var() em qualquer lugar */
body {
    color: var(--cor-texto);
    font-family: var(--fonte-principal);
}

.btn { background-color: var(--cor-primaria); }
```

### Google Fonts

```css
/* Importe no topo do CSS */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');

body { font-family: 'Inter', sans-serif; }
```

### Propriedades de texto

```css
p {
    font-size: 1rem;
    font-weight: 400;       /* 400=normal, 700=bold */
    line-height: 1.6;       /* espaço entre linhas */
    text-align: left;       /* left | center | right | justify */
    letter-spacing: 0.02em; /* espaço entre letras */
}
```

---

## Aula 4 — Posicionamento, Pseudo-classes e Responsividade

### Pseudo-classes

```css
/* :hover — ao passar o mouse */
.btn:hover {
    background-color: var(--cor-primaria-escura);
    transform: translateY(-2px);
    transition: all 0.3s;
}

/* :focus — ao focar (teclado/click) */
input:focus {
    outline: 2px solid var(--cor-primaria);
    border-color: var(--cor-primaria);
}

/* :nth-child — seleciona posição */
li:first-child { font-weight: bold; }
li:nth-child(2) { color: var(--cor-primaria); }
```

### Pseudo-elementos

```css
/* ::before e ::after — inserem conteúdo decorativo */
.btn::before {
    content: "→ ";
}

h2::after {
    content: "";
    display: block;
    width: 40px;
    height: 3px;
    background-color: var(--cor-primaria);
}
```

### Responsividade — Mobile First

```css
/* Mobile (padrão — sem media query) */
.container { width: 100%; padding: 0 1rem; }

/* Tablet: min-width: 768px */
@media (min-width: 768px) {
    .container { max-width: 720px; margin: 0 auto; }
}

/* Desktop: min-width: 1024px */
@media (min-width: 1024px) {
    .container { max-width: 1200px; }
}
```

### Unidades CSS

| Unidade | Relativo a | Uso comum |
|---------|-----------|-----------|
| `px` | pixel fixo | bordas, sombras |
| `rem` | font-size do root (16px) | tamanhos de fonte |
| `em` | font-size do pai | padding/margin proporcional |
| `%` | elemento pai | larguras |
| `vw/vh` | viewport | hero sections, modals |
| `clamp(min, val, max)` | fluido | tipografia responsiva |

---

## Dicas finais

> 💡 **Prefira `rem` para fontes** — é mais acessível e respeita as preferências do usuário.

> 💡 **Sempre use `box-sizing: border-box`** no reset — evita surpresas de layout.

> 💡 **Declare variáveis no `:root`** para qualquer cor ou espaçamento que use mais de uma vez.

> 💡 **Mobile-first** é a abordagem correta: escreva CSS para telas pequenas primeiro, depois adicione `@media (min-width: ...)` para telas maiores.
