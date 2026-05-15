#!/usr/bin/env python3
"""Autocorreção — M1: CSS Fundamentos | APW 2026 — 2T"""
import re, sys
from pathlib import Path

GREEN="\033[92m"; RED="\033[91m"; YELLOW="\033[93m"; BLUE="\033[94m"; BOLD="\033[1m"; RESET="\033[0m"
OK=f"{GREEN}✔{RESET}"; FAIL=f"{RED}✘{RESET}"
score=0; total=0; results={}

def read(p): return Path(p).read_text(encoding="utf-8", errors="ignore") if Path(p).exists() else None
def rl(p): return (read(p) or "").lower()
def c(text, pat, f=re.IGNORECASE|re.DOTALL): return bool(re.search(pat, text or "", f))
def n(text, pat, f=re.IGNORECASE|re.DOTALL): return len(re.findall(pat, text or "", f))
def check(ex, label, cond, pts=1):
    global score, total; total+=pts; results.setdefault(ex,[]).append((cond,label))
    if cond: score+=pts
    return cond

# Ex01
print(f"\n{BLUE}{BOLD}─── Ex01: Seletores CSS ───{RESET}")
EX="ex01"; h=rl("exercicios/ex01/index.html"); css=rl("exercicios/ex01/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"lang=pt-BR",c(h,r'lang=["\']pt-br["\']'))
check(EX,"charset UTF-8",c(h,r'charset=["\']utf-8["\']'))
check(EX,"meta viewport",c(h,r'<meta[^>]+viewport'))
check(EX,"CSS externo",c(h,r'<link[^>]+rel=["\']stylesheet'))
check(EX,"seletor de tag",c(css,r'^\s*(h[1-6]|p|body|div)\s*\{',re.MULTILINE))
check(EX,"seletor de classe",c(css,r'\.[a-z][\w-]*\s*\{'))
check(EX,"seletor de id",c(css,r'#[a-z][\w-]*\s*\{'))
check(EX,"color ou background",c(css,r'(color|background)\s*:'))
check(EX,"font-size definido",c(css,r'font-size\s*:'))

# Ex02
print(f"\n{BLUE}{BOLD}─── Ex02: Box Model ───{RESET}")
EX="ex02"; h=rl("exercicios/ex02/index.html"); css=rl("exercicios/ex02/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"CSS externo",c(h,r'<link[^>]+rel=["\']stylesheet'))
check(EX,"box-sizing border-box",c(css,r'box-sizing\s*:\s*border-box'))
check(EX,"margin",c(css,r'margin\s*:'))
check(EX,"padding",c(css,r'padding\s*:'))
check(EX,"border",c(css,r'border\s*:'))
check(EX,"width ou height",c(css,r'(width|height)\s*:'))
check(EX,"reset *",c(css,r'\*\s*\{'))
check(EX,"divs aninhadas",c(h,r'<div[^>]*>[\s\S]*?<div'))
check(EX,"comentário CSS",c(css,r'/\*'))

# Ex03
print(f"\n{BLUE}{BOLD}─── Ex03: Cores e Tipografia ───{RESET}")
EX="ex03"; h=rl("exercicios/ex03/index.html"); css=rl("exercicios/ex03/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"CSS externo",c(h,r'<link[^>]+rel=["\']stylesheet'))
check(EX,"variável CSS",c(css,r'--[\w-]+\s*:'))
check(EX,"var() usado",c(css,r'var\s*\(--'))
check(EX,":root definido",c(css,r':root\s*\{'))
check(EX,"font-family",c(css,r'font-family\s*:'))
check(EX,"Google Fonts",c(css,r'(@import|fonts\.googleapis)'))
check(EX,"line-height",c(css,r'line-height\s*:'))
check(EX,"text-align",c(css,r'text-align\s*:'))
check(EX,"2+ vars de cor",n(css,r'--[\w-]+\s*:\s*(#|rgb)')>=2)

# Ex04
print(f"\n{BLUE}{BOLD}─── Ex04: Pseudo-classes ───{RESET}")
EX="ex04"; h=rl("exercicios/ex04/index.html"); css=rl("exercicios/ex04/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"CSS externo",c(h,r'<link[^>]+rel=["\']stylesheet'))
check(EX,":hover",c(css,r':hover\s*\{'))
check(EX,":focus",c(css,r':focus\s*\{'))
check(EX,"::before/::after",c(css,r'::(before|after)\s*\{'))
check(EX,"transition",c(css,r'transition\s*:'))
check(EX,":nth-child/:first-child",c(css,r':(nth-child|first-child|last-child)'))
check(EX,"cursor: pointer",c(css,r'cursor\s*:\s*pointer'))
check(EX,"elementos interativos",c(h,r'<(button|a|input)'))
check(EX,"content em pseudo",c(css,r'content\s*:'))

# Ex05
print(f"\n{BLUE}{BOLD}─── Ex05: Display e Position ───{RESET}")
EX="ex05"; h=rl("exercicios/ex05/index.html"); css=rl("exercicios/ex05/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"CSS externo",c(h,r'<link[^>]+rel=["\']stylesheet'))
check(EX,"display block/inline",c(css,r'display\s*:\s*(block|inline|inline-block)'))
check(EX,"position relative",c(css,r'position\s*:\s*relative'))
check(EX,"position absolute",c(css,r'position\s*:\s*absolute'))
check(EX,"top/left/right/bottom",c(css,r'(top|left|right|bottom)\s*:'))
check(EX,"z-index",c(css,r'z-index\s*:'))
check(EX,"overflow",c(css,r'overflow\s*:'))
check(EX,"3+ divs",n(h,r'<div')>=3)
check(EX,"position fixed/sticky",c(css,r'position\s*:\s*(fixed|sticky)'))

# Ex06
print(f"\n{BLUE}{BOLD}─── Ex06: Unidades CSS ───{RESET}")
EX="ex06"; h=rl("exercicios/ex06/index.html"); css=rl("exercicios/ex06/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"meta viewport",c(h,r'<meta[^>]+viewport'))
check(EX,"rem",c(css,r'\d+\.?\d*rem'))
check(EX,"em",c(css,r'\d+\.?\d*em\b'))
check(EX,"%",c(css,r'\d+\.?\d*%'))
check(EX,"vw/vh",c(css,r'\d+\.?\d*(vw|vh)'))
check(EX,"max-width",c(css,r'max-width\s*:'))
check(EX,"@media",c(css,r'@media'))
check(EX,"min-width na media",c(css,r'@media[^{]+min-width'))
check(EX,"clamp()/min()/max()",c(css,r'(clamp|min|max)\s*\('))

# Ex07
print(f"\n{BLUE}{BOLD}─── Ex07: Backgrounds ───{RESET}")
EX="ex07"; h=rl("exercicios/ex07/index.html"); css=rl("exercicios/ex07/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"CSS externo",c(h,r'<link[^>]+rel=["\']stylesheet'))
check(EX,"background-color",c(css,r'background-color\s*:'))
check(EX,"linear-gradient",c(css,r'linear-gradient\s*\('))
check(EX,"background-image",c(css,r'background-image\s*:'))
check(EX,"background-size cover",c(css,r'background-size\s*:\s*cover'))
check(EX,"background-position",c(css,r'background-position\s*:'))
check(EX,"border-radius",c(css,r'border-radius\s*:'))
check(EX,"box-shadow",c(css,r'box-shadow\s*:'))
check(EX,"opacity/rgba",c(css,r'(opacity\s*:|rgba\s*\()'))

# Ex08
print(f"\n{BLUE}{BOLD}─── Ex08: Animações CSS ───{RESET}")
EX="ex08"; h=rl("exercicios/ex08/index.html"); css=rl("exercicios/ex08/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"CSS externo",c(h,r'<link[^>]+rel=["\']stylesheet'))
check(EX,"transform translate",c(css,r'transform\s*:[^;]*translate'))
check(EX,"transform rotate",c(css,r'transform\s*:[^;]*rotate'))
check(EX,"transform scale",c(css,r'transform\s*:[^;]*scale'))
check(EX,"@keyframes",c(css,r'@keyframes\s+\w+'))
check(EX,"animation",c(css,r'animation(-name)?\s*:'))
check(EX,"duration",c(css,r'\d+\.?\d*s\b'))
check(EX,"transition",c(css,r'transition\s*:'))
check(EX,"infinite/iteration",c(css,r'(animation-iteration|infinite)'))

# Ex09
print(f"\n{BLUE}{BOLD}─── Ex09: Multi-column ───{RESET}")
EX="ex09"; h=rl("exercicios/ex09/index.html"); css=rl("exercicios/ex09/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"CSS externo",c(h,r'<link[^>]+rel=["\']stylesheet'))
check(EX,"column-count/columns",c(css,r'column(s|-count)\s*:'))
check(EX,"column-gap",c(css,r'column-gap\s*:'))
check(EX,"column-rule",c(css,r'column-rule\s*:'))
check(EX,"float",c(css,r'float\s*:\s*(left|right)'))
check(EX,"clear",c(css,r'clear\s*:'))
check(EX,"tag semântica",c(h,r'<(article|section|aside|main)'))
check(EX,"text-overflow ellipsis",c(css,r'text-overflow\s*:\s*ellipsis'))
check(EX,"white-space nowrap",c(css,r'white-space\s*:\s*nowrap'))

# Ex10
print(f"\n{BLUE}{BOLD}─── Ex10: Mini-Site Completo ───{RESET}")
EX="ex10"; h=rl("exercicios/ex10/index.html"); css=rl("exercicios/ex10/estilo.css")
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"lang=pt-BR",c(h,r'lang=["\']pt-br["\']'))
check(EX,"meta viewport",c(h,r'<meta[^>]+viewport'))
check(EX,"<header>",c(h,r'<header'))
check(EX,"<nav>",c(h,r'<nav'))
check(EX,"<main>",c(h,r'<main'))
check(EX,"<footer>",c(h,r'<footer'))
check(EX,":root com variáveis",c(css,r':root\s*\{'))
check(EX,"@media",c(css,r'@media'))
check(EX,"box-sizing border-box",c(css,r'box-sizing\s*:\s*border-box'))

# Projeto BPL
print(f"\n{BLUE}{BOLD}─── Projeto BPL: Farmácia Saúde & Vida ───{RESET}")
EX="projeto"; h=rl("index.html"); css=rl("estilo.css")
check(EX,"index.html existe",Path("index.html").exists())
check(EX,"estilo.css existe",Path("estilo.css").exists())
check(EX,"DOCTYPE html5",c(h,r'<!doctype\s+html'))
check(EX,"lang=pt-BR",c(h,r'lang=["\']pt-br["\']'))
check(EX,"meta viewport",c(h,r'<meta[^>]+viewport'))
check(EX,"título farmácia",c(h,r'farm[aá]cia|sa[uú]de|vida'))
check(EX,"header com nav",c(h,r'<header[\s\S]*?<nav'))
check(EX,"seção hero/banner",c(h,r'(hero|banner|destaque)'))
check(EX,"serviços/produtos",c(h,r'(servi[cç]o|produto|rem[eé]dio)'))
check(EX,"contato/footer",c(h,r'(contato|footer)'))
check(EX,":root com variáveis",c(css,r':root\s*\{'))
check(EX,"3+ vars de cor",n(css,r'--[\w-]+\s*:\s*(#|rgb)')>=3)
check(EX,"box-sizing border-box",c(css,r'box-sizing\s*:\s*border-box'))
check(EX,"font-family",c(css,r'font-family\s*:'))
check(EX,"@media",c(css,r'@media'))
check(EX,":hover",c(css,r':hover\s*\{'))
check(EX,"alt em imagens",not c(h,r'<img(?![^>]+alt=)[^>]*>'))
check(EX,"sem CSS inline",not c(h,r'\bstyle\s*='))
check(EX,"3+ seções",n(h,r'<section')>=3 or n(h,r'<div[^>]+class')>=5)
check(EX,"footer presente",c(h,r'<footer'))

# Relatório
print(f"\n{'='*60}\n{BOLD}RELATÓRIO — M1: CSS Fundamentos{RESET}\n{'='*60}")
for ex, checks in results.items():
    passed=sum(1 for ok,_ in checks if ok); tot=len(checks)
    bar="█"*passed+"░"*(tot-passed)
    status=OK if passed==tot else (YELLOW+"~"+RESET if passed>=tot*0.7 else FAIL)
    print(f"  {status} {ex.upper().ljust(8)} [{bar}] {passed}/{tot}")
pct=round(score/total*100) if total else 0
print(f"\n{'='*60}\n  TOTAL: {score}/{total} ({pct}%)")
if pct>=70: print(f"  {GREEN}{BOLD}✔ APROVADO{RESET}"); sys.exit(0)
else: print(f"  {RED}{BOLD}✘ REPROVADO — mínimo 70%{RESET}"); sys.exit(1)
