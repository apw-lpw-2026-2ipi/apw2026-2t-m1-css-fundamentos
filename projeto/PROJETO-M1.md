# PROJETO-M1 — Landing Page da Farmácia Saúde & Vida

## Contexto do cliente

**Empresa:** Farmácia Saúde & Vida  
**Localização:** Rua das Palmeiras, 142 — Centro, Aracruz-ES  
**Ramo:** Farmácia e drogaria independente  

---

## Briefing (em primeira pessoa do cliente)

*"Olá! Sou o Marcos Henrique, dono da Farmácia Saúde & Vida aqui em Aracruz. Temos 15 anos no mercado e muitos clientes fiéis, mas nossa presença online é quase zero — só temos um número de WhatsApp.*

*Preciso de uma landing page bonita que apresente nossa farmácia, mostre os serviços que oferecemos (aferição de pressão, teste de glicemia, manipulação, entrega em domicílio), e tenha uma seção de contato. Quero algo limpo e profissional, que transmita confiança.*

*Minha cor favorita é o verde, porque remete à saúde. Gosto de sites que sejam fáceis de ler, com boa tipografia. Ah, e precisa funcionar bem no celular, porque a maioria dos meus clientes acessa pelo WhatsApp.*"

---

## Requisitos funcionais

- [ ] **Header:** logo (pode ser texto estilizado), nome da farmácia, navegação com links
- [ ] **Seção Hero:** banner de boas-vindas com fundo gradiente ou imagem, slogan
- [ ] **Seção Serviços:** pelo menos 4 serviços em cards (aferição, teste glicemia, manipulação, entrega)
- [ ] **Seção Sobre:** breve história e missão da farmácia
- [ ] **Seção Contato:** endereço, telefone, horário de funcionamento, link WhatsApp
- [ ] **Footer:** copyright e redes sociais

---

## Restrições técnicas do M1

⚠️ **Somente CSS puro, sem frameworks.** Não é permitido usar Flexbox, Grid, ou JavaScript.

- ✅ Seletores, pseudo-classes, pseudo-elementos
- ✅ Box model, posicionamento, display
- ✅ Variáveis CSS no `:root`
- ✅ Tipografia, cores, backgrounds
- ✅ Animações e transições CSS
- ✅ Media queries (mobile-first)
- ❌ Flexbox ou Grid (somente no M2/M3)
- ❌ JavaScript

---

## Entregas por aula

| Aula | Entrega | Commit sugerido |
|------|---------|-----------------|
| 1 | HTML estruturado (todas as seções sem CSS) | `feat(m1): estrutura html da landing page` |
| 2 | CSS base: variáveis, reset, tipografia, cores | `feat(m1): sistema de design e tipografia` |
| 3 | Seções Hero e Serviços estilizadas | `feat(m1): hero e cards de serviços` |
| 4 | Responsividade + polish final | `feat(m1): responsividade e ajustes finais` |

---

## Estrutura de arquivos esperada

```
(raiz do repositório do aluno)
├── index.html    ← landing page completa
└── estilo.css    ← todos os estilos
```

---

## Rubrica de avaliação (100 pontos)

| Critério | Peso |
|----------|------|
| HTML semântico (header, main, footer, section) | 10 pts |
| CSS com variáveis no `:root` | 10 pts |
| Seção Hero com gradiente ou background decorativo | 10 pts |
| Cards de serviços com box model correto | 15 pts |
| Tipografia consistente (font-family, line-height) | 10 pts |
| Pseudo-classes (:hover, :focus) | 10 pts |
| Responsividade com @media (funciona no celular) | 15 pts |
| Identidade visual da farmácia (cores verdes, profissional) | 10 pts |
| Git: mínimo 4 commits com mensagens descritivas | 10 pts |

**Total: 100 pontos — mínimo para aprovação: 70 pts**
