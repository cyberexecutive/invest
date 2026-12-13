# -*- coding: utf-8 -*-
r"""
Compilador da Landing Page oficial do E-book:
  "COMO INVESTIR E DOMINAR O DINHEIRO EM 2027"

Gera c:\invest\ebook.html (publicável em https://cyberexecutive.github.io/invest/ebook.html)
com checkout Cakto, preço R$ 47,00 + 20% OFF no Pix (R$ 37,60), nova logo dourada
All Solutions / Cyber Executive Academy e prévias reais do PDF A4.

Uso:
    python scripts/compile_ebook_landing.py
"""

import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
OUT_HTML = os.path.join(PROJECT_ROOT, "ebook.html")

CHECKOUT_URL = "https://pay.cakto.com.br/p33kshg_1457073"
CANONICAL_URL = "https://cyberexecutive.github.io/invest/ebook.html"
OG_IMAGE_URL = "https://cyberexecutive.github.io/invest/imagens/ebook-preview/og-ebook-2027.png"
BOOK_TITLE = "COMO INVESTIR E DOMINAR O DINHEIRO EM 2027"


def build_landing_html():
    html = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{BOOK_TITLE} | E-book Editorial A4 (Versão 1.0)</title>
  <meta name="description" content="Pare de perder dinheiro na poupança e em taxas invisíveis. 50 páginas A4 diretas ao ponto: 6 módulos, 30 lições ilustradas, 6 estudos de caso comentados, planos de ação e guia de bolso. R$ 47,00 ou R$ 37,60 no Pix (20% OFF)." />
  <meta name="keywords" content="como investir e dominar o dinheiro em 2027, ebook investimentos, educação financeira, renda fixa, tesouro direto, ações dividendos, fundos imobiliários fiis, bitcoin, carteira blindada" />
  <meta name="author" content="All Solutions — Cyber Executive Academy" />
  <meta name="robots" content="index, follow" />
  <meta name="theme-color" content="#040812" />

  <!-- Favicon & Ícone -->
  <link rel="icon" type="image/jpeg" href="imagens/logo-all-solutions-ebook.jpg" />
  <link rel="apple-touch-icon" href="imagens/logo-all-solutions-ebook.jpg" />

  <!-- Canonical -->
  <link rel="canonical" href="{CANONICAL_URL}" />

  <!-- Open Graph / WhatsApp / Facebook / Instagram -->
  <meta property="og:site_name" content="All Solutions • Cyber Executive Academy" />
  <meta property="og:type" content="book" />
  <meta property="og:url" content="{CANONICAL_URL}" />
  <meta property="og:title" content="{BOOK_TITLE} — E-book Editorial A4" />
  <meta property="og:description" content="Manual direto ao ponto de 50 páginas A4: Renda Fixa Inteligente, Ações de Dividendos, FIIs, Bitcoin e Carteira Global. R$ 47,00 (20% OFF no Pix: R$ 37,60)." />
  <meta property="og:image" content="{OG_IMAGE_URL}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:locale" content="pt_BR" />

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{BOOK_TITLE}" />
  <meta name="twitter:description" content="50 páginas A4 sem enrolação: 6 módulos, 30 lições ilustradas, 6 estudos de caso e Guia de Bolso. R$ 37,60 no Pix (20% OFF)." />
  <meta name="twitter:image" content="{OG_IMAGE_URL}" />

  <!-- Fontes & Estilos -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;1,600&family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="css/ebook-landing.css?v=1.0" />

  <!-- Schema.org JSON-LD (Book + Offer + FAQPage) -->
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@graph": [
      {{
        "@type": "Book",
        "@id": "{CANONICAL_URL}#book",
        "name": "{BOOK_TITLE}",
        "bookFormat": "https://schema.org/EBook",
        "bookEdition": "Versão 1.0",
        "numberOfPages": 50,
        "inLanguage": "pt-BR",
        "image": "{OG_IMAGE_URL}",
        "description": "Guia prático e executivo em PDF A4 (50 páginas) sobre mentalidade financeira, orçamento 50/30/20, reserva de emergência, renda fixa inteligente, ações de dividendos, FIIs, Bitcoin e carteira global blindada.",
        "publisher": {{
          "@type": "Organization",
          "name": "All Solutions — Cyber Executive Academy"
        }},
        "offers": [
          {{
            "@type": "Offer",
            "name": "E-book PDF A4 — Pagamento à Vista no Pix (20% OFF)",
            "price": "37.60",
            "priceCurrency": "BRL",
            "availability": "https://schema.org/InStock",
            "url": "{CHECKOUT_URL}"
          }},
          {{
            "@type": "Offer",
            "name": "E-book PDF A4 — Valor Padrão Cartão",
            "price": "47.00",
            "priceCurrency": "BRL",
            "availability": "https://schema.org/InStock",
            "url": "{CHECKOUT_URL}"
          }}
        ]
      }},
      {{
        "@type": "FAQPage",
        "@id": "{CANONICAL_URL}#faq",
        "mainEntity": [
          {{
            "@type": "Question",
            "name": "Como funciona o desconto de 20% no Pix?",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "O valor padrão do e-book é R$ 47,00. Ao finalizar a compra pelo checkout seguro da Cakto selecionando Pix, você garante 20% de desconto imediato, pagando apenas R$ 37,60 com liberação instantânea."
            }}
          }},
          {{
            "@type": "Question",
            "name": "Como recebo o e-book após a compra?",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "A entrega é 100% automática e imediata. Assim que o pagamento é confirmado pela Cakto, o link para download do PDF A4 em alta resolução chega no seu e-mail em segundos."
            }}
          }},
          {{
            "@type": "Question",
            "name": "Posso ler no celular e também imprimir?",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "Sim. O e-book foi diagramado no formato A4 Editorial em fundo claro de alto contraste, garantindo leitura confortável em celulares, tablets e computadores, além de ser pronto para impressão com checklists práticos."
            }}
          }},
          {{
            "@type": "Question",
            "name": "Preciso ter muito dinheiro para aplicar o que o e-book ensina?",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "Não. Você começa estancando vazamentos invisíveis que devolvem de R$ 300 a R$ 800/mês ao seu bolso e aprende a investir no Tesouro Direto a partir de cerca de R$ 35, em FIIs a partir de R$ 10 e em frações de Bitcoin a partir de R$ 20."
            }}
          }}
        ]
      }}
    ]
  }}
  </script>
</head>
<body>

  <!-- BARRA SUPERIOR DE CONDIÇÃO PIX -->
  <div class="promo-bar">
    ⚡ CONDIÇÃO DIRETA NO PIX: <strong>20% OFF IMEDIATO</strong> — DE R$ 47,00 POR <strong>R$ 37,60</strong> • DOWNLOAD IMEDIATO EM PDF A4
  </div>

  <!-- HEADER MINIMALISTA -->
  <header class="site-header">
    <div class="container nav-inner">
      <a href="#" class="brand-wrap" aria-label="All Solutions — Cyber Executive Academy">
        <div class="brand-crest-ring">
          <img src="imagens/logo-all-solutions-ebook.jpg" alt="Logo All Solutions Cyber Executive Academy" />
        </div>
        <div class="brand-text">
          <span class="brand-main">ALL <span>SOLUTIONS</span></span>
          <span class="brand-sub">Cyber Executive Academy</span>
        </div>
      </a>

      <ul class="nav-links">
        <li><a href="#argumentos">A Matemática</a></li>
        <li><a href="#por-dentro">Por Dentro</a></li>
        <li><a href="#conteudo">6 Módulos</a></li>
        <li><a href="#oferta">Oferta Pix</a></li>
        <li><a href="#faq">Dúvidas</a></li>
      </ul>

      <a href="{CHECKOUT_URL}" target="_blank" rel="noopener" class="btn btn-pix btn-sm js-checkout-link">
        Baixar — R$ 37,60 no Pix
      </a>
    </div>
  </header>

  <!-- ==================== HERO SECTION ==================== -->
  <section class="hero">
    <div class="hero-grid-bg"></div>
    <div class="container">
      <div class="hero-layout">
        <!-- Coluna Copy -->
        <div>
          <div class="eyebrow-pill">
            <span class="eyebrow-dot"></span>
            <span>E-BOOK EDITORIAL A4 • 50 PÁGINAS • VERSÃO 1.0</span>
          </div>

          <h1 class="hero-title">
            COMO INVESTIR E <span class="txt-gold">DOMINAR O DINHEIRO</span> <span class="txt-emerald">EM 2027</span>
          </h1>

          <p class="hero-sub">
            Chega de trabalhar o ano inteiro para enriquecer o banco na poupança e ver o salário sumir antes do dia 20. Um <strong>manual executivo de 50 páginas, direto ao ponto</strong>, para estancar ralos invisíveis, lucrar com Renda Fixa, Ações, FIIs e Bitcoin — <strong>sem vídeos longos, sem enrolação e sem juridiquês</strong>.
          </p>

          <div class="hero-price-strip">
            <div class="hps-pix">
              <span class="hps-badge">20% OFF NO PIX</span>
              <span class="hps-value">R$ 37,60</span>
            </div>
            <div class="hps-divider"></div>
            <div class="hps-card">
              ou <strong>R$ 47,00</strong> no cartão<br />
              <span>Entrega imediata em PDF</span>
            </div>
          </div>

          <div class="hero-ctas">
            <a href="{CHECKOUT_URL}" target="_blank" rel="noopener" class="btn btn-pix btn-lg js-checkout-link">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/></svg>
              QUERO DOMINAR MEU DINHEIRO (20% OFF PIX)
            </a>
            <a href="#por-dentro" class="btn btn-ghost btn-lg">
              Espiar Páginas por Dentro ↓
            </a>
          </div>

          <div class="hero-trust">
            <span>
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><polyline points="20 6 9 17 4 12"/></svg>
              Download imediato via Cakto
            </span>
            <span>
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><polyline points="20 6 9 17 4 12"/></svg>
              PDF A4 (Celular, PC &amp; Impressão)
            </span>
            <span>
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><polyline points="20 6 9 17 4 12"/></svg>
              Garantia incondicional de 7 dias
            </span>
          </div>
        </div>

        <!-- Coluna Mockup 3D Editorial -->
        <div class="book-stage">
          <div class="book-glow"></div>
          <div class="book-3d" aria-label="Capa do E-book Como Investir e Dominar o Dinheiro em 2027">
            <div>
              <div class="book-top-tag">EDIÇÃO EDITORIAL A4 • VERSÃO 1.0</div>
              <div class="book-cover-title">
                COMO INVESTIR E <span class="b-gold">DOMINAR O DINHEIRO</span> <span class="b-emerald">EM 2027</span>
              </div>
            </div>

            <div class="book-crest">
              <img src="imagens/logo-all-solutions-ebook.jpg" alt="Selo All Solutions Cyber Executive Academy" />
            </div>

            <div class="book-quote">
              “Não é o quanto você ganha todo mês. É o quanto você investe e multiplica.”
            </div>

            <div class="book-foot">
              6 Módulos • 30 Lições • 50 Páginas A4
            </div>
          </div>

          <div class="book-floating-pill">
            ⚡ Economia de R$ 9,40 pagando no Pix
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ==================== SEÇÃO 1: ARGUMENTOS FATAIS ==================== -->
  <section class="section" id="argumentos">
    <div class="container">
      <div class="section-head">
        <div class="sec-tag sec-tag-rose">A MATEMÁTICA BRUTAL DE NÃO AGIR</div>
        <h2 class="section-title">A Conta Que o Seu Banco <span class="txt-gold">Não Quer Que Você Faça</span></h2>
        <p class="section-desc">
          Enquanto você adia aprender o básico sobre o próprio dinheiro, o sistema financeiro cobra uma fatura silenciosa todos os meses. Veja os números reais que você vai destravar dentro deste e-book:
        </p>
      </div>

      <div class="fatal-grid">
        <article class="fatal-card">
          <div class="fatal-num">-R$ 35.000</div>
          <h3 class="fatal-label">O Crime Silencioso da Poupança</h3>
          <p class="fatal-desc">
            R$ 50 mil deixados na poupança por 10 anos rendem mais de <strong>R$ 35 mil a menos</strong> do que no Tesouro Selic / CDB 100% CDI — com a mesma segurança.
          </p>
        </article>

        <article class="fatal-card warning">
          <div class="fatal-num">R$ 800/mês</div>
          <h3 class="fatal-label">Ralos Invisíveis na Sua Conta</h3>
          <p class="fatal-desc">
            Tarifas bancárias que a lei permite zerar, streamings esquecidos e o efeito Pix compulsivo drenam de <strong>R$ 300 a R$ 800 todo mês</strong> sem deixar rastro.
          </p>
        </article>

        <article class="fatal-card">
          <div class="fatal-num">97%</div>
          <h3 class="fatal-label">Perdem Buscando Atalhos</h3>
          <p class="fatal-desc">
            Estudos da FGV provam que 97% perdem no Day Trade. E títulos de capitalização ou promessas de “3% ao dia” em cripto existem apenas para transferir o seu dinheiro para terceiros.
          </p>
        </article>

        <article class="fatal-card positive">
          <div class="fatal-num">+R$ 260 mil</div>
          <h3 class="fatal-label">Só de Juros a Seu Favor</h3>
          <p class="fatal-desc">
            Aportando R$ 500/mês a 10% ao ano por 20 anos, apenas R$ 120 mil saem do seu bolso — <strong>mais de R$ 260 mil</strong> nascem puramente dos juros compostos.
          </p>
        </article>
      </div>

      <div class="roi-callout">
        <p class="roi-text">
          <strong>O argumento definitivo de retorno:</strong> este e-book custa <span class="em">R$ 37,60 no Pix</span> (menos que um pedido de delivery). Só ao cancelar <strong>uma única tarifa bancária de R$ 45/mês</strong> usando a Resolução nº 3.919 do Banco Central (Lição 05), o livro se paga na primeira hora de leitura e devolve <strong>R$ 540 por ano</strong> para o seu bolso.
        </p>
        <a href="{CHECKOUT_URL}" target="_blank" rel="noopener" class="btn btn-gold btn-lg js-checkout-link" style="white-space: nowrap;">
          Garantir por R$ 37,60 →
        </a>
      </div>
    </div>
  </section>

  <!-- ==================== SEÇÃO 2: POR DENTRO DO E-BOOK ==================== -->
  <section class="section section-alt" id="por-dentro">
    <div class="container">
      <div class="section-head">
        <div class="sec-tag sec-tag-gold">PROVA VISUAL REAL • SEM SURPRESAS</div>
        <h2 class="section-title">Espie <span class="txt-emerald">Por Dentro das 50 Páginas</span> Antes de Comprar</h2>
        <p class="section-desc">
          Nada de texto corrido cansativo gerado sem revisão. Cada página foi diagramada em formato editorial A4 de alto contraste — perfeita para ler no celular, computador ou imprimir. Clique em qualquer página para ampliar:
        </p>
      </div>

      <div class="preview-grid">
        <div class="preview-card js-preview" data-src="imagens/ebook-preview/preview-sumario.png" data-caption="Sumário Completo Clicável — 6 Módulos, 30 Lições, 6 Estudos de Caso e Apêndices">
          <div class="preview-thumb-wrap">
            <img src="imagens/ebook-preview/preview-sumario.png" alt="Prévia do Sumário Completo do E-book" loading="lazy" />
            <span class="preview-zoom-hint">🔍 Ampliar</span>
          </div>
          <h3 class="preview-title">Sumário Clicável</h3>
          <p class="preview-desc">Navegação instantânea pelas 50 páginas organizadas em ordem lógica de execução.</p>
        </div>

        <div class="preview-card js-preview" data-src="imagens/ebook-preview/preview-licao.png" data-caption="Lições Ilustradas (1 por Página) — Gráficos Vetoriais, 3 Pilares e Princípio de Ouro">
          <div class="preview-thumb-wrap">
            <img src="imagens/ebook-preview/preview-licao.png" alt="Prévia da Lição de Juros Compostos do E-book" loading="lazy" />
            <span class="preview-zoom-hint">🔍 Ampliar</span>
          </div>
          <h3 class="preview-title">30 Lições Ilustradas</h3>
          <p class="preview-desc">1 tema completo por página com ilustração vetorial, 3 pilares claros e síntese prática.</p>
        </div>

        <div class="preview-card js-preview" data-src="imagens/ebook-preview/preview-caso.png" data-caption="Estudos de Caso Comentados + Plano de Ação Prático Imprimível ao Final de Cada Módulo">
          <div class="preview-thumb-wrap">
            <img src="imagens/ebook-preview/preview-caso.png" alt="Prévia do Estudo de Caso Comentado e Checklist" loading="lazy" />
            <span class="preview-zoom-hint">🔍 Ampliar</span>
          </div>
          <h3 class="preview-title">Estudos de Caso &amp; Checklists</h3>
          <p class="preview-desc">Dilemas reais do cotidiano analisados + plano de ação com caixas para marcar.</p>
        </div>

        <div class="preview-card js-preview" data-src="imagens/ebook-preview/preview-guia.png" data-caption="Apêndice A — Guia de Bolso: Tabela de IR, Regra dos 4%, Mapa de Ativos e Carteira Modelo">
          <div class="preview-thumb-wrap">
            <img src="imagens/ebook-preview/preview-guia.png" alt="Prévia do Apêndice Guia de Bolso com Tabelas" loading="lazy" />
            <span class="preview-zoom-hint">🔍 Ampliar</span>
          </div>
          <h3 class="preview-title">Guia de Bolso &amp; Tabelas</h3>
          <p class="preview-desc">Alíquotas de IR, Regra dos 4%, limites do FGC e carteira equilibrada em uma só página.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- ==================== SEÇÃO 3: MAPA DOS 6 MÓDULOS ==================== -->
  <section class="section" id="conteudo">
    <div class="container">
      <div class="section-head">
        <div class="sec-tag sec-tag-emerald">ROTEIRO COMPLETO DO ZERO À CARTEIRA BLINDADA</div>
        <h2 class="section-title">O Que Você Vai Dominar em <span class="txt-gold">Cada Módulo</span></h2>
        <p class="section-desc">
          30 lições práticas distribuídas em 6 módulos progressivos — cada um encerrado com um Estudo de Caso Comentado e um Plano de Ação de execução imediata.
        </p>
      </div>

      <div class="modules-grid">
        <article class="mod-card">
          <div class="mod-head">
            <span class="mod-num">MÓDULO 01</span>
            <h3 class="mod-title">Mentalidade Financeira &amp; O Jogo do Dinheiro</h3>
          </div>
          <ul class="mod-list">
            <li>O Paradoxo do Salário Alto e como escapar da corrida dos ratos</li>
            <li>As Regras de Ouro de Warren Buffett e o Círculo de Competência</li>
            <li>A Matemática dos Juros Compostos: Devedor vs. Investidor</li>
            <li>O Sistema dos 3 Potes (Sobrevivência, Paz &amp; Liberdade)</li>
            <li>Raio-X dos vazamentos, Conta Essencial Gratuita e Regra das 48h</li>
          </ul>
          <div class="mod-case-tag">★ Estudo de Caso 01: O Dilema do 13º Salário e da Promoção + Checklist</div>
        </article>

        <article class="mod-card">
          <div class="mod-head">
            <span class="mod-num">MÓDULO 02</span>
            <h3 class="mod-title">Orçamento sem Neura, Faxina &amp; Reserva Anti-Crise</h3>
          </div>
          <ul class="mod-list">
            <li>O Método 50/30/20 simplificado (sem planilhas neuróticas)</li>
            <li>Faxina dos boletos fantasmas: recuperando R$ 300 a R$ 800/mês</li>
            <li>Cartão de crédito: milhas, cashback e 30 dias rendendo no CDI sem juros</li>
            <li>Método Bola de Neve e negociação estratégica para zerar dívidas</li>
            <li>A Sagrada Reserva de Emergência: quanto guardar e onde NUNCA deixar</li>
          </ul>
          <div class="mod-case-tag">★ Estudo de Caso 02: O Radiador Estourou no Dia 27 + Checklist</div>
        </article>

        <article class="mod-card">
          <div class="mod-head">
            <span class="mod-num">MÓDULO 03</span>
            <h3 class="mod-title">Renda Fixa Inteligente &amp; O Fim da Poupança</h3>
          </div>
          <ul class="mod-list">
            <li>Por que a poupança perde da inflação e enriquece apenas o banco</li>
            <li>Guia definitivo do Tesouro Direto: Selic, IPCA+ e Prefixado</li>
            <li>CDB, LCI e LCA: a matemática real da isenção de Imposto de Renda</li>
            <li>Fundo Garantidor de Créditos (FGC): proteção até R$ 250 mil por banco</li>
            <li>Montando uma Escada de Vencimentos (Bond Ladder) para liquidez contínua</li>
          </ul>
          <div class="mod-case-tag">★ Estudo de Caso 03: A Ligação do Gerente Oferecendo Capitalização + Checklist</div>
        </article>

        <article class="mod-card">
          <div class="mod-head">
            <span class="mod-num">MÓDULO 04</span>
            <h3 class="mod-title">Renda Variável: Ações de Valor, Dividendos &amp; FIIs</h3>
          </div>
          <ul class="mod-list">
            <li>Bolsa sem mito: torne-se sócio de negócios reais e fuja do Day Trade</li>
            <li>Fundos Imobiliários (FIIs): receba “aluguel” mensal isento de IR</li>
            <li>Método dos Dividendos Inteligentes (Luiz Barsi &amp; Preço-Teto)</li>
            <li>O Filtro BESST: os 5 setores perenes que sobrevivem a qualquer crise</li>
            <li>Psicologia do mercado: Sr. Mercado e como comprar em liquidações</li>
          </ul>
          <div class="mod-case-tag">★ Estudo de Caso 04: O Ibovespa Desaba 4,5% no Noticiário + Checklist</div>
        </article>

        <article class="mod-card">
          <div class="mod-head">
            <span class="mod-num">MÓDULO 05</span>
            <h3 class="mod-title">Criptoativos, Bitcoin &amp; A Nova Fronteira Digital</h3>
          </div>
          <ul class="mod-list">
            <li>Bitcoin: a escassez absoluta dos 21 milhões e o ciclo do Halving</li>
            <li>Projetos sérios (BTC/ETH) vs. memecoins e pirâmides Ponzi</li>
            <li>Custódia própria: Hot Wallets, Cold Wallets e proteção da Seed Phrase</li>
            <li>Estratégia DCA: acumulando com aportes automáticos e zero estresse</li>
            <li>Assimetria convexa: a regra prudente dos 2% a 5% da carteira</li>
          </ul>
          <div class="mod-case-tag">★ Estudo de Caso 05: A Dica Quente do Primo no Churrasco + Checklist</div>
        </article>

        <article class="mod-card">
          <div class="mod-head">
            <span class="mod-num">MÓDULO 06</span>
            <h3 class="mod-title">A Carteira Blindada, Rebalanceamento &amp; Liberdade</h3>
          </div>
          <ul class="mod-list">
            <li>Portfólio All-Weather de Ray Dalio: prosperando nas 4 estações econômicas</li>
            <li>Internacionalização: Dólar, ETFs e S&amp;P 500 contra o Risco Brasil</li>
            <li>O Número da Liberdade Financeira: Regra dos 4% (Estudo de Trinity)</li>
            <li>Rebalanceamento em 15 minutos por mês comprando na baixa no automático</li>
            <li>Os 5 Mandamentos da Riqueza Duradoura para enriquecer com paz</li>
          </ul>
          <div class="mod-case-tag">★ Estudo de Caso 06: Como Alocar uma Bolada de R$ 50.000 + Checklist</div>
        </article>
      </div>

      <div class="appendices-strip">
        <div class="app-card">
          <span class="app-badge">APÊNDICE A</span>
          <div>
            <h4>Guia de Bolso: Números, Tabelas &amp; Alocação Modelo</h4>
            <p>Tabela de IR regressivo, tabela da Regra dos 4% (de R$ 3 mil a R$ 20 mil/mês), mapa de garantias e barra visual da carteira equilibrada (45/25/15/10/5).</p>
          </div>
        </div>
        <div class="app-card">
          <span class="app-badge">APÊNDICE B</span>
          <div>
            <h4>Glossário Essencial do Investidor (16 Termos)</h4>
            <p>Selic, CDI, IPCA, FGC, Marcação a Mercado, BESST, Dividend Yield, DCA, ETF, Halving, Cold Wallet e Seed Phrase traduzidos em português cristalino.</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ==================== SEÇÃO 4: FILTRO DIRETO ==================== -->
  <section class="section section-alt">
    <div class="container">
      <div class="section-head">
        <div class="sec-tag sec-tag-gold">TRANSPARÊNCIA TOTAL ANTES DE COMPRAR</div>
        <h2 class="section-title">Este E-book é Para Você?</h2>
      </div>

      <div class="filter-grid">
        <div class="filter-box yes">
          <h3>✓ SIM, é para você se...</h3>
          <ul class="filter-list">
            <li><span class="f-icon">✓</span><span>Quer entrar em 2027 com um plano claro para fazer o dinheiro sobrar e render acima da inflação todos os meses.</span></li>
            <li><span class="f-icon">✓</span><span>Não tem paciência para 40 horas de videoaulas enroladas e prefere um guia visual, objetivo e consultável em minutos.</span></li>
            <li><span class="f-icon">✓</span><span>Está cansado de deixar dinheiro na poupança ou cair em papo de gerente oferecendo capitalização e fundos caros.</span></li>
            <li><span class="f-icon">✓</span><span>Deseja construir renda passiva mensal (FIIs e Dividendos) e blindar parte do patrimônio em Dólar e Bitcoin com segurança.</span></li>
          </ul>
        </div>

        <div class="filter-box no">
          <h3>✕ NÃO é para você se...</h3>
          <ul class="filter-list">
            <li><span class="f-icon">✕</span><span>Você procura promessas milagrosas de “ficar rico até sexta-feira” ou esquemas de ganho fixo diário.</span></li>
            <li><span class="f-icon">✕</span><span>Quer dicas de Day Trade, apostas esportivas, robôs mágicos ou sinais de moedas especulativas.</span></li>
            <li><span class="f-icon">✕</span><span>Não está disposto a reservar 15 minutos por mês para cuidar do próprio patrimônio com disciplina.</span></li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <!-- ==================== SEÇÃO 5: OFERTA IRRECUSÁVEL ==================== -->
  <section class="section" id="oferta">
    <div class="container">
      <div class="offer-wrap">
        <div class="offer-crest">
          <img src="imagens/logo-all-solutions-ebook.jpg" alt="All Solutions — Cyber Executive Academy" />
        </div>

        <div class="sec-tag sec-tag-emerald">ACESSO VITALÍCIO • ENTREGA AUTOMÁTICA</div>
        <h2 class="offer-title">{BOOK_TITLE}</h2>
        <p class="offer-sub">E-book Editorial A4 (Versão 1.0 • 50 Páginas) • Download imediato em PDF de alta resolução</p>

        <ul class="offer-checklist">
          <li><span class="chk">✓</span><span><strong>50 páginas A4 diagramadas</strong> (leitura em tela + impressão)</span></li>
          <li><span class="chk">✓</span><span><strong>6 Módulos &amp; 30 Lições Ilustradas</strong> com gráficos vetoriais</span></li>
          <li><span class="chk">✓</span><span><strong>6 Estudos de Caso Comentados</strong> da vida real</span></li>
          <li><span class="chk">✓</span><span><strong>6 Planos de Ação Imprimíveis</strong> com checklists</span></li>
          <li><span class="chk">✓</span><span><strong>Guia de Bolso completo</strong> (IR, Regra 4% e Carteira Modelo)</span></li>
          <li><span class="chk">✓</span><span><strong>Glossário de 16 termos</strong> sem juridiquês</span></li>
        </ul>

        <div class="pricing-compare">
          <div class="price-option card-opt">
            <div class="po-top">
              <span class="po-label">Cartão de Crédito</span>
            </div>
            <div class="po-price">R$ 47,00</div>
            <div class="po-note">Valor padrão no checkout seguro Cakto</div>
          </div>

          <div class="price-option pix-opt">
            <div class="po-top">
              <span class="po-label">⚡ Pagamento no Pix</span>
              <span class="po-discount-pill">20% DE DESCONTO</span>
            </div>
            <div>
              <span class="po-old">R$ 47,00</span>
              <span class="po-price">R$ 37,60</span>
            </div>
            <div class="po-note">Economia imediata de <strong>R$ 9,40</strong> • Liberação em segundos</div>
          </div>
        </div>

        <a href="{CHECKOUT_URL}" target="_blank" rel="noopener" class="btn btn-pix btn-xl js-checkout-link">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/></svg>
          SIM! QUERO BAIXAR AGORA POR R$ 37,60 NO PIX
        </a>

        <div class="offer-meta-row">
          <span>🔒 Checkout 100% Criptografado (Cakto)</span>
          <span>📩 Receba no E-mail em Segundos</span>
          <span>📱 Celular, Tablet, PC e Impressão A4</span>
        </div>

        <div class="guarantee-strip">
          <div class="g-badge">
            <strong>7</strong>
            DIAS
          </div>
          <p>
            <strong>Garantia Blindada de Risco Zero:</strong> baixe o e-book, leia os 6 módulos, use os checklists e o Guia de Bolso. Se em até 7 dias você não sentir que este guia vale muitas vezes mais do que R$ 37,60, basta solicitar reembolso integral diretamente pela Cakto — sem perguntas e sem burocracia.
          </p>
        </div>
      </div>
    </div>
  </section>

  <!-- ==================== SEÇÃO 6: FAQ ==================== -->
  <section class="section section-alt" id="faq">
    <div class="container">
      <div class="section-head">
        <div class="sec-tag sec-tag-gold">RESPOSTAS DIRETAS</div>
        <h2 class="section-title">Perguntas Frequentes</h2>
      </div>

      <div class="faq-list">
        <div class="faq-item active">
          <button class="faq-q" type="button">
            <span>Como garanto os 20% de desconto no Pix (R$ 37,60)?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-a">
            <div class="faq-a-inner">
              É automático: clique em qualquer botão desta página para abrir o checkout oficial da Cakto. Ao selecionar a opção <strong>Pix</strong>, o desconto de 20% é aplicado sobre o valor de R$ 47,00, fechando em <strong>R$ 37,60</strong> com liberação instantânea do download.
            </div>
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-q" type="button">
            <span>Como e quando recebo o e-book após pagar?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-a">
            <div class="faq-a-inner">
              A entrega é 100% digital e imediata. Assim que o pagamento é confirmado pela Cakto (no Pix leva poucos segundos), você recebe um e-mail com o link direto para baixar o PDF em alta resolução e guardá-lo para sempre.
            </div>
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-q" type="button">
            <span>Consigo ler bem no celular e também imprimir em casa?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-a">
            <div class="faq-a-inner">
              Sim! O arquivo foi diagramado no padrão editorial A4 com fundo branco limpo, tipografia de alto contraste e sumário clicável. Fica ótimo em celulares, tablets e computadores, além de ser econômico e nítido para quem gosta de imprimir e marcar os checklists à caneta.
            </div>
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-q" type="button">
            <span>Sou iniciante total e ganho pouco. Este guia serve para mim?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-a">
            <div class="faq-a-inner">
              Serve perfeitamente — ele foi escrito em português claro, sem jargões. Você começa justamente aprendendo a liberar de R$ 300 a R$ 800/mês que hoje vazam sem perceber, e descobre como aplicar desde R$ 10 em FIIs, R$ 20 em frações de Bitcoin e cerca de R$ 35 no Tesouro Direto.
            </div>
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-q" type="button">
            <span>Este produto é um curso em vídeo ou um e-book em PDF?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-a">
            <div class="faq-a-inner">
              É um <strong>E-book Editorial completo em PDF (50 páginas A4)</strong> — criado exatamente para quem quer dominar todo o método em poucas horas de leitura direta e ter um manual permanente de consulta rápida, sem depender de plataforma ou assistir horas de vídeos.
            </div>
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-q" type="button">
            <span>A compra pela Cakto é segura? E a garantia?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-a">
            <div class="faq-a-inner">
              Totalmente segura. Todo o processamento do pagamento e a entrega automática são feitos pela Cakto com criptografia bancária, e você conta com <strong>7 dias de garantia incondicional</strong> para avaliar o material sem nenhum risco.
            </div>
          </div>
        </div>
      </div>

      <div style="text-align: center; margin-top: 38px;">
        <a href="{CHECKOUT_URL}" target="_blank" rel="noopener" class="btn btn-gold btn-lg js-checkout-link">
          Quero Garantir Meu E-book Agora — R$ 37,60 no Pix →
        </a>
      </div>
    </div>
  </section>

  <!-- ==================== FOOTER ==================== -->
  <footer class="site-footer">
    <div class="container">
      <div class="footer-brand">
        <div class="brand-crest-ring" style="width:38px; height:38px;">
          <img src="imagens/logo-all-solutions-ebook.jpg" alt="All Solutions" />
        </div>
        <div class="brand-text" style="text-align:left;">
          <span class="brand-main">ALL <span>SOLUTIONS</span></span>
          <span class="brand-sub">Cyber Executive Academy</span>
        </div>
      </div>
      <p class="footer-copy">
        © All Solutions • Cyber Executive Academy — Todos os direitos reservados • E-book Versão 1.0
      </p>
      <p class="footer-disclaimer">
        <strong>Aviso Legal:</strong> Todo o conteúdo deste e-book possui caráter estritamente educacional e informativo, não constituindo recomendação personalizada de compra, venda ou manutenção de ativos financeiros ou valores mobiliários (Resolução CVM nº 20). Investimentos envolvem riscos; rentabilidade passada não garante resultados futuros.
      </p>
    </div>
  </footer>

  <!-- BARRA STICKY MOBILE -->
  <div class="mobile-sticky-cta" aria-label="Oferta rápida no Pix">
    <div class="msc-price">
      <small>20% OFF no Pix</small>
      <strong>R$ 37,60</strong>
    </div>
    <a href="{CHECKOUT_URL}" target="_blank" rel="noopener" class="btn btn-pix btn-sm js-checkout-link" style="flex:1;">
      Baixar E-book Agora →
    </a>
  </div>

  <!-- LIGHTBOX DE AMPLIAÇÃO DAS PRÉVIAS -->
  <div class="lightbox" id="preview-lightbox" role="dialog" aria-modal="true" aria-label="Prévia ampliada do e-book">
    <div class="lightbox-inner">
      <button type="button" class="lightbox-close" id="lightbox-close" aria-label="Fechar">×</button>
      <img id="lightbox-img" src="" alt="Prévia ampliada" />
      <div class="lightbox-cap" id="lightbox-cap"></div>
    </div>
  </div>

  <script>
  document.addEventListener('DOMContentLoaded', () => {{
    // 1. FAQ Accordion
    const items = document.querySelectorAll('.faq-item');
    items.forEach((item) => {{
      const btn = item.querySelector('.faq-q');
      const ans = item.querySelector('.faq-a');
      if (item.classList.contains('active') && ans) {{
        ans.style.maxHeight = ans.scrollHeight + 'px';
      }}
      btn.addEventListener('click', () => {{
        const open = item.classList.contains('active');
        items.forEach((other) => {{
          other.classList.remove('active');
          const oa = other.querySelector('.faq-a');
          if (oa) oa.style.maxHeight = null;
        }});
        if (!open) {{
          item.classList.add('active');
          ans.style.maxHeight = ans.scrollHeight + 'px';
        }}
      }});
    }});

    // 2. Lightbox de prévia das páginas do e-book
    const lb = document.getElementById('preview-lightbox');
    const lbImg = document.getElementById('lightbox-img');
    const lbCap = document.getElementById('lightbox-cap');
    const lbClose = document.getElementById('lightbox-close');

    document.querySelectorAll('.js-preview').forEach((card) => {{
      card.addEventListener('click', () => {{
        lbImg.src = card.dataset.src;
        lbCap.textContent = card.dataset.caption || '';
        lb.classList.add('open');
      }});
    }});

    const closeLb = () => lb.classList.remove('open');
    lbClose.addEventListener('click', closeLb);
    lb.addEventListener('click', (e) => {{ if (e.target === lb) closeLb(); }});
    document.addEventListener('keydown', (e) => {{ if (e.key === 'Escape') closeLb(); }});

    // 3. Propagação automática de parâmetros UTM / tracking para o checkout Cakto
    const qs = window.location.search;
    if (qs && qs.length > 1) {{
      document.querySelectorAll('.js-checkout-link').forEach((a) => {{
        const sep = a.href.includes('?') ? '&' : '?';
        a.href = a.href + sep + qs.substring(1);
      }});
    }}
  }});
  </script>
</body>
</html>
'''
    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Landing page gerada com sucesso: {OUT_HTML} ({len(html):,} bytes)")


if __name__ == "__main__":
    build_landing_html()
