# -*- coding: utf-8 -*-
"""
Compilador Editorial de E-book A4 (HTML + PDF) a partir da fonte única do curso:
  - scripts/course_slides_data.py (SLIDES_DATA)
  - scripts/course_svg_assets.py (ilustrações vetoriais)

Gera um e-book completo em formato PDF A4 Editorial (ideal para Hotmart, Kiwify,
leitura em computador/tablet e impressão), SEM quizzes e SEM certificado,
convertendo os 6 cenários práticos em quadros de "Estudo de Caso Comentado"
acompanhados de Planos de Ação práticos, Guia de Bolso e Glossário.

Uso:
    python scripts/compile_ebook.py
"""

import html
import os
import re
import shutil
import subprocess
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
EBOOK_DIR = os.path.join(PROJECT_ROOT, "ebook")
HTML_OUT = os.path.join(EBOOK_DIR, "ebook-editorial.html")
PDF_OUT = os.path.join(EBOOK_DIR, "Como-Investir-e-Gerenciar-o-Seu-Dinheiro-Ebook.pdf")

sys.path.insert(0, SCRIPT_DIR)
from course_slides_data import SLIDES_DATA
from course_svg_assets import get_svg_generic, get_svg_slide_1


# =============================================================================
# METADADOS EDITORIAIS DOS 6 MÓDULOS
# =============================================================================
MODULES_META = [
    {
        "id": 1,
        "num": "01",
        "short": "Mentalidade Financeira",
        "title": "Mentalidade Financeira & O Jogo do Dinheiro",
        "lead": (
            "Antes de escolher qualquer título, ação ou corretora, é preciso ajustar o "
            "sistema operacional que governa suas decisões diárias. Neste módulo, você "
            "entenderá por que renda alta não garante riqueza, como os juros compostos "
            "operam e como blindar o seu fluxo de caixa desde o primeiro dia."
        ),
        "accent": "#059669",
        "lesson_slides": [2, 3, 4, 5, 6],
        "case_slide": 7,
        "checklist": [
            "Liste seus gastos mensais e identifique ao menos dois passivos que podem ser reduzidos ou substituídos.",
            "Separe sua renda no Sistema dos 3 Potes (50% Presente, 30% Paz & Sonhos, 20% Liberdade) sem misturar contas.",
            "Verifique tarifas bancárias no extrato e solicite a Conta de Serviços Essenciais gratuita (Resolução BC nº 3.919).",
            "Adote a Regra das 48 Horas para qualquer compra não essencial acima de R$ 100."
        ],
    },
    {
        "id": 2,
        "num": "02",
        "short": "Orçamento & Reserva",
        "title": "Orçamento sem Neura, Faxina & Reserva Anti-Crise",
        "lead": (
            "Organizar a vida financeira não exige planilhas complexas nem abrir mão de viver "
            "o presente. Aqui você aprende o método 50/30/20 simplificado, faz uma faxina nos "
            "vazamentos invisíveis, domina o cartão de crédito, elimina dívidas caras e constrói "
            "o airbag patrimonial da sua Reserva de Emergência."
        ),
        "accent": "#0891b2",
        "lesson_slides": [8, 9, 10, 11, 12],
        "case_slide": 13,
        "checklist": [
            "Revise as últimas 3 faturas do cartão e cancele assinaturas, streamings ou serviços sem uso real.",
            "Ligue para sua operadora de internet e celular para renegociar o plano pela tabela atual de novos clientes.",
            "Se houver dívidas caras, liste todas da menor para a maior e inicie o Método Bola de Neve antes de investir em ações.",
            "Calcule seu custo de vida essencial e estruture sua Reserva de Emergência (3–6 meses CLT; 6–12 meses PJ) em liquidez diária."
        ],
    },
    {
        "id": 3,
        "num": "03",
        "short": "Renda Fixa Inteligente",
        "title": "Renda Fixa Inteligente & O Fim da Poupança",
        "lead": (
            "Deixar seu dinheiro parado na poupança é pagar caro pela comodidade. Neste módulo, "
            "você decifra o Tesouro Direto (Selic, IPCA+ e Prefixado), compara CDBs, LCIs e LCAs "
            "pelo rendimento líquido real, entende os limites do FGC e aprende a montar uma "
            "Escada de Vencimentos profissional."
        ),
        "accent": "#2563eb",
        "lesson_slides": [14, 15, 16, 17, 18],
        "case_slide": 19,
        "checklist": [
            "Migre valores parados na caderneta de poupança para Tesouro Selic ou CDB de liquidez diária a partir de 100% do CDI.",
            "Compare sempre o rendimento líquido (após a tabela regressiva de IR de 22,5% a 15%) entre CDB e LCI/LCA isentos.",
            "Mantenha aplicações em bancos privados abaixo de R$ 200 mil por instituição para preservar folga no teto de R$ 250 mil do FGC.",
            "Planeje uma Escada de Vencimentos (Bond Ladder) escalonando prazos de 1, 2, 3 e 4+ anos conforme seus objetivos."
        ],
    },
    {
        "id": 4,
        "num": "04",
        "short": "Ações, Dividendos & FIIs",
        "title": "Renda Variável: Ações de Valor, Dividendos & FIIs",
        "lead": (
            "A Bolsa de Valores não é um cassino — é o ambiente onde você se torna sócio de "
            "empresas lucrativas e imóveis de alto padrão. Aprenda a gerar renda mensal isenta "
            "com Fundos Imobiliários, aplicar o filtro BESST em setores perenes e dominar sua "
            "psicologia nos momentos de queda."
        ),
        "accent": "#059669",
        "lesson_slides": [20, 21, 22, 23, 24],
        "case_slide": 25,
        "checklist": [
            "Estude ao menos 3 empresas sólidas dentro dos setores perenes do filtro BESST (Bancos, Energia, Saneamento, Seguros e Telecom).",
            "Analise 2 a 3 Fundos Imobiliários consolidados (equilibrando Tijolo e Papel) para iniciar fluxo mensal de proventos isentos.",
            "Defina critérios objetivos de preço-teto e histórico de dividendos antes de comprar, ignorando promessas de Day Trade.",
            "Reinvista integralmente os dividendos e rendimentos recebidos para acelerar o efeito bola de neve."
        ],
    },
    {
        "id": 5,
        "num": "05",
        "short": "Criptoativos & Bitcoin",
        "title": "Criptoativos, Bitcoin & A Nova Fronteira Digital",
        "lead": (
            "Sem fanatismo e sem preconceito: aqui você compreende a tese econômica da escassez "
            "dos 21 milhões de Bitcoins, aprende a blindar-se de pirâmides e memecoins, domina "
            "custódia segura (Seed Phrase e Cold Wallets) e aplica compras recorrentes (DCA) "
            "dentro da regra prudente de 2% a 5% do portfólio."
        ),
        "accent": "#d97706",
        "lesson_slides": [26, 27, 28, 29, 30],
        "case_slide": 31,
        "checklist": [
            "Estabeleça previamente o limite prudente de 2% a 5% da carteira para exposição assimétrica em criptoativos.",
            "Utilize compras recorrentes programadas (DCA) com valor fixo periódico, eliminando a ansiedade de prever gráficos.",
            "Guarde suas 12 ou 24 palavras-semente (Seed Phrase) exclusivamente offline (papel ou chapa metálica), nunca em nuvem ou fotos.",
            "Recuse imediatamente qualquer proposta de 'rendimento fixo mensal/diário' em cripto e priorize autocustódia para valores relevantes."
        ],
    },
    {
        "id": 6,
        "num": "06",
        "short": "Carteira Blindada & Liberdade",
        "title": "A Carteira Blindada, Rebalanceamento & Liberdade",
        "lead": (
            "É hora de unir todas as peças em um sistema que atravessa qualquer estação econômica. "
            "Você conhecerá o princípio All-Weather de Ray Dalio, a internacionalização em dólar "
            "e S&P 500, o cálculo exato do seu Número da Liberdade (Regra dos 4%), o rebalanceamento "
            "em 15 minutos e os 5 Mandamentos da Riqueza Duradoura."
        ),
        "accent": "#4f46e5",
        "lesson_slides": [32, 33, 34, 35, 36],
        "case_slide": 37,
        "checklist": [
            "Calcule o seu Número da Liberdade Financeira multiplicando seu custo de vida anual desejado por 25 a 30 (Regra dos 4%).",
            "Defina no papel suas porcentagens-alvo por classe (ex.: 45% Renda Fixa, 25% Ações, 15% FIIs, 10% Global/Dólar, 5% Cripto).",
            "Inicie gradualmente a internacionalização do patrimônio visando de 15% a 30% em ativos dolarizados (como ETFs de S&P 500).",
            "Separe 15 minutos por mês para direcionar o novo aporte sempre à classe mais abaixo da meta, rebalanceando sem girar a carteira."
        ],
    },
]


# =============================================================================
# ADAPTAÇÃO EDITORIAL DOS 6 CENÁRIOS (DE QUIZ PARA ESTUDO DE CASO COMENTADO)
# =============================================================================
CASE_STUDY_ANALYSIS = {
    1: {
        "subtitle": "Aplicando a mentalidade de investidor diante da tentação imediata do dinheiro extra na conta.",
        "analysis": (
            "O segredo dos grandes investidores está no <strong>equilíbrio emocional inteligente</strong>. "
            "Gastar todo o dinheiro extra por impulso — ou pior, parcelar compras contando com aumentos "
            "futuros — mantém você preso na corrida dos ratos. Por outro lado, o radicalismo de nunca "
            "celebrar nenhuma conquista gera frustração acumulada e costuma terminar em recaídas "
            "compulsivas. Reservar de 10% a 15% para comemorar sacia sua mente, enquanto os 85% "
            "restantes trabalham em silêncio para comprar a sua liberdade real."
        ),
    },
    2: {
        "subtitle": "Como um investidor preparado atravessa a clássica 'Lei de Murphy' sem contrair dívidas caras.",
        "analysis": (
            "Essa é a função exclusiva e sagrada da <strong>Reserva de Emergência</strong>: transformar "
            "o que seria uma catástrofe financeira e emocional — ou um empréstimo bancário com juros "
            "abusivos — em um simples contratempo resolvido em minutos. Não tenha receio nem culpa ao "
            "acionar sua reserva diante de imprevistos genuínos, pois ela existe exatamente para isso. "
            "Resolvido o problema, basta direcionar parte dos próximos aportes para recompô-la com serenidade."
        ),
    },
    3: {
        "subtitle": "Como proteger seu patrimônio quando o banco oferece produtos criados para bater metas comerciais.",
        "analysis": (
            "Recusar esse tipo de abordagem protege você de um dos maiores ralos silenciosos do "
            "sistema bancário brasileiro. <strong>Título de Capitalização não é investimento</strong>: "
            "trata-se de uma espécie de rifa cara que rende menos que a poupança e permite que a "
            "inflação corroa seu poder de compra ao longo dos anos. Lembre-se sempre de um princípio "
            "prático: o gerente tem metas comerciais a cumprir pela agência; quem precisa defender "
            "as metas do seu futuro é você."
        ),
    },
    4: {
        "subtitle": "Mantendo a frieza comportamental e o foco nos fundamentos em um dia de pânico na Bolsa.",
        "analysis": (
            "As cotações oscilam diariamente movidas por histeria coletiva e manchetes alarmistas, mas "
            "o valor real de empresas sólidas depende de <strong>faturamento, lucros recorrentes e "
            "geração de caixa</strong>. Uma crise política momentânea não faz as pessoas pararem de "
            "acender a luz ou usar serviços essenciais. Enquanto a manada amadora vende no desespero "
            "e realiza prejuízo definitivo, o investidor disciplinado aproveita quedas irracionais "
            "para acumular excelentes negócios com desconto."
        ),
    },
    5: {
        "subtitle": "Reconhecendo na hora os sinais clássicos de pirâmides financeiras e falsas moedas milagrosas.",
        "analysis": (
            "No mercado financeiro legítimo simplesmente <strong>não existe retorno fixo garantido "
            "de 4% ao dia</strong> — em juros compostos, essa promessa ultrapassaria 100.000% ao ano "
            "e é matematicamente insustentável. Retorno fixo em mercado volátil, links de recrutamento "
            "e senso artificial de urgência formam a assinatura clássica de esquema Ponzi. Criptoativos "
            "sérios dispensam promessas fáceis: mantenha o foco disciplinado em projetos consolidados "
            "(como Bitcoin e Ethereum) sob custódia própria."
        ),
    },
    6: {
        "subtitle": "Distribuindo um capital relevante entre classes descorrelacionadas com precisão estratégica.",
        "analysis": (
            "Alocar um valor expressivo entre classes que se complementam — combinando <strong>proteção "
            "contra a inflação</strong> (IPCA+), <strong>renda passiva mensal</strong> (Ações de "
            "Dividendos e FIIs), <strong>blindagem em moeda forte</strong> (ETFs Globais) e "
            "<strong>assimetria tecnológica controlada</strong> (Bitcoin) — é a arquitetura usada "
            "pelos grandes patrimônios duradouros. Dessa forma, nenhum cenário adverso isolado derruba "
            "seu plano e cada parcela do capital cumpre um papel claro na sua independência."
        ),
    },
}


# =============================================================================
# COMPLEMENTAÇÃO EDITORIAL DA LIÇÃO 30 (SLIDE 36: OS 5 MANDAMENTOS COMPLETOS)
# Mantém 100% das ideias originais do Slide 36, desdobrando em 5 itens coerentes.
# =============================================================================
FIVE_COMMANDMENTS_CARDS = [
    {
        "num": "01",
        "icon": "emerald",
        "title": "Gaste Menos do que Ganha",
        "desc": (
            "Não existe fórmula mágica nem prosperidade sustentável sem superávit financeiro "
            "mensal. Mantenha seu padrão de vida sempre um degrau abaixo da sua renda para "
            "que sobre oxigênio todos os meses."
        ),
    },
    {
        "num": "02",
        "icon": "cyan",
        "title": "Pague-se Primeiro e Aporte Todo Mês",
        "desc": (
            "Transforme o aporte mensal em um compromisso inegociável, tão sagrado quanto "
            "sua conta de luz ou moradia. Envie a parcela do seu futuro para a corretora no "
            "dia em que a renda entra na conta."
        ),
    },
    {
        "num": "03",
        "icon": "rose",
        "title": "Fuja de Promessas Fáceis e Atalhos",
        "desc": (
            "Se alguém oferecer ganhos rápidos, garantidos e fora da realidade, corra na "
            "direção oposta. Preservar o capital conquistado com esforço vem sempre antes "
            "de perseguir fórmulas milagrosas."
        ),
    },
    {
        "num": "04",
        "icon": "blue",
        "title": "Respeite o Tempo e os Juros Compostos",
        "desc": (
            "Deixe os juros compostos trabalharem com paciência ao longo dos anos e décadas. "
            "A constância vence a pressa: quem respeita o tempo colhe crescimento exponencial "
            "e nunca é traído por ele."
        ),
    },
    {
        "num": "05",
        "icon": "amber",
        "title": "Diversifique e Proteja Sua Paz de Espírito",
        "desc": (
            "Nunca coloque todos os ovos em uma única cesta. Combine Renda Fixa, Imóveis, "
            "Ações e Moeda Forte. A verdadeira riqueza é construir patrimônio sólido e conseguir "
            "deitar a cabeça no travesseiro e dormir com tranquilidade."
        ),
    },
]


# =============================================================================
# SVGs EXCLUSIVOS ADICIONAIS PARA O E-BOOK (EVITANDO REPETIÇÃO E ALINHANDO 5 MANDAMENTOS)
# =============================================================================
def get_ebook_svg_cdb_lci_lca(badge_text):
    """Ilustração dedicada para Lição 13 (Slide 16: CDB, LCI e LCA)."""
    return f'''<svg viewBox="0 0 500 400" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <radialGradient id="glow-cdblci" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#06b6d4" stop-opacity="0.22" />
          <stop offset="100%" stop-color="#06b6d4" stop-opacity="0" />
        </radialGradient>
      </defs>
      <circle cx="250" cy="195" r="150" fill="url(#glow-cdblci)" />
      <!-- CDB Card -->
      <rect x="95" y="125" width="135" height="145" rx="12" fill="#0f172a" stroke="#06b6d4" stroke-width="2.5"/>
      <text x="162" y="160" fill="#06b6d4" font-size="18" font-weight="900" text-anchor="middle" font-family="sans-serif">CDB</text>
      <line x1="115" y1="175" x2="210" y2="175" stroke="#334155" stroke-width="1.5"/>
      <text x="162" y="200" fill="#e2e8f0" font-size="11" font-weight="700" text-anchor="middle" font-family="sans-serif">IR Regressivo</text>
      <text x="162" y="218" fill="#94a3b8" font-size="10" font-weight="600" text-anchor="middle" font-family="sans-serif">22,5% até 15%</text>
      <rect x="118" y="232" width="88" height="22" rx="6" fill="rgba(6,182,212,0.16)" stroke="#06b6d4" stroke-width="1"/>
      <text x="162" y="247" fill="#67e8f9" font-size="9.5" font-weight="800" text-anchor="middle" font-family="sans-serif">100%+ do CDI</text>
      <!-- VS badge -->
      <circle cx="250" cy="197" r="18" fill="#1e293b" stroke="#f59e0b" stroke-width="2"/>
      <text x="250" y="201" fill="#f59e0b" font-size="11" font-weight="900" text-anchor="middle" font-family="sans-serif">VS</text>
      <!-- LCI/LCA Card -->
      <rect x="270" y="125" width="135" height="145" rx="12" fill="#0f172a" stroke="#10b981" stroke-width="2.5"/>
      <text x="337" y="160" fill="#10b981" font-size="17" font-weight="900" text-anchor="middle" font-family="sans-serif">LCI &amp; LCA</text>
      <line x1="290" y1="175" x2="385" y2="175" stroke="#334155" stroke-width="1.5"/>
      <text x="337" y="200" fill="#34d399" font-size="11" font-weight="800" text-anchor="middle" font-family="sans-serif">0% Imposto (PF)</text>
      <text x="337" y="218" fill="#94a3b8" font-size="10" font-weight="600" text-anchor="middle" font-family="sans-serif">Imóveis &amp; Agro</text>
      <rect x="281" y="232" width="112" height="22" rx="6" fill="rgba(16,185,129,0.16)" stroke="#10b981" stroke-width="1"/>
      <text x="337" y="246.5" fill="#6ee7b7" font-size="8.6" font-weight="800" text-anchor="middle" font-family="sans-serif">Rendimento Líquido</text>
      <!-- Badge inferior -->
      <g transform="translate(250, 330)">
        <rect x="-118" y="-12" width="236" height="24" rx="12" fill="rgba(15,23,42,0.9)" stroke="#10b981" stroke-width="1.2" />
        <text x="0" y="4" fill="#34d399" font-size="10" font-weight="700" text-anchor="middle" letter-spacing="1" font-family="sans-serif">{html.escape(badge_text)}</text>
      </g>
    </svg>'''


def get_ebook_svg_five_commandments(badge_text):
    """Ilustração atualizada para Lição 30 (Slide 36) exibindo todos os 5 mandamentos."""
    return f'''<svg viewBox="0 0 500 400" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <radialGradient id="glow-cmd5" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#f59e0b" stop-opacity="0.22" />
          <stop offset="100%" stop-color="#f59e0b" stop-opacity="0" />
        </radialGradient>
      </defs>
      <circle cx="250" cy="195" r="150" fill="url(#glow-cmd5)" />
      <rect x="165" y="102" width="170" height="190" rx="12" fill="#0f172a" stroke="#f59e0b" stroke-width="2.5"/>
      <text x="250" y="132" fill="#fbbf24" font-size="11.5" font-weight="900" text-anchor="middle" letter-spacing="1" font-family="sans-serif">OS 5 MANDAMENTOS</text>
      <line x1="185" y1="142" x2="315" y2="142" stroke="#334155" stroke-width="1.2"/>
      <text x="250" y="166" fill="#34d399" font-size="11.5" font-weight="800" text-anchor="middle" font-family="sans-serif">I. Gaste Menos</text>
      <text x="250" y="191" fill="#38bdf8" font-size="11.5" font-weight="800" text-anchor="middle" font-family="sans-serif">II. Aporte Todo Mês</text>
      <text x="250" y="216" fill="#fb7185" font-size="11.5" font-weight="800" text-anchor="middle" font-family="sans-serif">III. Sem Atalhos</text>
      <text x="250" y="241" fill="#a78bfa" font-size="11.5" font-weight="800" text-anchor="middle" font-family="sans-serif">IV. Tempo &amp; Juros</text>
      <text x="250" y="266" fill="#fbbf24" font-size="11.5" font-weight="800" text-anchor="middle" font-family="sans-serif">V. Diversifique</text>
      <g transform="translate(250, 330)">
        <rect x="-118" y="-12" width="236" height="24" rx="12" fill="rgba(15,23,42,0.9)" stroke="#10b981" stroke-width="1.2" />
        <text x="0" y="4" fill="#34d399" font-size="10" font-weight="700" text-anchor="middle" letter-spacing="1" font-family="sans-serif">{html.escape(badge_text)}</text>
      </g>
    </svg>'''


# =============================================================================
# AUXILIARES DE LIMPEZA EDITORIAL
# =============================================================================
def strip_trailing_question(scenario_text):
    """Remove a frase interrogativa final do cenário de quiz para leitura editorial."""
    text = scenario_text.strip()
    # Remove a última sentença terminada em '?' (ex: 'O que você faz?', 'Qual a decisão correta?')
    cleaned = re.sub(r'\s+[^.!?"]+\?\s*$', "", text)
    if cleaned and cleaned[-1] not in ".!\"'”":
        cleaned += "."
    return cleaned


def clean_case_title(raw_title, case_num):
    """Converte 'Quiz 01: Título' em 'Título' limpo para o Estudo de Caso."""
    title = re.sub(r"^Quiz\s*\d+\s*:\s*", "", raw_title, flags=re.IGNORECASE).strip()
    # Remove ponto de interrogação final se houver (ex.: Quiz 06)
    title = title.rstrip("?")
    return title


def ensure_unique_svg_ids(svg_markup, suffix):
    """Evita colisão de IDs de gradientes SVG quando todos os slides coexistem no mesmo HTML."""
    ids = set(re.findall(r'id="([^"]+)"', svg_markup))
    for old_id in ids:
        new_id = f"{old_id}-{suffix}"
        svg_markup = svg_markup.replace(f'id="{old_id}"', f'id="{new_id}"')
        svg_markup = svg_markup.replace(f'url(#{old_id})', f'url(#{new_id})')
    return svg_markup


def tighten_svg_viewbox(svg_markup, new_viewbox="80 80 340 278"):
    """Ajusta o viewBox dos SVGs originais para preencher melhor a moldura editorial sem cortar detalhes."""
    return re.sub(r'viewBox="0 0 500 400"', f'viewBox="{new_viewbox}"', svg_markup, count=1)


def get_lesson_svg(slide, lesson_num):
    """Retorna o SVG da lição com badge atualizado em formato editorial e IDs únicos."""
    snum = slide["slide_num"]
    badge = slide.get("svg_badge", f"LIÇÃO {lesson_num:02d}").replace("AULA", "LIÇÃO")
    if snum == 16:
        svg = get_ebook_svg_cdb_lci_lca(badge)
        svg = tighten_svg_viewbox(svg, "82 95 336 258")
    elif snum == 36:
        svg = get_ebook_svg_five_commandments(badge)
        svg = tighten_svg_viewbox(svg, "110 85 280 268")
    else:
        svg = get_svg_generic(badge, slide.get("svg_icon", "chart"))
        svg = tighten_svg_viewbox(svg, "80 80 340 278")
    return ensure_unique_svg_ids(svg, f"l{lesson_num}")


# =============================================================================
# CÁLCULO DETERMINÍSTICO DE PAGINAÇÃO (GARANTE SUMÁRIO 100% PRECISO)
# =============================================================================
def compute_page_map(slides_by_num):
    """
    Estrutura editorial fixa de 50 páginas A4:
      Pág. 1: Capa Editorial
      Pág. 2: Folha de Rosto & Aviso Legal
      Pág. 3: Apresentação & Como Aproveitar Este Guia
      Pág. 4: Sumário — Parte I (Módulos 01 a 03)
      Pág. 5: Sumário — Parte II (Módulos 04 a 06 + Apêndices)
      Para cada um dos 6 módulos (7 páginas por módulo = 42 páginas, págs. 6 a 47):
        - 1 página de Abertura do Módulo
        - 5 páginas de Lições (1 lição por página)
        - 1 página de Estudo de Caso Comentado + Plano de Ação
      Pág. 48: Guia de Bolso — Números, Tabelas & Alocação Modelo
      Pág. 49: Glossário Essencial do Investidor
      Pág. 50: Encerramento & Contracapa Editorial
    """
    page_num = 6
    lesson_counter = 1
    modules_pages = []

    for mod in MODULES_META:
        mod_entry = {
            "meta": mod,
            "opener_page": page_num,
            "lessons": [],
            "case_page": None,
            "case_slide_obj": slides_by_num[mod["case_slide"]],
        }
        page_num += 1

        for snum in mod["lesson_slides"]:
            mod_entry["lessons"].append({
                "lesson_num": lesson_counter,
                "page": page_num,
                "slide": slides_by_num[snum],
            })
            lesson_counter += 1
            page_num += 1

        mod_entry["case_page"] = page_num
        page_num += 1
        modules_pages.append(mod_entry)

    appendix_pages = {
        "pocket_guide": page_num,
        "glossary": page_num + 1,
        "back_cover": page_num + 2,
        "total_pages": page_num + 2,
    }
    return modules_pages, appendix_pages


# =============================================================================
# GERADORES DE CADA TIPO DE PÁGINA
# =============================================================================
def render_running_header(left_text, right_text="COMO INVESTIR E GERENCIAR O SEU DINHEIRO"):
    return f'''      <header class="running-header">
        <span class="rh-left">{html.escape(left_text)}</span>
        <span class="rh-right">{html.escape(right_text)}</span>
      </header>'''


def render_running_footer(page_num, total_pages):
    return f'''      <footer class="running-footer">
        <span class="rf-brand">Cyber Executive Academy • Versão 1.0</span>
        <span class="rf-page">Página <strong>{page_num:02d}</strong> de {total_pages}</span>
      </footer>'''


def render_cover_page(cover_slide):
    subtitle = cover_slide["subtitle"]
    return f'''  <!-- ==================== PÁGINA 01: CAPA EDITORIAL ==================== -->
  <section class="page page-cover" id="capa">
    <img src="../imagens/hotmart-bg.jpg" alt="" class="cover-bg-img" />
    <div class="cover-spotlight"></div>
    <div class="cover-grid-overlay"></div>
    <div class="cover-vignette"></div>

    <div class="cover-inner">
      <div class="cover-top">
        <div class="cover-badge">
          <span class="cover-badge-dot"></span>
          <span>EDIÇÃO EDITORIAL A4 • VERSÃO 1.0</span>
        </div>
        <div class="cover-eyebrow">GUIA PRÁTICO &amp; EXECUTIVO</div>
        <h1 class="cover-title">
          <span class="ct-emerald">Como Investir e Gerenciar</span><br/>
          <span class="ct-gold">o Seu Dinheiro</span>
        </h1>
        <p class="cover-subtitle">{subtitle}</p>
      </div>

      <div class="cover-emblem-wrap">
        <div class="cover-emblem-halo"></div>
        <div class="logo-circle-frame cover-crest-frame">
          <img src="../imagens/logo-all-solutions-ebook.jpg" alt="All Solutions — Cyber Executive Academy" class="logo-circle-img" />
        </div>
      </div>

      <div class="cover-bottom">
        <div class="cover-quote-box">
          <p class="cover-quote">
            “Não é o quanto você ganha todo mês.<br/>
            <span>É o quanto você investe e multiplica.”</span>
          </p>
          <div class="cover-pillars">
            <span>Mentalidade &amp; Orçamento</span>
            <span class="sep">•</span>
            <span>Renda Fixa Inteligente</span>
            <span class="sep">•</span>
            <span>Ações &amp; FIIs</span>
            <span class="sep">•</span>
            <span>Bitcoin &amp; Carteira Global</span>
          </div>
        </div>

        <div class="cover-footer-meta">
          <div class="cfm-author">CYBER EXECUTIVE ACADEMY</div>
          <div class="cfm-edition">6 Módulos • 30 Lições Ilustradas • 6 Estudos de Caso Comentados</div>
        </div>
      </div>
    </div>
  </section>'''


def render_front_matter_page(total_pages):
    return f'''  <!-- ==================== PÁGINA 02: FOLHA DE ROSTO & AVISO LEGAL ==================== -->
  <section class="page page-interior page-frontmatter" id="folha-de-rosto">
    <div class="fm-top-accent"></div>

    <div class="fm-center-block">
      <div class="logo-circle-frame fm-logo-frame">
        <img src="../imagens/logo-all-solutions-ebook.jpg" alt="All Solutions — Cyber Executive Academy" class="logo-circle-img" />
      </div>
      <div class="fm-publisher">ALL SOLUTIONS • CYBER EXECUTIVE ACADEMY</div>
      <h1 class="fm-title">Como Investir e Gerenciar<br/>o Seu Dinheiro</h1>
      <p class="fm-subtitle">
        Manual Prático de Educação Financeira, Renda Fixa Inteligente, Ações de Valor,
        Fundos Imobiliários, Criptoativos e Alocação Patrimonial Global
      </p>
      <div class="fm-rule"></div>
      <div class="fm-edition-tag">Versão 1.0 • Formato A4 (Digital &amp; Impressão)</div>
    </div>

    <div class="fm-legal-stack">
      <div class="fm-catalog-box">
        <div class="fm-box-title">Ficha Editorial &amp; Direitos Autorais</div>
        <p>
          <strong>Obra:</strong> Como Investir e Gerenciar o Seu Dinheiro — Guia Prático e Executivo<br/>
          <strong>Publicação:</strong> All Solutions • Cyber Executive Academy — Edição Editorial (Versão 1.0)<br/>
          <strong>Escopo:</strong> 6 Módulos • 30 Lições Ilustradas • 6 Estudos de Caso Comentados • Planos de Ação • Guia de Bolso &amp; Glossário<br/>
          <strong>Direitos:</strong> © Cyber Executive Academy (Versão 1.0). Todos os direitos reservados. É proibida a reprodução total ou parcial, distribuição comercial não autorizada ou compartilhamento público sem autorização prévia por escrito. Uso pessoal exclusivo do leitor licenciado.
        </p>
      </div>

      <div class="fm-disclaimer-box">
        <div class="fm-box-title disclaimer">Aviso Legal &amp; Isenção de Responsabilidade</div>
        <p>
          Todo o conteúdo apresentado neste e-book possui caráter <strong>estritamente educacional e informativo</strong>.
          Nenhuma explicação, exemplo numérico, citação de setor, ativo, ticker, classe de investimento ou simulação
          de carteira aqui contida configura oferta, solicitação ou recomendação personalizada de compra, venda ou
          manutenção de valores mobiliários, nos termos da legislação vigente e das normas da Comissão de Valores
          Mobiliários (CVM).
        </p>
        <p style="margin-top: 6px;">
          Investimentos em renda fixa, renda variável, mercados internacionais e criptoativos envolvem riscos e
          oscilações de mercado. Rentabilidade passada não representa garantia de resultados futuros. Cada leitor é
          integralmente responsável por suas decisões financeiras, devendo avaliar seu próprio perfil de risco,
          horizonte de prazo e objetivos patrimoniais antes de aplicar recursos.
        </p>
      </div>
    </div>

    {render_running_footer(2, total_pages)}
  </section>'''


def render_intro_page(cover_slide, total_pages):
    raw_cover_svg = (
        get_svg_slide_1()
        .replace(
            '<rect x="-80" y="-12" width="160" height="24"',
            '<rect x="-132" y="-12" width="264" height="24"',
        )
        .replace(
            "GESTÃO &amp; INVESTIMENTOS 2026",
            "GESTÃO &amp; INVESTIMENTOS • VERSÃO 1.0",
        )
    )
    svg_cover = ensure_unique_svg_ids(
        tighten_svg_viewbox(raw_cover_svg, "85 52 330 288"), "intro"
    )
    return f'''  <!-- ==================== PÁGINA 03: APRESENTAÇÃO ==================== -->
  <section class="page page-interior" id="apresentacao">
    {render_running_header("APRESENTAÇÃO • BEM-VINDO AO E-BOOK")}

    <div class="page-body">
      <div class="lesson-header-block">
        <div class="lesson-pill">INTRODUÇÃO À OBRA</div>
        <h2 class="lesson-title">Como Aproveitar ao Máximo Este Guia Prático</h2>
        <p class="lesson-subtitle">
          {cover_slide["subtitle"]}
        </p>
      </div>

      <div class="intro-prose">
        <p>
          A maioria dos materiais sobre finanças pessoais cai em um de dois extremos: ou são
          complexos demais, recheados de jargões que afastam quem trabalha o dia inteiro, ou são
          superficiais e cheios de promessas irreais. Este e-book foi construído para ocupar o
          exato ponto de equilíbrio entre <strong>clareza imediata</strong> e
          <strong>solidez estratégica</strong>.
        </p>
        <p>
          Organizamos toda a jornada em uma progressão lógica: começamos ajustando a mentalidade
          e estancando os vazamentos do orçamento, construímos a sua Reserva de Emergência,
          eliminamos a perda silenciosa na caderneta de poupança, avançamos para renda passiva
          com Ações e Fundos Imobiliários, tratamos Bitcoin e criptoativos com rigor anti-fraude
          e fechamos com a arquitetura da Carteira Global Blindada.
        </p>
      </div>

      <div class="svg-showcase compact">
        {svg_cover}
      </div>

      <div class="intro-pillars-grid">
        <div class="intro-pillar-card emerald">
          <div class="ipc-num">01</div>
          <div class="ipc-title">30 Lições Diretas ao Ponto</div>
          <p class="ipc-desc">
            Cada lição ocupa uma página completa, estruturada em três pilares objetivos,
            ilustração conceitual e um princípio prático para consulta rápida.
          </p>
        </div>
        <div class="intro-pillar-card amber">
          <div class="ipc-num">02</div>
          <div class="ipc-title">6 Estudos de Caso Comentados</div>
          <p class="ipc-desc">
            Ao final de cada módulo, dilemas reais do cotidiano — do 13º salário ao gerente do
            banco e ao primo no churrasco — analisados com a decisão executiva correta.
          </p>
        </div>
        <div class="intro-pillar-card cyan">
          <div class="ipc-num">03</div>
          <div class="ipc-title">Planos de Ação &amp; Referência</div>
          <p class="ipc-desc">
            Checklists imprimíveis em cada capítulo, um Guia de Bolso com tabelas comparativas
            e um Glossário completo para consultar sempre que precisar.
          </p>
        </div>
      </div>

      <div class="tip-box">
        <div class="tip-icon">★</div>
        <div class="tip-content">
          <strong>Recomendação de Leitura:</strong> Leia um módulo por vez e marque os itens do
          <em>Plano de Ação</em> antes de avançar. Conhecimento financeiro só muda o saldo da sua
          conta quando vira hábito concreto na rotina.
        </div>
      </div>
    </div>

    {render_running_footer(3, total_pages)}
  </section>'''


def render_toc_pages(modules_pages, appendix_pages):
    total_pages = appendix_pages["total_pages"]

    def build_mod_toc_block(mod_entry):
        mod = mod_entry["meta"]
        items_html = ""
        for les in mod_entry["lessons"]:
            lnum = les["lesson_num"]
            ltitle = html.escape(les["slide"]["title"])
            lpage = les["page"]
            items_html += f'''          <a class="toc-row" href="#licao-{lnum:02d}">
            <span class="toc-label"><span class="toc-lnum">Lição {lnum:02d}</span> {ltitle}</span>
            <span class="toc-dots"></span>
            <span class="toc-pnum">{lpage:02d}</span>
          </a>\n'''
        case_title = html.escape(clean_case_title(mod_entry["case_slide_obj"]["title"], mod["id"]))
        cpage = mod_entry["case_page"]
        items_html += f'''          <a class="toc-row toc-case" href="#estudo-caso-{mod['id']:02d}">
            <span class="toc-label"><span class="toc-badge-case">Estudo de Caso {mod['num']}</span> {case_title} + Plano de Ação</span>
            <span class="toc-dots"></span>
            <span class="toc-pnum">{cpage:02d}</span>
          </a>'''

        return f'''      <div class="toc-module-block">
        <a class="toc-mod-header" href="#modulo-{mod['num']}" style="border-left-color: {mod['accent']};">
          <span class="tmh-num" style="background: {mod['accent']};">MÓDULO {mod['num']}</span>
          <span class="tmh-title">{html.escape(mod['title'])}</span>
          <span class="tmh-page">{mod_entry['opener_page']:02d}</span>
        </a>
        <div class="toc-rows">
{items_html}
        </div>
      </div>'''

    # Página 4: Pré-textuais + Módulos 01 a 03
    toc_p1_mods = "\n".join(build_mod_toc_block(m) for m in modules_pages[:3])
    toc_p2_mods = "\n".join(build_mod_toc_block(m) for m in modules_pages[3:])

    page4 = f'''  <!-- ==================== PÁGINA 04: SUMÁRIO (PARTE I) ==================== -->
  <section class="page page-interior" id="sumario">
    {render_running_header("SUMÁRIO • ROTEIRO COMPLETO DA OBRA")}

    <div class="page-body">
      <div class="toc-title-bar">
        <div>
          <div class="lesson-pill">NAVEGAÇÃO EDITORIAL</div>
          <h2 class="lesson-title" style="margin-bottom: 2px;">Sumário Completo</h2>
        </div>
        <div class="toc-part-tag">Parte I • Módulos 01 a 03</div>
      </div>

      <div class="toc-front-rows">
        <a class="toc-row" href="#folha-de-rosto">
          <span class="toc-label"><strong>Folha de Rosto, Ficha Editorial &amp; Aviso Legal</strong></span>
          <span class="toc-dots"></span>
          <span class="toc-pnum">02</span>
        </a>
        <a class="toc-row" href="#apresentacao">
          <span class="toc-label"><strong>Apresentação: Como Aproveitar ao Máximo Este Guia Prático</strong></span>
          <span class="toc-dots"></span>
          <span class="toc-pnum">03</span>
        </a>
      </div>

      {toc_p1_mods}
    </div>

    {render_running_footer(4, total_pages)}
  </section>'''

    page5 = f'''  <!-- ==================== PÁGINA 05: SUMÁRIO (PARTE II) ==================== -->
  <section class="page page-interior" id="sumario-2">
    {render_running_header("SUMÁRIO • ROTEIRO COMPLETO DA OBRA")}

    <div class="page-body">
      <div class="toc-title-bar">
        <div>
          <div class="lesson-pill">NAVEGAÇÃO EDITORIAL</div>
          <h2 class="lesson-title" style="margin-bottom: 2px;">Sumário Completo <span style="font-weight:400; color:#64748b; font-size:15pt;">(Continuação)</span></h2>
        </div>
        <div class="toc-part-tag">Parte II • Módulos 04 a 06 &amp; Apêndices</div>
      </div>

      {toc_p2_mods}

      <div class="toc-module-block">
        <div class="toc-mod-header" style="border-left-color: #0f172a; background: #f1f5f9;">
          <span class="tmh-num" style="background: #0f172a;">APÊNDICES</span>
          <span class="tmh-title">Material de Consulta Rápida &amp; Encerramento</span>
          <span class="tmh-page">{appendix_pages['pocket_guide']:02d}</span>
        </div>
        <div class="toc-rows">
          <a class="toc-row" href="#guia-de-bolso">
            <span class="toc-label"><span class="toc-lnum">Apêndice A</span> Guia de Bolso: Números, Tabelas &amp; Alocação Modelo</span>
            <span class="toc-dots"></span>
            <span class="toc-pnum">{appendix_pages['pocket_guide']:02d}</span>
          </a>
          <a class="toc-row" href="#glossario">
            <span class="toc-label"><span class="toc-lnum">Apêndice B</span> Glossário Essencial do Investidor (16 Termos-Chave)</span>
            <span class="toc-dots"></span>
            <span class="toc-pnum">{appendix_pages['glossary']:02d}</span>
          </a>
          <a class="toc-row" href="#encerramento">
            <span class="toc-label"><span class="toc-lnum">Posfácio</span> Encerramento Executivo &amp; Nota Final</span>
            <span class="toc-dots"></span>
            <span class="toc-pnum">{appendix_pages['back_cover']:02d}</span>
          </a>
        </div>
      </div>
    </div>

    {render_running_footer(5, total_pages)}
  </section>'''

    return page4 + "\n\n" + page5


def render_module_opener(mod_entry, total_pages):
    mod = mod_entry["meta"]
    page_num = mod_entry["opener_page"]
    lessons_list = ""
    for les in mod_entry["lessons"]:
        lnum = les["lesson_num"]
        stitle = html.escape(les["slide"]["title"])
        ssub = html.escape(les["slide"]["subtitle"])
        lpage = les["page"]
        lessons_list += f'''        <a class="mo-lesson-item" href="#licao-{lnum:02d}">
          <div class="mo-l-num" style="color: {mod['accent']};">{lnum:02d}</div>
          <div class="mo-l-body">
            <div class="mo-l-title">{stitle}</div>
            <div class="mo-l-sub">{ssub}</div>
          </div>
          <div class="mo-l-page">p. {lpage:02d}</div>
        </a>\n'''

    case_title = html.escape(clean_case_title(mod_entry["case_slide_obj"]["title"], mod["id"]))
    lessons_list += f'''        <a class="mo-lesson-item mo-case-item" href="#estudo-caso-{mod['id']:02d}">
          <div class="mo-l-num" style="color: #d97706;">★</div>
          <div class="mo-l-body">
            <div class="mo-l-title">Estudo de Caso Comentado {mod['num']}: {case_title}</div>
            <div class="mo-l-sub">Análise prática da decisão estratégica + Plano de Ação imprimível do módulo.</div>
          </div>
          <div class="mo-l-page">p. {mod_entry['case_page']:02d}</div>
        </a>'''

    return f'''  <!-- ==================== PÁGINA {page_num:02d}: ABERTURA MÓDULO {mod['num']} ==================== -->
  <section class="page page-interior page-module-opener" id="modulo-{mod['num']}">
    <div class="mo-hero-band" style="--mod-accent: {mod['accent']};">
      <div class="mo-hero-bg-num">{mod['num']}</div>
      <div class="mo-hero-eyebrow">MÓDULO {mod['num']} DE 06</div>
      <h2 class="mo-hero-title">{html.escape(mod['title'])}</h2>
      <p class="mo-hero-lead">{html.escape(mod['lead'])}</p>
    </div>

    <div class="mo-body">
      <div class="mo-section-label">ROTEIRO DESTE MÓDULO</div>
      <div class="mo-lessons-list">
{lessons_list}
      </div>
    </div>

    {render_running_footer(page_num, total_pages)}
  </section>'''


def render_lesson_page(mod_entry, les_entry, total_pages):
    mod = mod_entry["meta"]
    slide = les_entry["slide"]
    lnum = les_entry["lesson_num"]
    page_num = les_entry["page"]
    snum = slide["slide_num"]

    svg_art = get_lesson_svg(slide, lnum)
    header_left = f"MÓDULO {mod['num']} • {mod['short'].upper()}"

    if snum == 36:
        # Layout especial com os 5 Mandamentos completos (coerente com o título)
        cmd_cards = ""
        for idx, c in enumerate(FIVE_COMMANDMENTS_CARDS):
            span_cls = " cmd-full" if idx == 4 else ""
            cmd_cards += f'''        <div class="cmd-card accent-{c['icon']}{span_cls}">
          <div class="cmd-head">
            <span class="cmd-num">{c['num']}</span>
            <h3 class="cmd-title">{html.escape(c['title'])}</h3>
          </div>
          <p class="cmd-desc">{html.escape(c['desc'])}</p>
        </div>\n'''
        cards_block = f'''      <div class="cmd-grid">
{cmd_cards}      </div>'''
    else:
        cards_html = ""
        for idx, c in enumerate(slide["cards"], start=1):
            cards_html += f'''        <div class="pillar-card accent-{c['icon']}">
          <div class="pillar-head">
            <span class="pillar-index">{idx:02d}</span>
            <h3 class="pillar-title">{html.escape(c['title'])}</h3>
          </div>
          <p class="pillar-desc">{html.escape(c['desc'])}</p>
        </div>\n'''
        cards_block = f'''      <div class="pillars-stack">
{cards_html}      </div>'''

    return f'''  <!-- ==================== PÁGINA {page_num:02d}: LIÇÃO {lnum:02d} (SLIDE {snum:02d}) ==================== -->
  <section class="page page-interior" id="licao-{lnum:02d}">
    {render_running_header(header_left)}

    <div class="page-body lesson-body">
      <div class="lesson-header-block">
        <div class="lesson-pill" style="background: {mod['accent']}18; color: {mod['accent']}; border-color: {mod['accent']}44;">
          LIÇÃO {lnum:02d} • MÓDULO {mod['num']}
        </div>
        <h2 class="lesson-title">{html.escape(slide['title'])}</h2>
        <p class="lesson-subtitle">{html.escape(slide['subtitle'])}</p>
      </div>

      <div class="svg-showcase">
        {svg_art}
      </div>

{cards_block}

      <div class="tip-box">
        <div class="tip-icon">✦</div>
        <div class="tip-content">{slide['tip']}</div>
      </div>
    </div>

    {render_running_footer(page_num, total_pages)}
  </section>'''


def render_case_study_page(mod_entry, total_pages):
    mod = mod_entry["meta"]
    case_slide = mod_entry["case_slide_obj"]
    page_num = mod_entry["case_page"]
    mid = mod["id"]

    clean_title = clean_case_title(case_slide["title"], mid)
    scenario_clean = strip_trailing_question(case_slide["scenario"])
    correct_opt = next(o for o in case_slide["options"] if o["correct"])["desc"]
    editorial_meta = CASE_STUDY_ANALYSIS[mid]

    checklist_html = ""
    for item in mod["checklist"]:
        checklist_html += f'''          <li class="action-item">
            <span class="action-checkbox" aria-hidden="true"></span>
            <span>{html.escape(item)}</span>
          </li>\n'''

    header_left = f"MÓDULO {mod['num']} • ESTUDO DE CASO & PLANO DE AÇÃO"

    return f'''  <!-- ==================== PÁGINA {page_num:02d}: ESTUDO DE CASO {mod['num']} ==================== -->
  <section class="page page-interior" id="estudo-caso-{mid:02d}">
    {render_running_header(header_left)}

    <div class="page-body case-body">
      <div class="lesson-header-block">
        <div class="lesson-pill case-pill">ESTUDO DE CASO COMENTADO {mod['num']}</div>
        <h2 class="lesson-title">{html.escape(clean_title)}</h2>
        <p class="lesson-subtitle">{html.escape(editorial_meta['subtitle'])}</p>
      </div>

      <!-- 1. A Situação Real -->
      <div class="case-block case-scenario">
        <div class="cb-label">
          <span class="cb-dot amber"></span> A SITUAÇÃO REAL
        </div>
        <p class="cb-quote">“{html.escape(scenario_clean)}”</p>
      </div>

      <!-- 2. A Decisão Estratégica -->
      <div class="case-block case-decision">
        <div class="cb-label">
          <span class="cb-dot emerald"></span> A DECISÃO ESTRATÉGICA
        </div>
        <p class="cb-text-strong">{html.escape(correct_opt)}</p>
      </div>

      <!-- 3. Análise & Lição Comentada -->
      <div class="case-block case-analysis">
        <div class="cb-label">
          <span class="cb-dot slate"></span> ANÁLISE &amp; LIÇÃO COMENTADA
        </div>
        <p class="cb-text">{editorial_meta['analysis']}</p>
      </div>

      <!-- 4. Plano de Ação Prático do Módulo -->
      <div class="action-plan-box">
        <div class="ap-header">
          <span class="ap-title">PLANO DE AÇÃO PRÁTICO — MÓDULO {mod['num']}</span>
          <span class="ap-tag">Checklist de Execução</span>
        </div>
        <ul class="action-list">
{checklist_html}        </ul>
      </div>
    </div>

    {render_running_footer(page_num, total_pages)}
  </section>'''


def render_pocket_guide_page(page_num, total_pages):
    return f'''  <!-- ==================== PÁGINA {page_num:02d}: APÊNDICE A — GUIA DE BOLSO ==================== -->
  <section class="page page-interior" id="guia-de-bolso">
    {render_running_header("APÊNDICE A • GUIA DE BOLSO & REFERÊNCIA RÁPIDA")}

    <div class="page-body appendix-body">
      <div class="lesson-header-block">
        <div class="lesson-pill">APÊNDICE A • CONSULTA RÁPIDA</div>
        <h2 class="lesson-title">Guia de Bolso: Números, Tabelas &amp; Alocação Modelo</h2>
        <p class="lesson-subtitle">
          Todos os parâmetros essenciais, alíquotas, limites de proteção e fórmulas práticas reunidos em uma única página.
        </p>
      </div>

      <div class="ref-grid-2">
        <!-- Tabela 1: IR Regressivo Renda Fixa -->
        <div class="ref-card">
          <div class="ref-card-title">1. Imposto de Renda Regressivo (CDB / Tesouro)</div>
          <table class="ref-table">
            <thead>
              <tr><th>Prazo da Aplicação</th><th>Alíquota de IR sobre o Lucro</th></tr>
            </thead>
            <tbody>
              <tr><td>Até 180 dias</td><td><strong>22,5%</strong></td></tr>
              <tr><td>De 181 a 360 dias</td><td><strong>20,0%</strong></td></tr>
              <tr><td>De 361 a 720 dias</td><td><strong>17,5%</strong></td></tr>
              <tr><td>Acima de 720 dias</td><td><strong class="txt-emerald">15,0% (Mínima)</strong></td></tr>
              <tr><td>LCI, LCA e Dividendos de FIIs (PF)</td><td><strong class="txt-emerald">0% (Isento)</strong></td></tr>
            </tbody>
          </table>
        </div>

        <!-- Tabela 2: Regra dos 4% (Número da Liberdade) -->
        <div class="ref-card">
          <div class="ref-card-title">2. O Número da Liberdade (Regra dos 4%)</div>
          <table class="ref-table ref-table-nowrap">
            <thead>
              <tr><th>Renda Mensal</th><th>Custo Anual</th><th>Patrimônio (×25 a ×30)</th></tr>
            </thead>
            <tbody>
              <tr><td>R$ 3.000/mês</td><td>R$ 36.000</td><td>R$ 900 mil – 1,08 mi</td></tr>
              <tr><td>R$ 6.000/mês</td><td>R$ 72.000</td><td>R$ 1,80 mi – 2,16 mi</td></tr>
              <tr><td>R$ 10.000/mês</td><td>R$ 120.000</td><td>R$ 3,00 mi – 3,60 mi</td></tr>
              <tr><td>R$ 15.000/mês</td><td>R$ 180.000</td><td>R$ 4,50 mi – 5,40 mi</td></tr>
              <tr><td>R$ 20.000/mês</td><td>R$ 240.000</td><td>R$ 6,00 mi – 7,20 mi</td></tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Tabela 3: Mapa Rápido de Classes e Proteção -->
      <div class="ref-card">
        <div class="ref-card-title">3. Mapa Comparativo das Classes de Ativos</div>
        <table class="ref-table">
          <thead>
            <tr>
              <th>Classe / Ativo</th>
              <th>Função na Carteira</th>
              <th>Garantia / Proteção</th>
              <th>Atenção Principal</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Tesouro Selic / CDB 100% CDI</strong></td>
              <td>Reserva de Emergência e liquidez imediata</td>
              <td>Governo Federal / FGC (até R$ 250k)</td>
              <td>Evite carência longa para a reserva</td>
            </tr>
            <tr>
              <td><strong>Tesouro IPCA+ / LCI &amp; LCA</strong></td>
              <td>Proteção contra inflação e prazos médios/longos</td>
              <td>Governo Federal / FGC (até R$ 250k)</td>
              <td>Carregue até o vencimento (marcação a mercado)</td>
            </tr>
            <tr>
              <td><strong>Ações (Filtro BESST)</strong></td>
              <td>Crescimento patrimonial + dividendos crescentes</td>
              <td>Lucros reais de empresas perenes</td>
              <td>Foco no longo prazo; ignore ruídos diários</td>
            </tr>
            <tr>
              <td><strong>Fundos Imobiliários (FIIs)</strong></td>
              <td>Renda mensal recorrente ("aluguel" isento)</td>
              <td>Imóveis físicos (Tijolo) ou CRIs (Papel)</td>
              <td>Diversifique setores e vacância</td>
            </tr>
            <tr>
              <td><strong>ETFs Globais (S&amp;P 500 / Dólar)</strong></td>
              <td>Blindagem contra Risco Brasil e moeda forte</td>
              <td>500 maiores empresas globais</td>
              <td>Meta sugerida: 15% a 30% do patrimônio</td>
            </tr>
            <tr>
              <td><strong>Bitcoin (Criptoativos)</strong></td>
              <td>Reserva digital escassa e assimetria convexa</td>
              <td>Rede descentralizada (21 milhões)</td>
              <td>Limite prudente de 2% a 5% + autocustódia</td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Barra Visual da Alocação Modelo (Citada na Lição 29 e Estudo de Caso 06) -->
      <div class="ref-card">
        <div class="ref-card-title">4. Exemplo de Carteira Equilibrada (Base para Rebalanceamento Mensal)</div>
        <div class="alloc-bar">
          <div class="ab-seg" style="width: 45%; background: #2563eb;">45% Renda Fixa</div>
          <div class="ab-seg" style="width: 25%; background: #059669;">25% Ações</div>
          <div class="ab-seg" style="width: 15%; background: #0891b2;">15% FIIs</div>
          <div class="ab-seg" style="width: 10%; background: #4f46e5;">10% Global</div>
          <div class="ab-seg" style="width: 5%; background: #d97706;">5%</div>
        </div>
        <div class="alloc-legend">
          <span><i style="background:#2563eb;"></i><strong>45%</strong> Renda Fixa (IPCA+ / CDI)</span>
          <span><i style="background:#059669;"></i><strong>25%</strong> Ações de Valor &amp; Dividendos</span>
          <span><i style="background:#0891b2;"></i><strong>15%</strong> Fundos Imobiliários (FIIs)</span>
          <span><i style="background:#4f46e5;"></i><strong>10%</strong> ETFs Globais / Dólar</span>
          <span><i style="background:#d97706;"></i><strong>5%</strong> Bitcoin / Cripto</span>
        </div>
      </div>

      <!-- Regras numéricas de bolso -->
      <div class="ref-pills-row">
        <div class="rp-box"><strong>50 / 30 / 20</strong><span>Essenciais / Lazer / Futuro</span></div>
        <div class="rp-box"><strong>3 a 12 Meses</strong><span>Reserva de Emergência</span></div>
        <div class="rp-box"><strong>R$ 250k / R$ 1M</strong><span>Teto FGC por Banco / Global</span></div>
        <div class="rp-box"><strong>15 Min / Mês</strong><span>Rotina de Rebalanceamento</span></div>
      </div>
    </div>

    {render_running_footer(page_num, total_pages)}
  </section>'''


def render_glossary_page(page_num, total_pages):
    terms = [
        ("Ativo vs Passivo", "Ativo coloca dinheiro no seu bolso de forma recorrente (títulos, ações, FIIs). Passivo retira dinheiro do bolso em forma de custos e manutenção."),
        ("BESST", "Acrônimo popularizado por Luiz Barsi para os 5 setores mais perenes da Bolsa: Bancos, Energia Elétrica, Saneamento, Seguros e Telecomunicações."),
        ("Bond Ladder (Escada)", "Estratégia de escalonar vencimentos de renda fixa (1, 2, 3 e 4+ anos) para unir rentabilidade mais alta com liquidez anual recorrente."),
        ("CDB", "Certificado de Depósito Bancário: título de renda fixa emitido por bancos, protegido pelo FGC até R$ 250 mil por CPF/instituição."),
        ("CDI", "Certificado de Depósito Interbancário: taxa de referência da renda fixa privada brasileira, muito próxima da taxa básica Selic."),
        ("Cold Wallet", "Carteira física offline (como Ledger, Trezor ou Jade) usada para guardar chaves privadas de criptoativos sem exposição à internet."),
        ("DCA (Dollar Cost Averaging)", "Estratégia de compras periódicas com valor fixo (semanal ou mensal), diluindo a volatilidade e formando preço médio disciplinado."),
        ("Dividend Yield (DY)", "Indicador percentual que mede quanto uma ação ou FII pagou em proventos nos últimos 12 meses em relação à sua cotação atual."),
        ("ETF", "Exchange Traded Fund: fundo negociado em Bolsa que replica um índice inteiro, como o S&P 500 (ex.: IVVB11), com baixo custo e alta diversificação."),
        ("FGC", "Fundo Garantidor de Créditos: entidade privada que garante depósitos, CDBs, LCIs e LCAs até R$ 250 mil por banco e teto de R$ 1 milhão a cada 4 anos."),
        ("FIIs (Tijolo e Papel)", "Fundos Imobiliários negociados em Bolsa. Os de Tijolo possuem imóveis físicos; os de Papel investem em recebíveis (CRIs). Rendimentos são isentos de IR para PF."),
        ("Halving", "Evento programado no código do Bitcoin a cada ~4 anos (210 mil blocos) que reduz pela metade a emissão de novas moedas, reforçando sua escassez."),
        ("IPCA", "Índice Nacional de Preços ao Consumidor Amplo: medida oficial da inflação no Brasil, usada como indexador do Tesouro IPCA+."),
        ("LCI & LCA", "Letras de Crédito Imobiliário e do Agronegócio: títulos bancários de renda fixa com proteção do FGC e isenção total de Imposto de Renda para pessoa física."),
        ("Marcação a Mercado", "Atualização diária do preço de títulos prefixados e IPCA+ antes do vencimento conforme a variação dos juros futuros. No vencimento, vale a taxa contratada."),
        ("Seed Phrase", "Sequência de 12 ou 24 palavras em inglês que funciona como chave mestra de recuperação de uma carteira de criptoativos. Nunca deve ser digitalizada."),
    ]
    cards_html = ""
    for term, definition in terms:
        cards_html += f'''        <div class="gloss-item">
          <div class="gloss-term">{html.escape(term)}</div>
          <p class="gloss-def">{html.escape(definition)}</p>
        </div>\n'''

    return f'''  <!-- ==================== PÁGINA {page_num:02d}: APÊNDICE B — GLOSSÁRIO ==================== -->
  <section class="page page-interior" id="glossario">
    {render_running_header("APÊNDICE B • GLOSSÁRIO ESSENCIAL DO INVESTIDOR")}

    <div class="page-body">
      <div class="lesson-header-block">
        <div class="lesson-pill">APÊNDICE B • VOCABULÁRIO SEM JURIDIQUÊS</div>
        <h2 class="lesson-title">Glossário Essencial do Investidor</h2>
        <p class="lesson-subtitle">
          Os 16 termos fundamentais do mercado financeiro citados ao longo deste e-book, traduzidos para português claro.
        </p>
      </div>

      <div class="gloss-grid">
{cards_html}      </div>
    </div>

    {render_running_footer(page_num, total_pages)}
  </section>'''


def render_back_cover_page(page_num, total_pages):
    return f'''  <!-- ==================== PÁGINA {page_num:02d}: ENCERRAMENTO & CONTRACAPA ==================== -->
  <section class="page page-backcover" id="encerramento">
    <div class="bc-top-bar"></div>
    <div class="bc-inner">
      <div class="bc-badge">ENCERRAMENTO EXECUTIVO</div>
      <h2 class="bc-title">A Sua Jornada de Liberdade Começa no Próximo Aporte</h2>
      <div class="bc-rule"></div>

      <div class="bc-message">
        <p>
          Se você chegou até esta última página, já domina o que a imensa maioria das pessoas leva
          uma vida inteira para descobrir — e muitas vezes paga caro para aprender. Você entendeu
          como estancar vazamentos, blindar imprevistos, sair das armadilhas bancárias, acumular
          ativos geradores de renda e estruturar uma carteira resistente a qualquer cenário econômico.
        </p>
        <p>
          O mercado recompensa muito mais a <strong>consistência disciplinada</strong> do que a
          genialidade ocasional. Volte a este guia sempre que precisar recalibrar sua rota, revise
          os planos de ação de cada módulo e mantenha seu foco no que realmente importa: construir
          tranquilidade, autonomia e liberdade de escolha para você e sua família.
        </p>
      </div>

      <div class="bc-quote">
        “O dinheiro é um servo extraordinário, mas é um mestre tirânico.<br/>
        Gerencie-o com sabedoria para que ele trabalhe para você pelo resto dos seus dias.”
      </div>

      <div class="bc-sign-block">
        <img src="../imagens/assinatura-ceo.png" alt="Assinatura Diretor Executivo" class="bc-signature" />
        <div class="bc-sign-line"></div>
        <div class="bc-sign-name">Diretor Executivo — CEO</div>
        <div class="bc-sign-org">Cyber Executive Academy • Planejamento Estratégico &amp; Educação Financeira</div>
      </div>

      <div class="bc-footer">
        <div class="logo-circle-frame bc-logo-frame">
          <img src="../imagens/logo-all-solutions-ebook.jpg" alt="All Solutions — Cyber Executive Academy" class="logo-circle-img" />
        </div>
        <div class="bc-footer-text">
          <strong>Como Investir e Gerenciar o Seu Dinheiro</strong><br/>
          Edição Editorial • Versão 1.0 • Todos os direitos reservados • Página {page_num:02d} de {total_pages}
        </div>
      </div>
    </div>
  </section>'''


# =============================================================================
# ESTILOS CSS EDITORIAIS A4 (OTIMIZADO PARA TELA E IMPRESSÃO)
# =============================================================================
EBOOK_CSS = r'''
@page {
  size: A4 portrait;
  margin: 0;
}

*, *::before, *::after {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

:root {
  --ink-900: #0f172a;
  --ink-700: #334155;
  --ink-600: #475569;
  --ink-500: #64748b;
  --line-200: #e2e8f0;
  --line-300: #cbd5e1;
  --bg-soft: #f8fafc;
  --emerald: #059669;
  --emerald-bg: #ecfdf5;
  --cyan: #0891b2;
  --blue: #2563eb;
  --amber: #d97706;
  --amber-bg: #fffbeb;
  --rose: #e11d48;
  --font-sans: 'Plus Jakarta Sans', 'Segoe UI', system-ui, -apple-system, sans-serif;
  --font-serif: 'Playfair Display', 'Georgia', 'Cambria', serif;
}

html, body {
  font-family: var(--font-sans);
  color: var(--ink-900);
  background: #e2e8f0;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}

a {
  color: inherit;
  text-decoration: none;
}

/* Base de cada página A4 */
.page {
  width: 210mm;
  height: 297mm;
  position: relative;
  overflow: hidden;
  background: #ffffff;
  margin: 0 auto 12mm auto;
  box-shadow: 0 10px 35px rgba(15, 23, 42, 0.18);
  page-break-after: always;
  break-after: page;
}

.page:last-child {
  page-break-after: auto;
  break-after: auto;
}

@media print {
  html, body {
    background: #ffffff;
  }
  .page {
    margin: 0;
    box-shadow: none;
  }
}

/* ==================== PÁGINA 01: CAPA EDITORIAL ==================== */
.page-cover {
  background: #040812;
  color: #f8fafc;
}

.cover-bg-img {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  opacity: 0.42;
  filter: contrast(1.12) brightness(0.75);
}

.cover-spotlight {
  position: absolute;
  top: -30mm;
  left: 50%;
  transform: translateX(-50%);
  width: 190mm;
  height: 190mm;
  background: radial-gradient(circle, rgba(16, 185, 129, 0.28) 0%, rgba(245, 158, 11, 0.14) 40%, transparent 70%);
}

.cover-grid-overlay {
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(rgba(16, 185, 129, 0.06) 1px, transparent 1px),
    linear-gradient(90deg, rgba(16, 185, 129, 0.06) 1px, transparent 1px);
  background-size: 14mm 14mm;
}

.cover-vignette {
  position: absolute;
  inset: 0;
  background: linear-gradient(180deg, rgba(4, 8, 18, 0.88) 0%, rgba(4, 8, 18, 0.35) 38%, rgba(4, 8, 18, 0.55) 68%, rgba(4, 8, 18, 0.96) 100%);
}

.cover-inner {
  position: relative;
  z-index: 2;
  width: 100%;
  height: 100%;
  padding: 20mm 18mm 18mm 18mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  align-items: center;
  text-align: center;
}

.cover-top {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.cover-badge {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  background: rgba(15, 23, 42, 0.85);
  border: 1px solid rgba(245, 158, 11, 0.55);
  padding: 6px 16px;
  border-radius: 999px;
  font-size: 8.5pt;
  font-weight: 800;
  letter-spacing: 1.8px;
  color: #fde68a;
  margin-bottom: 10mm;
}

.cover-badge-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: #10b981;
}

.cover-eyebrow {
  font-size: 10.5pt;
  font-weight: 700;
  letter-spacing: 3.5px;
  color: #94a3b8;
  margin-bottom: 4mm;
}

.cover-title {
  font-family: var(--font-sans);
  font-size: 30pt;
  font-weight: 900;
  line-height: 1.13;
  letter-spacing: -0.6px;
  margin-bottom: 6mm;
}

.ct-emerald {
  color: #34d399;
}

.ct-gold {
  color: #fbbf24;
}

.cover-subtitle {
  max-width: 155mm;
  font-size: 10.5pt;
  line-height: 1.55;
  color: #cbd5e1;
  font-weight: 400;
}

.cover-emblem-wrap {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 4mm 0;
}

.cover-emblem-halo {
  position: absolute;
  width: 74mm;
  height: 74mm;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(245, 158, 11, 0.25) 0%, rgba(16, 185, 129, 0.14) 50%, transparent 72%);
  border: 1px dashed rgba(251, 191, 36, 0.35);
}

.logo-circle-frame {
  position: relative;
  z-index: 2;
  border-radius: 50%;
  overflow: hidden;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
}

.logo-circle-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transform: scale(1.032);
  display: block;
}

.cover-crest-frame {
  width: 60mm;
  height: 60mm;
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.78), 0 0 28px rgba(245, 158, 11, 0.28);
}

.cover-bottom {
  width: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8mm;
}

.cover-quote-box {
  width: 100%;
  background: rgba(15, 23, 42, 0.82);
  border: 1px solid rgba(52, 211, 153, 0.35);
  border-radius: 14px;
  padding: 7mm 10mm;
}

.cover-quote {
  font-family: var(--font-serif);
  font-size: 14.5pt;
  line-height: 1.42;
  color: #f8fafc;
  font-weight: 700;
  margin-bottom: 4.5mm;
}

.cover-quote span {
  color: #34d399;
}

.cover-pillars {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 6px;
  font-size: 8.5pt;
  font-weight: 700;
  color: #fde68a;
  letter-spacing: 0.3px;
}

.cover-pillars .sep {
  color: #64748b;
}

.cover-footer-meta {
  border-top: 1px solid rgba(148, 163, 184, 0.28);
  padding-top: 4.5mm;
  width: 100%;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 8.5pt;
}

.cfm-author {
  font-weight: 800;
  letter-spacing: 2px;
  color: #f8fafc;
}

.cfm-edition {
  color: #94a3b8;
  font-weight: 600;
}

/* ==================== INTERIOR A4 PADRÃO ==================== */
.page-interior {
  display: flex;
  flex-direction: column;
  padding: 14mm 17mm 12mm 17mm;
}

.running-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 3mm;
  margin-bottom: 5mm;
  border-bottom: 0.75pt solid var(--line-300);
  font-size: 7.5pt;
  letter-spacing: 0.9px;
  text-transform: uppercase;
  flex-shrink: 0;
}

.rh-left {
  font-weight: 800;
  color: var(--emerald);
}

.rh-right {
  font-weight: 600;
  color: var(--ink-500);
}

.page-body {
  flex: 1;
  display: flex;
  flex-direction: column;
  min-height: 0;
}

.running-footer {
  margin-top: auto;
  padding-top: 3mm;
  border-top: 0.75pt solid var(--line-200);
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 7.8pt;
  color: var(--ink-500);
  flex-shrink: 0;
}

.rf-page strong {
  color: var(--ink-900);
}

/* ==================== FOLHA DE ROSTO (PÁG. 02) ==================== */
.page-frontmatter {
  justify-content: space-between;
}

.fm-top-accent {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 5mm;
  background: linear-gradient(90deg, #059669 0%, #0891b2 55%, #d97706 100%);
}

.fm-center-block {
  text-align: center;
  padding-top: 16mm;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.fm-logo-frame {
  width: 26mm;
  height: 26mm;
  margin-bottom: 4mm;
  box-shadow: 0 6px 18px rgba(15, 23, 42, 0.18);
}

.fm-publisher {
  font-size: 8.5pt;
  font-weight: 800;
  letter-spacing: 3px;
  color: var(--emerald);
  margin-bottom: 6mm;
}

.fm-title {
  font-family: var(--font-serif);
  font-size: 25pt;
  line-height: 1.2;
  color: var(--ink-900);
  margin-bottom: 5mm;
}

.fm-subtitle {
  max-width: 145mm;
  font-size: 10.5pt;
  line-height: 1.55;
  color: var(--ink-600);
  margin-bottom: 7mm;
}

.fm-rule {
  width: 34mm;
  height: 2px;
  background: linear-gradient(90deg, var(--emerald), var(--amber));
  margin-bottom: 5mm;
}

.fm-edition-tag {
  font-size: 9pt;
  font-weight: 700;
  color: var(--ink-700);
  letter-spacing: 0.6px;
}

.fm-legal-stack {
  display: flex;
  flex-direction: column;
  gap: 5mm;
  margin-top: 10mm;
  margin-bottom: 6mm;
}

.fm-catalog-box,
.fm-disclaimer-box {
  border: 1px solid var(--line-200);
  border-radius: 10px;
  padding: 5mm 6mm;
  background: var(--bg-soft);
  font-size: 8.6pt;
  line-height: 1.52;
  color: var(--ink-700);
}

.fm-disclaimer-box {
  background: #fffbeb;
  border-color: #fde68a;
}

.fm-box-title {
  font-size: 8.5pt;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 1px;
  color: var(--ink-900);
  margin-bottom: 2.5mm;
}

.fm-box-title.disclaimer {
  color: #b45309;
}

/* ==================== CABEÇALHO DE LIÇÃO ==================== */
.lesson-header-block {
  margin-bottom: 4.5mm;
}

.lesson-pill {
  display: inline-block;
  font-size: 7.5pt;
  font-weight: 800;
  letter-spacing: 1.2px;
  text-transform: uppercase;
  padding: 3px 10px;
  border-radius: 999px;
  background: #ecfdf5;
  color: var(--emerald);
  border: 1px solid #a7f3d0;
  margin-bottom: 2.5mm;
}

.lesson-pill.case-pill {
  background: #fffbeb;
  color: #b45309;
  border-color: #fcd34d;
}

.lesson-title {
  font-family: var(--font-sans);
  font-size: 17.5pt;
  font-weight: 800;
  line-height: 1.2;
  color: var(--ink-900);
  letter-spacing: -0.3px;
  margin-bottom: 2.5mm;
}

.lesson-subtitle {
  font-size: 9.8pt;
  line-height: 1.48;
  color: var(--ink-600);
  padding-left: 3.5mm;
  border-left: 2.5px solid var(--emerald);
}

/* ==================== APRESENTAÇÃO (PÁG. 03) ==================== */
.intro-prose {
  display: flex;
  flex-direction: column;
  gap: 3mm;
  font-size: 9.8pt;
  line-height: 1.58;
  color: var(--ink-700);
  margin-bottom: 5mm;
}

.intro-pillars-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 4mm;
  margin-bottom: 5mm;
}

.intro-pillar-card {
  background: var(--bg-soft);
  border: 1px solid var(--line-200);
  border-top: 3px solid var(--emerald);
  border-radius: 10px;
  padding: 4.5mm;
}

.intro-pillar-card.amber { border-top-color: var(--amber); }
.intro-pillar-card.cyan { border-top-color: var(--cyan); }

.ipc-num {
  font-size: 14pt;
  font-weight: 900;
  color: var(--ink-500);
  opacity: 0.45;
  margin-bottom: 1.5mm;
}

.ipc-title {
  font-size: 9.6pt;
  font-weight: 800;
  color: var(--ink-900);
  margin-bottom: 2mm;
}

.ipc-desc {
  font-size: 8.5pt;
  line-height: 1.48;
  color: var(--ink-600);
}

/* ==================== SUMÁRIO (PÁGS. 04-05) ==================== */
.toc-title-bar {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  margin-bottom: 4.5mm;
}

.toc-part-tag {
  font-size: 8.5pt;
  font-weight: 700;
  color: var(--ink-500);
  background: var(--bg-soft);
  border: 1px solid var(--line-200);
  padding: 3px 10px;
  border-radius: 6px;
}

.toc-front-rows {
  margin-bottom: 4.5mm;
  padding: 3mm 4mm;
  background: var(--bg-soft);
  border: 1px solid var(--line-200);
  border-radius: 8px;
}

.toc-module-block {
  margin-bottom: 4.8mm;
}

.toc-mod-header {
  display: flex;
  align-items: center;
  gap: 8px;
  background: #f8fafc;
  border: 1px solid var(--line-200);
  border-left: 4px solid var(--emerald);
  border-radius: 7px;
  padding: 2.3mm 3.5mm;
  margin-bottom: 2mm;
}

.tmh-num {
  font-size: 7pt;
  font-weight: 800;
  color: #ffffff;
  padding: 2px 7px;
  border-radius: 4px;
  letter-spacing: 0.8px;
  flex-shrink: 0;
}

.tmh-title {
  font-size: 9.4pt;
  font-weight: 800;
  color: var(--ink-900);
  flex: 1;
}

.tmh-page {
  font-size: 9pt;
  font-weight: 800;
  color: var(--ink-700);
}

.toc-rows {
  padding: 0 2mm;
}

.toc-row {
  display: flex;
  align-items: baseline;
  gap: 6px;
  padding: 1.55mm 0;
  font-size: 8.4pt;
  color: var(--ink-700);
  border-bottom: 0.4pt solid #f1f5f9;
}

.toc-row:last-child {
  border-bottom: none;
}

.toc-label {
  flex-shrink: 1;
  line-height: 1.32;
}

.toc-lnum {
  font-weight: 700;
  color: var(--ink-500);
  margin-right: 4px;
}

.toc-badge-case {
  display: inline-block;
  font-size: 7.2pt;
  font-weight: 800;
  color: #b45309;
  background: #fef3c7;
  padding: 1px 6px;
  border-radius: 4px;
  margin-right: 4px;
}

.toc-case {
  color: var(--ink-900);
  font-weight: 600;
}

.toc-dots {
  flex: 1;
  border-bottom: 1px dotted #cbd5e1;
  min-width: 8mm;
  transform: translateY(-2px);
}

.toc-pnum {
  font-weight: 700;
  color: var(--ink-900);
  font-variant-numeric: tabular-nums;
  flex-shrink: 0;
}

/* ==================== ABERTURA DE MÓDULO ==================== */
.page-module-opener {
  padding: 0 0 12mm 0;
}

.page-module-opener .running-footer {
  margin: auto 17mm 0 17mm;
}

.mo-hero-band {
  position: relative;
  overflow: hidden;
  background: linear-gradient(135deg, #0b1324 0%, #16223d 100%);
  color: #f8fafc;
  padding: 20mm 18mm 15mm 18mm;
  border-bottom: 4px solid var(--mod-accent, #059669);
}

.mo-hero-bg-num {
  position: absolute;
  right: 12mm;
  top: -4mm;
  font-size: 112pt;
  font-weight: 900;
  color: rgba(255, 255, 255, 0.06);
  line-height: 1;
  pointer-events: none;
}

.mo-hero-eyebrow {
  display: inline-block;
  font-size: 8.5pt;
  font-weight: 800;
  letter-spacing: 2.2px;
  color: #34d399;
  background: rgba(16, 185, 129, 0.14);
  border: 1px solid rgba(52, 211, 153, 0.35);
  padding: 4px 12px;
  border-radius: 999px;
  margin-bottom: 5mm;
}

.mo-hero-title {
  font-family: var(--font-sans);
  font-size: 24pt;
  font-weight: 900;
  line-height: 1.18;
  color: #ffffff;
  max-width: 155mm;
  margin-bottom: 5mm;
}

.mo-hero-lead {
  font-size: 10.2pt;
  line-height: 1.58;
  color: #cbd5e1;
  max-width: 160mm;
}

.mo-body {
  padding: 10mm 17mm 6mm 17mm;
  flex: 1;
}

.mo-section-label {
  font-size: 8pt;
  font-weight: 800;
  letter-spacing: 1.8px;
  color: var(--ink-500);
  margin-bottom: 5mm;
}

.mo-lessons-list {
  display: flex;
  flex-direction: column;
  gap: 3.8mm;
}

.mo-lesson-item {
  display: flex;
  align-items: center;
  gap: 5mm;
  padding: 4.2mm 5mm;
  background: var(--bg-soft);
  border: 1px solid var(--line-200);
  border-radius: 10px;
}

.mo-case-item {
  background: #fffbeb;
  border-color: #fde68a;
}

.mo-l-num {
  font-size: 15pt;
  font-weight: 900;
  width: 10mm;
  text-align: center;
  flex-shrink: 0;
}

.mo-l-body {
  flex: 1;
}

.mo-l-title {
  font-size: 10pt;
  font-weight: 800;
  color: var(--ink-900);
  margin-bottom: 1mm;
}

.mo-l-sub {
  font-size: 8.5pt;
  line-height: 1.4;
  color: var(--ink-600);
}

.mo-l-page {
  font-size: 8.8pt;
  font-weight: 800;
  color: var(--ink-500);
  flex-shrink: 0;
}

/* ==================== MOLDURA SVG VETORIAL ==================== */
.svg-showcase {
  width: 100%;
  height: 55mm;
  background: radial-gradient(circle at 50% 42%, #172442 0%, #0b1222 100%);
  border: 1px solid #1e293b;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 5mm;
  padding: 2mm;
  flex-shrink: 0;
}

.svg-showcase.compact {
  height: 49mm;
}

.svg-showcase svg {
  height: 100%;
  width: auto;
  max-width: 100%;
  display: block;
}

/* ==================== CARDS DE CONTEÚDO (3 PILARES) ==================== */
.lesson-body {
  justify-content: flex-start;
}

.pillars-stack {
  display: flex;
  flex-direction: column;
  gap: 3.8mm;
  margin-bottom: 5mm;
}

.pillar-card {
  background: var(--bg-soft);
  border: 1px solid var(--line-200);
  border-left: 4px solid var(--emerald);
  border-radius: 10px;
  padding: 4.2mm 5mm;
}

.pillar-card.accent-emerald, .cmd-card.accent-emerald { border-left-color: var(--emerald); }
.pillar-card.accent-cyan, .cmd-card.accent-cyan { border-left-color: var(--cyan); }
.pillar-card.accent-amber, .cmd-card.accent-amber { border-left-color: var(--amber); }
.pillar-card.accent-rose, .cmd-card.accent-rose { border-left-color: var(--rose); }
.pillar-card.accent-blue, .cmd-card.accent-blue { border-left-color: var(--blue); }

.pillar-head {
  display: flex;
  align-items: center;
  gap: 3mm;
  margin-bottom: 1.8mm;
}

.pillar-index {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 6.2mm;
  height: 6.2mm;
  border-radius: 6px;
  background: var(--ink-900);
  color: #ffffff;
  font-size: 7.8pt;
  font-weight: 800;
  flex-shrink: 0;
}

.pillar-title {
  font-size: 10.6pt;
  font-weight: 800;
  color: var(--ink-900);
}

.pillar-desc {
  font-size: 9.6pt;
  line-height: 1.54;
  color: var(--ink-700);
}

/* Grid especial para os 5 Mandamentos (Lição 30) */
.cmd-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 3.2mm;
  margin-bottom: 4.5mm;
}

.cmd-card {
  background: var(--bg-soft);
  border: 1px solid var(--line-200);
  border-left: 4px solid var(--emerald);
  border-radius: 9px;
  padding: 3.4mm 4.2mm;
}

.cmd-card.cmd-full {
  grid-column: 1 / -1;
}

.cmd-head {
  display: flex;
  align-items: center;
  gap: 2.5mm;
  margin-bottom: 1.3mm;
}

.cmd-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 5.5mm;
  height: 5.5mm;
  border-radius: 5px;
  background: var(--ink-900);
  color: #ffffff;
  font-size: 7.4pt;
  font-weight: 800;
  flex-shrink: 0;
}

.cmd-title {
  font-size: 9.6pt;
  font-weight: 800;
  color: var(--ink-900);
}

.cmd-desc {
  font-size: 8.7pt;
  line-height: 1.44;
  color: var(--ink-700);
}

/* ==================== CAIXA DE DICA / PRINCÍPIO ==================== */
.tip-box {
  margin-top: auto;
  margin-bottom: 3mm;
  display: flex;
  align-items: flex-start;
  gap: 3.5mm;
  background: var(--emerald-bg);
  border: 1px solid #a7f3d0;
  border-left: 4px solid var(--emerald);
  border-radius: 10px;
  padding: 3.8mm 4.8mm;
}

.tip-icon {
  font-size: 11pt;
  color: var(--emerald);
  font-weight: 900;
  line-height: 1.35;
  flex-shrink: 0;
}

.tip-content {
  font-size: 9.2pt;
  line-height: 1.5;
  color: #064e3b;
}

.tip-content strong {
  color: #065f46;
}

/* ==================== ESTUDO DE CASO + PLANO DE AÇÃO ==================== */
.case-body {
  gap: 4.5mm;
}

.case-body .lesson-header-block {
  margin-bottom: 1.5mm;
}

.case-block {
  border-radius: 10px;
  padding: 4.8mm 5.4mm;
  border: 1px solid var(--line-200);
}

.case-scenario {
  background: #fffbeb;
  border-color: #fde68a;
  border-left: 4px solid var(--amber);
}

.case-decision {
  background: #ecfdf5;
  border-color: #a7f3d0;
  border-left: 4px solid var(--emerald);
}

.case-analysis {
  background: var(--bg-soft);
  border-left: 4px solid var(--ink-700);
}

.cb-label {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 7.6pt;
  font-weight: 800;
  letter-spacing: 1.2px;
  color: var(--ink-600);
  margin-bottom: 2mm;
}

.cb-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
}
.cb-dot.amber { background: var(--amber); }
.cb-dot.emerald { background: var(--emerald); }
.cb-dot.slate { background: var(--ink-700); }

.cb-quote {
  font-family: var(--font-serif);
  font-style: italic;
  font-size: 9.7pt;
  line-height: 1.55;
  color: #78350f;
}

.cb-text-strong {
  font-size: 9.7pt;
  font-weight: 700;
  line-height: 1.52;
  color: #064e3b;
}

.cb-text {
  font-size: 9.4pt;
  line-height: 1.54;
  color: var(--ink-700);
}

.action-plan-box {
  margin-top: auto;
  margin-bottom: 2mm;
  background: #ffffff;
  border: 1.5px solid #cbd5e1;
  border-radius: 10px;
  padding: 4.2mm 5mm;
}

.ap-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 2.5mm;
  margin-bottom: 2.8mm;
  border-bottom: 1px solid var(--line-200);
}

.ap-title {
  font-size: 8.6pt;
  font-weight: 800;
  letter-spacing: 0.9px;
  color: var(--ink-900);
}

.ap-tag {
  font-size: 7.4pt;
  font-weight: 700;
  color: var(--emerald);
  background: var(--emerald-bg);
  padding: 2px 8px;
  border-radius: 999px;
}

.action-list {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 2.4mm;
}

.action-item {
  display: flex;
  align-items: flex-start;
  gap: 2.8mm;
  font-size: 8.8pt;
  line-height: 1.44;
  color: var(--ink-700);
}

.action-checkbox {
  width: 3.8mm;
  height: 3.8mm;
  border: 1.4px solid var(--ink-500);
  border-radius: 3px;
  margin-top: 0.7mm;
  flex-shrink: 0;
  background: #ffffff;
}

/* ==================== APÊNDICE A: GUIA DE BOLSO ==================== */
.appendix-body {
  gap: 3.2mm;
}

.appendix-body .lesson-header-block {
  margin-bottom: 0.5mm;
}

.ref-grid-2 {
  display: grid;
  grid-template-columns: 1fr 1.22fr;
  gap: 3.5mm;
}

.ref-card {
  background: var(--bg-soft);
  border: 1px solid var(--line-200);
  border-radius: 9px;
  padding: 3.1mm 3.8mm;
}

.ref-card-title {
  font-size: 8.2pt;
  font-weight: 800;
  color: var(--ink-900);
  margin-bottom: 2mm;
  text-transform: uppercase;
  letter-spacing: 0.4px;
}

.ref-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 7.7pt;
}

.ref-table-nowrap td,
.ref-table-nowrap th {
  white-space: nowrap;
}

.ref-table th {
  text-align: left;
  background: #e2e8f0;
  color: var(--ink-900);
  font-weight: 800;
  padding: 1.5mm 2mm;
  border-bottom: 1px solid var(--line-300);
}

.ref-table td {
  padding: 1.45mm 2mm;
  border-bottom: 0.6pt solid var(--line-200);
  color: var(--ink-700);
  line-height: 1.28;
}

.ref-table tr:last-child td {
  border-bottom: none;
}

.txt-emerald {
  color: var(--emerald);
}

.alloc-bar {
  display: flex;
  height: 7.8mm;
  border-radius: 7px;
  overflow: hidden;
  margin-bottom: 2.2mm;
  font-size: 7.3pt;
  font-weight: 800;
  color: #ffffff;
}

.ab-seg {
  display: flex;
  align-items: center;
  justify-content: center;
  white-space: nowrap;
}

.alloc-legend {
  display: flex;
  flex-wrap: wrap;
  gap: 1.8mm 4.5mm;
  font-size: 7.6pt;
  color: var(--ink-700);
}

.alloc-legend span {
  display: inline-flex;
  align-items: center;
  gap: 4px;
}

.alloc-legend i {
  display: inline-block;
  width: 7px;
  height: 7px;
  border-radius: 2px;
}

.ref-pills-row {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 3mm;
  margin-top: auto;
  margin-bottom: 3mm;
}

.rp-box {
  background: #0f172a;
  color: #f8fafc;
  border-radius: 8px;
  padding: 2.6mm 2.5mm;
  text-align: center;
  display: flex;
  flex-direction: column;
  gap: 0.8mm;
}

.rp-box strong {
  font-size: 9.4pt;
  color: #34d399;
}

.rp-box span {
  font-size: 7pt;
  color: #cbd5e1;
}

/* ==================== APÊNDICE B: GLOSSÁRIO ==================== */
.gloss-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 2.8mm 4mm;
}

.gloss-item {
  background: var(--bg-soft);
  border: 1px solid var(--line-200);
  border-left: 3px solid var(--emerald);
  border-radius: 7px;
  padding: 2.6mm 3.4mm;
}

.gloss-term {
  font-size: 8.6pt;
  font-weight: 800;
  color: var(--ink-900);
  margin-bottom: 0.9mm;
}

.gloss-def {
  font-size: 7.65pt;
  line-height: 1.38;
  color: var(--ink-600);
}

/* ==================== CONTRACAPA / ENCERRAMENTO ==================== */
.page-backcover {
  background: linear-gradient(160deg, #070d1a 0%, #0f172a 60%, #091322 100%);
  color: #f8fafc;
}

.bc-top-bar {
  height: 5mm;
  background: linear-gradient(90deg, #10b981 0%, #06b6d4 50%, #f59e0b 100%);
}

.bc-inner {
  height: calc(100% - 5mm);
  padding: 22mm 22mm 16mm 22mm;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  justify-content: space-between;
}

.bc-badge {
  font-size: 8.5pt;
  font-weight: 800;
  letter-spacing: 2.4px;
  color: #34d399;
  border: 1px solid rgba(52, 211, 153, 0.4);
  padding: 5px 15px;
  border-radius: 999px;
}

.bc-title {
  font-family: var(--font-serif);
  font-size: 24pt;
  line-height: 1.22;
  color: #ffffff;
  max-width: 145mm;
}

.bc-rule {
  width: 36mm;
  height: 2px;
  background: linear-gradient(90deg, #10b981, #f59e0b);
}

.bc-message {
  display: flex;
  flex-direction: column;
  gap: 5mm;
  max-width: 152mm;
  font-size: 10.2pt;
  line-height: 1.68;
  color: #cbd5e1;
}

.bc-message strong {
  color: #f8fafc;
}

.bc-quote {
  width: 100%;
  background: rgba(15, 23, 42, 0.75);
  border: 1px solid rgba(251, 191, 36, 0.38);
  border-radius: 12px;
  padding: 6mm 8mm;
  font-family: var(--font-serif);
  font-style: italic;
  font-size: 12pt;
  line-height: 1.5;
  color: #fde68a;
}

.bc-sign-block {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.bc-signature {
  height: 19mm;
  object-fit: contain;
  filter: brightness(0) invert(1) opacity(0.92);
  background: transparent;
  padding: 0;
  margin-bottom: 2.5mm;
}

.bc-sign-line {
  width: 58mm;
  height: 1px;
  background: rgba(148, 163, 184, 0.45);
  margin-bottom: 2.5mm;
}

.bc-sign-name {
  font-size: 10.5pt;
  font-weight: 800;
  color: #ffffff;
}

.bc-sign-org {
  font-size: 8.3pt;
  color: #94a3b8;
  margin-top: 1mm;
}

.bc-footer {
  width: 100%;
  padding-top: 5mm;
  border-top: 1px solid rgba(148, 163, 184, 0.25);
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 4mm;
  text-align: left;
}

.bc-logo-frame {
  width: 14mm;
  height: 14mm;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.45);
}

.bc-footer-text {
  font-size: 8pt;
  line-height: 1.45;
  color: #94a3b8;
}

.bc-footer-text strong {
  color: #e2e8f0;
}
'''


# =============================================================================
# COMPILADOR PRINCIPAL
# =============================================================================
def build_ebook_html():
    slides_by_num = {s["slide_num"]: s for s in SLIDES_DATA}
    cover_slide = slides_by_num[1]
    modules_pages, appendix_pages = compute_page_map(slides_by_num)
    total_pages = appendix_pages["total_pages"]

    pages_html = []
    pages_html.append(render_cover_page(cover_slide))
    pages_html.append(render_front_matter_page(total_pages))
    pages_html.append(render_intro_page(cover_slide, total_pages))
    pages_html.append(render_toc_pages(modules_pages, appendix_pages))

    for mod_entry in modules_pages:
        pages_html.append(render_module_opener(mod_entry, total_pages))
        for les_entry in mod_entry["lessons"]:
            pages_html.append(render_lesson_page(mod_entry, les_entry, total_pages))
        pages_html.append(render_case_study_page(mod_entry, total_pages))

    pages_html.append(render_pocket_guide_page(appendix_pages["pocket_guide"], total_pages))
    pages_html.append(render_glossary_page(appendix_pages["glossary"], total_pages))
    pages_html.append(render_back_cover_page(appendix_pages["back_cover"], total_pages))

    joined_pages = "\n\n".join(pages_html)

    document = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Como Investir e Gerenciar o Seu Dinheiro — E-book Editorial (Versão 1.0)</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,800;1,600&family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet" />
  <style>
{EBOOK_CSS}
  </style>
</head>
<body>
{joined_pages}
</body>
</html>
'''
    os.makedirs(EBOOK_DIR, exist_ok=True)
    with open(HTML_OUT, "w", encoding="utf-8") as f:
        f.write(document)
    return HTML_OUT, total_pages


def find_browser_exe():
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        shutil.which("chrome"),
        shutil.which("msedge"),
    ]
    for path in candidates:
        if path and os.path.isfile(path):
            return path
    return None


def compile_pdf(html_path, pdf_path):
    browser = find_browser_exe()
    if not browser:
        raise RuntimeError("Nenhum navegador Chromium (Chrome ou Edge) encontrado para gerar o PDF.")

    file_url = "file:///" + os.path.abspath(html_path).replace("\\", "/")
    cmd = [
        browser,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        "--run-all-compositor-stages-before-draw",
        "--virtual-time-budget=6000",
        f"--print-to-pdf={os.path.abspath(pdf_path)}",
        file_url,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if proc.returncode != 0 or not os.path.isfile(pdf_path):
        raise RuntimeError(
            f"Falha ao gerar PDF via {browser}.\nSTDOUT: {proc.stdout}\nSTDERR: {proc.stderr}"
        )
    return browser


def count_pdf_pages_raw(pdf_path):
    """Lê a contagem de páginas diretamente da árvore /Pages do PDF gerado pelo Chromium."""
    with open(pdf_path, "rb") as f:
        data = f.read()
    # Chromium escreve /Type /Pages ... /Count N (pega o maior /Count, que é a raiz)
    counts = [int(m) for m in re.findall(rb"/Type\s*/Pages\b[^>]{0,200}/Count\s+(\d+)", data)]
    if counts:
        return max(counts)
    # Fallback: /Count N antes de /Type /Pages
    counts2 = [int(m) for m in re.findall(rb"/Count\s+(\d+)[^>]{0,200}/Type\s*/Pages\b", data)]
    if counts2:
        return max(counts2)
    return len(re.findall(rb"/Type\s*/Page\b(?!s)", data))


def main():
    print("[1/2] Compilando HTML editorial a partir de course_slides_data.py...")
    html_path, expected_pages = build_ebook_html()
    print(f"      HTML gerado: {html_path} ({expected_pages} páginas estruturadas)")

    print("[2/2] Renderizando PDF A4 de alta resolução via Chromium headless...")
    browser = compile_pdf(html_path, PDF_OUT)
    size_mb = os.path.getsize(PDF_OUT) / (1024 * 1024)
    actual_pages = count_pdf_pages_raw(PDF_OUT)
    print(f"      Navegador usado : {os.path.basename(browser)}")
    print(f"      PDF gerado      : {PDF_OUT}")
    print(f"      Tamanho         : {size_mb:.2f} MB")
    print(f"      Páginas no PDF  : {actual_pages} (esperado: {expected_pages})")

    if actual_pages != expected_pages:
        print(
            f"      [AVISO] Contagem de páginas ({actual_pages}) difere do esperado ({expected_pages})!"
        )
        sys.exit(2)
    print("OK! E-book PDF A4 compilado com 100% de correspondência de páginas.")


if __name__ == "__main__":
    main()
