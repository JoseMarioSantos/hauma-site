# Gera os fragmentos HTML dos artigos e da listagem de Notícias e Artigos.
import os, html
D = os.path.dirname(os.path.abspath(__file__))

AUTOR = ('<p class="font-body-sm text-body-sm text-on-surface-variant">Por <strong class="text-on-surface">José Mario dos Santos</strong>, '
         'economista (Corecon/SP nº 33.092)</p>')

def paras(txt):
    out = []
    for p in [p.strip() for p in txt.strip().split('\n\n') if p.strip()]:
        out.append('<p>%s</p>' % html.escape(p, quote=False))
    return '\n'.join(out)

def artigo(slug_id, titulo, corpo, extra=''):
    return ('<!-- ==================== ARTIGO ==================== -->\n'
            '<section id="%s" class="px-margin-mobile py-space-xl flex flex-col gap-space-md">'
            '<article class="max-w-3xl flex flex-col gap-space-md">'
            '<a class="inline-flex items-center gap-1 font-body-sm text-body-sm text-secondary hover:underline" href="/noticias">'
            '<span class="material-symbols-outlined text-[18px]">arrow_back</span>Notícias e Artigos</a>'
            '<div class="flex flex-col gap-space-xs">'
            '<span class="font-label-badge text-label-badge uppercase tracking-widest text-secondary">Artigo</span>'
            '<h1 class="font-display-hero-mobile text-display-hero-mobile lg:font-display-hero lg:text-display-hero text-on-surface">%s</h1>'
            + AUTOR + '</div>'
            '<div class="flex flex-col gap-space-md font-body-lg text-body-lg text-on-surface-variant leading-relaxed">\n%s\n</div>'
            '%s'
            '<div class="mt-space-md bg-surface-container p-space-md rounded-xl shadow-sm flex flex-col sm:flex-row sm:items-center justify-between gap-space-sm">'
            '<p class="font-body-md text-body-md text-on-surface">Quer aplicar essa leitura às decisões da sua empresa?</p>'
            '<a class="inline-flex items-center justify-center gap-2 h-11 px-space-md rounded-lg bg-secondary text-on-secondary font-label-executive text-label-executive uppercase tracking-wider" href="/contato#diagnostico-form">'
            '<span class="material-symbols-outlined text-[18px]">event_available</span>Agendar conversa</a></div>'
            '</article></section>\n') % (slug_id, titulo, corpo, extra)

ECONOMISTA = """
Essa pergunta costuma soar estranha para o empresário de porte médio. Existe uma crença comum de que economista é coisa de empresa grande, com departamento financeiro robusto e diretoria especializada.

Na prática, é justamente o contrário. E o engano começa numa ideia ainda mais restrita: a de que economista serve só para analisar taxa de câmbio, juros e inflação.

O campo da economia de empresas vai muito além disso. Trata da estrutura econômica do negócio: como ele gera receita, organiza custos e constrói resultados sólidos. Trata de decisões de organização: o que produzir internamente e o que contratar de terceiros, como equilibrar gestão e propriedade em empresas familiares, como desenvolver as capacitações que diferenciam um negócio do concorrente. Trata de estratégia competitiva, precificação, análise de mercado e decisão sob incerteza.

E trata também de como o mercado em que você atua está estruturado: se ele é concentrado ou pulverizado, como seus concorrentes reagem às suas decisões, que barreiras protegem ou ameaçam sua posição.

Entender essa dinâmica muda completamente a forma como uma empresa define preço, planeja expansão ou reage a um novo concorrente que chega no bairro.

É justamente a empresa familiar, de médio porte, que mais perde dinheiro por não ter esse tipo de leitura. Não apenas pela falta de previsibilidade do câmbio ou da taxa de juros, mas por decisões estruturais tomadas no improviso: preço definido por intuição, terceirização decidida por economia aparente, reação a um concorrente sem entender o jogo que está sendo jogado.

Não é sobre contratar um economista em tempo integral. A maioria das empresas desse porte não precisa disso.

É sobre ter, em algum momento do processo de decisão, alguém que traduza essas ferramentas para a realidade do seu negócio. Antes que o mercado faça essa tradução por você, da forma mais cara possível.

A pergunta não é se você precisa de um economista todos os dias. É se você tem alguém para consultar quando a decisão importa.
"""

CURVA_A = """
Muito se fala sobre a Selic. Mas existe uma diferença importante entre o juro que o Banco Central define hoje e os juros que o mercado negocia para o futuro.

É aí que entra a chamada curva de juros. De forma simples, ela mostra as taxas associadas a diferentes prazos (meses, um ano, dois anos, cinco anos) e ajuda a entender como o mercado está precificando o cenário econômico ao longo do tempo.

O ponto mais interessante é que a curva não olha apenas para a decisão atual do Banco Central. Ela incorpora expectativas sobre inflação, atividade econômica, câmbio, política monetária, risco e também as incertezas que existem em horizontes mais longos.
"""
CURVA_B = """
Por isso, é perfeitamente possível que o mercado espere uma redução da Selic no futuro e, ainda assim, determinadas taxas mais longas permaneçam elevadas. Isso acontece porque uma taxa de prazo maior não representa apenas uma expectativa sobre a próxima decisão do Copom. Ela também carrega um prêmio pelo risco de manter aquele capital comprometido por mais tempo.

É justamente por isso que acompanhar apenas a Selic pode contar uma parte pequena da história.

Para uma empresa, por exemplo, não importa somente saber quanto está a Selic hoje. Também importa entender a que taxa o mercado está disposto a financiar os próximos anos, porque isso influencia o custo dos financiamentos, a precificação dos títulos, as decisões de investimento e, de forma mais ampla, o custo de capital da economia.

A curva de juros funciona quase como uma fotografia das expectativas e dos riscos que o mercado está atribuindo aos diferentes horizontes de tempo. Mas existe um cuidado importante: ela não é uma previsão perfeita do futuro. Ler uma taxa futura como se o mercado estivesse dizendo exatamente onde estará a Selic naquela data ignora os prêmios de risco presentes nessas taxas.

E talvez seja justamente isso que torne a curva tão interessante. A Selic nos diz muito sobre a política monetária agora. A curva ajuda a entender como o mercado está precificando o caminho daqui para frente.
"""
import sys as _sys, math as _math
_sys.path.insert(0, D)
from curva_dados import CURVA

def _br(v, casas=2):
    return ('%.*f' % (casas, v)).replace('.', ',')

def grafico_curva(c):
    pts = c['pontos']; n = len(pts); est = set(c.get('estimados', []))
    W, H = 760, 360; L, R, T, B = 56, 24, 28, 44
    vals = [v for _, v in pts]
    lo = _math.floor(min(vals) * 2) / 2 - 0.5; hi = _math.ceil(max(vals) * 2) / 2
    x = lambda i: L + i * (W - L - R) / (n - 1)
    y = lambda v: T + (hi - v) / (hi - lo) * (H - T - B)
    g = []
    t = lo
    while t <= hi + 1e-9:
        g.append('<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="#e7e4dc" stroke-width="1"/>' % (L, W - R, y(t), y(t)))
        g.append('<text x="%d" y="%.1f" text-anchor="end" dominant-baseline="middle" font-size="12" fill="#4a5466">%s%%</text>' % (L - 8, y(t), _br(t, 1)))
        t += 0.5
    for i, (lab, _) in enumerate(pts):
        g.append('<text x="%.1f" y="%d" text-anchor="middle" font-size="12" fill="#4a5466">%s</text>' % (x(i), H - B + 22, lab))
    path = ' '.join(('M' if i == 0 else 'L') + '%.1f %.1f' % (x(i), y(v)) for i, (_, v) in enumerate(pts))
    g.append('<path d="%s" fill="none" stroke="#2a78d6" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>' % path)
    imax = max(range(n), key=lambda i: pts[i][1])
    for i, (lab, v) in enumerate(pts):
        if lab in est:
            g.append('<circle cx="%.1f" cy="%.1f" r="4.5" fill="#ffffff" stroke="#2a78d6" stroke-width="2"/>' % (x(i), y(v)))
        else:
            g.append('<circle cx="%.1f" cy="%.1f" r="4.5" fill="#2a78d6" stroke="#ffffff" stroke-width="2"/>' % (x(i), y(v)))
    for i in sorted({0, imax, n - 1}):
        anchor = 'start' if i == 0 else ('end' if i == n - 1 else 'middle')
        dx = 6 if i == 0 else (-6 if i == n - 1 else 0)
        g.append('<text x="%.1f" y="%.1f" text-anchor="%s" font-size="13" font-weight="600" fill="#13233a">%s%%</text>' % (x(i) + dx, y(pts[i][1]) + (22 if i == 0 else -12), anchor, _br(pts[i][1])))
    # hit targets (one column per point) for the tooltip
    colw = (W - L - R) / (n - 1)
    for i, (lab, v) in enumerate(pts):
        g.append('<rect class="cj-hit" data-i="%d" x="%.1f" y="%d" width="%.1f" height="%d" fill="transparent"/>' % (i, x(i) - colw / 2, T, colw, H - T - B))
    g.append('<line class="cj-cross" x1="0" x2="0" y1="%d" y2="%d" stroke="#6f7480" stroke-width="1" visibility="hidden"/>' % (T, H - B))
    svg = ('<svg viewBox="0 0 %d %d" class="w-full h-auto" role="img" aria-labelledby="cj-tit cj-desc" font-family="Inter, sans-serif">'
           '<title id="cj-tit">Curva de juros prefixada no Brasil, %s</title>'
           '<desc id="cj-desc">Taxa de %s%% a.a. em %s, máxima de %s%% a.a. em %s e %s%% a.a. em %s.</desc>%s</svg>') % (
               W, H, c['data'], _br(pts[0][1]), pts[0][0], _br(pts[imax][1]), pts[imax][0], _br(pts[-1][1]), pts[-1][0], ''.join(g))
    linhas = ''.join('<tr class="border-t border-outline-variant"><td class="py-1 pr-4">%s%s</td><td class="py-1 text-right tabular-nums">%s%%</td></tr>' % (lab, ' (estimado)' if lab in est else '', _br(v, 4)) for lab, v in pts)
    dados = ','.join('["%s",%s,%d]' % (lab, v, 1 if lab in est else 0) for lab, v in pts)
    js = ('(function(){var d=[' + dados + '],box=document.getElementById("cj"),tip=document.getElementById("cj-tip"),svg=box.querySelector("svg"),cross=svg.querySelector(".cj-cross");'
          'function f(v){return v.toFixed(2).replace(".",",")}'
          'svg.querySelectorAll(".cj-hit").forEach(function(r){r.addEventListener("pointerenter",function(){var i=+r.dataset.i,b=r.getBBox(),cx=b.x+b.width/2,s=box.clientWidth/' + str(W) + ';'
          'cross.setAttribute("x1",cx);cross.setAttribute("x2",cx);cross.setAttribute("visibility","visible");'
          'tip.textContent=d[i][0]+": "+f(d[i][1])+"% a.a."+(d[i][2]?" (estimado)":"");tip.classList.remove("hidden");'
          'var left=cx*s-tip.offsetWidth/2;left=Math.max(0,Math.min(box.clientWidth-tip.offsetWidth,left));tip.style.left=left+"px";tip.style.top="0px";});});'
          'svg.addEventListener("pointerleave",function(){tip.classList.add("hidden");cross.setAttribute("visibility","hidden");});})();')
    return ('<figure class="flex flex-col gap-2 my-space-xs">'
            '<div class="bg-white rounded-xl shadow-sm p-space-sm sm:p-space-md">'
            '<p class="font-body-md text-body-md font-semibold text-on-surface">Curva de juros prefixada no Brasil</p>'
            '<p class="font-body-sm text-body-sm text-on-surface-variant mb-2">% a.a., base 252, por prazo</p>'
            '<div class="relative" id="cj">' + svg +
            '<div id="cj-tip" class="pointer-events-none absolute hidden rounded-md bg-[#13233a] px-2 py-1 text-[13px] text-white shadow-md whitespace-nowrap"></div></div>'
            '<details class="mt-2 font-body-sm text-body-sm text-on-surface-variant"><summary class="cursor-pointer text-secondary">Ver dados em tabela</summary>'
            '<table class="mt-2 w-full max-w-xs"><thead><tr><th class="text-left py-1 pr-4 font-semibold">Prazo</th><th class="text-right py-1 font-semibold">Taxa</th></tr></thead><tbody>' + linhas + '</tbody></table></details>'
            '</div>'
            '<figcaption class="font-body-sm text-body-sm text-on-surface-variant">Fonte: ' + c['fonte'] + ', fechamento de ' + c['data'] + '.'
            + ((' Os prazos de ' + ' e '.join(sorted(est, key=[l for l, _ in pts].index)) + ' (pontos vazados) são estimados, não oficiais.') if est else '')
            + ((' ' + c['nota']) if c.get('nota') else '')
            + '</figcaption></figure>'
            '<script>' + js + '</script>')

GRAFICO = grafico_curva(CURVA)
REFS = ('<p class="font-body-sm text-body-sm text-outline border-t border-outline-variant pt-space-sm">'
        'Esse tema é discutido tanto em referências clássicas de economia monetária e renda fixa, como Mishkin e Fabozzi, quanto em trabalhos como '
        'Campbell &amp; Shiller (1991), Diebold &amp; Li (2006), Tabak &amp; Tabata (2004), Shousha (2008) e estudos do Banco Central sobre a estrutura a termo das taxas de juros.</p>')

T_ECON = 'Sua empresa precisa de um economista?'
T_CURVA = 'Além da Selic: o que a curva de juros mostra'

art_econ = artigo('artigo', T_ECON, paras(ECONOMISTA))
art_curva = artigo('artigo', T_CURVA, paras(CURVA_A) + '\n' + GRAFICO + '\n' + paras(CURVA_B), REFS)


CTRL_A = """
A Controladoria Estratégica vai muito além de acompanhar resultados, elaborar relatórios e garantir a conformidade dos processos. Seu verdadeiro papel é conectar informações financeiras, indicadores de desempenho e planejamento estratégico para apoiar decisões mais assertivas.

Em um mercado cada vez mais dinâmico, não basta saber quanto a empresa faturou ou gastou. É preciso compreender por que os resultados aconteceram, quais riscos estão envolvidos e quais oportunidades podem impulsionar o crescimento.

É nesse contexto que a Controladoria se torna uma parceira estratégica da gestão, contribuindo para:
"""
CTRL_LISTA = [('query_stats', 'Decisões baseadas em dados confiáveis'),
              ('track_changes', 'Planejamento orçamentário e acompanhamento de indicadores'),
              ('savings', 'Otimização de custos e melhoria da rentabilidade'),
              ('trending_up', 'Análise de cenários e antecipação de riscos'),
              ('handshake', 'Alinhamento entre estratégia, operação e resultados')]
CTRL_B = """
Quando integrada ao Business Intelligence, a Controladoria amplia sua capacidade analítica, transforma dados em informações relevantes e oferece à liderança uma visão mais clara do negócio.

Afinal, controlar é entender o presente. Planejar é preparar o futuro. E a estratégia está em conectar os dois para gerar resultados sustentáveis.
"""
CTRL_FECHO = ('<p class="font-headline-sm text-headline-sm italic text-on-surface border-l-4 border-secondary pl-space-md">'
              'Controladoria estratégica não é apenas explicar os números do passado. É contribuir para construir os resultados do futuro.</p>')
lista_ctrl = ('<ul class="flex flex-col gap-2 bg-surface-container p-space-md rounded-xl shadow-sm">' +
              ''.join('<li class="flex items-center gap-3 text-on-surface"><span class="material-symbols-outlined text-[22px] text-secondary">%s</span>%s</li>' % it for it in CTRL_LISTA) +
              '</ul>')
T_CTRL = 'Controladoria Estratégica: transformar números em decisões que geram valor'
CTRL_IMG = ('<figure><img class="w-full h-auto rounded-xl shadow-sm" src="/img/controladoria-estrategica.webp" width="800" height="784" '
            'alt="Arte Controladoria Estratégica: mais do que números, é sobre decisões melhores. Controlar hoje, para crescer amanhã."/></figure>')
art_ctrl = artigo('artigo', T_CTRL, CTRL_IMG + '\n' + paras(CTRL_A) + '\n' + lista_ctrl + '\n' + paras(CTRL_B) + '\n' + CTRL_FECHO)

def card(href, titulo, resumo, icon, img=None):
    if img:
        top = ('<div class="-mx-space-md -mt-space-md mb-1 aspect-[408/127] overflow-hidden bg-[#13233a]">'
               '<img class="w-full h-full object-cover" src="%s" alt="" loading="lazy"/></div>' % img)
    else:
        top = ('<div class="-mx-space-md -mt-space-md mb-1 aspect-[408/127] bg-[#13233a] flex items-center justify-center">'
               '<span class="material-symbols-outlined text-[48px] text-[#e9c349]">%s</span></div>' % icon)
    return ('<a class="group bg-surface-container p-space-md rounded-xl shadow-sm flex flex-col gap-2 hover:shadow-md transition-shadow overflow-hidden" href="%s">' % href
            + top +
            '<span class="font-label-badge text-label-badge uppercase tracking-widest text-secondary">Artigo</span>'
            '<h2 class="font-headline-sm text-headline-sm text-on-surface group-hover:text-secondary">%s</h2>'
            '<p class="font-body-md text-body-md text-on-surface-variant">%s</p>'
            '<span class="mt-auto inline-flex items-center gap-1 font-label-executive text-label-executive uppercase tracking-wider text-secondary">Ler artigo'
            '<span class="material-symbols-outlined text-[16px]">arrow_forward</span></span></a>' % (titulo, resumo))

CRESCER_A = """
Finanças não são só sobre “fechar o mês”. São sobre alocar capital antes que a decisão operacional destrua valor.

Uma empresa pode apresentar crescimento de receita, EBITDA positivo e expansão de mercado e, ainda assim, deteriorar sua saúde financeira. Será?

Sim. Isso acontece quando três variáveis deixam de conversar: crescimento, capital de giro e estrutura de capital.
"""
CRESCER_RISCOS = [
    'Crescer sem controlar o ciclo financeiro pode consumir caixa.',
    'Cortar despesas colocando o compliance em risco pode custar mais caro no final.',
    'Investir sem retorno superior ao custo de capital, ou com prazo longo demais, pode ampliar ativos e destruir valor.',
]
CRESCER_B = """
O ponto não é apenas saber se a empresa lucra. É saber se ela gera caixa de forma recorrente, remunerando adequadamente o capital empregado.

Algumas perguntas que precisam estar na mesa da liderança:
"""
CRESCER_PERGUNTAS = ['O ROIC supera o WACC?', 'O EBITDA está se convertendo em caixa operacional?', 'Quanto do crescimento está sendo financiado por capital de giro?', 'Qual é o prazo médio da dívida, seu custo efetivo e a exposição a juros?', 'Os covenants suportam um cenário de queda de margem ou atraso nos recebimentos?', 'O CAPEX está aumentando capacidade ou apenas corrigindo ineficiências passadas?', 'Qual unidade, produto ou cliente consome caixa sem retorno compatível?']
CRESCER_C = """
Porque EBITDA não paga dívida sozinho. Lucro contábil não garante liquidez. E faturamento não é criação de valor.

A gestão financeira madura transforma a empresa em um sistema de decisões: onde investir, onde reduzir exposição, quanto financiar, qual risco aceitar e quando preservar caixa.
"""
CRESCER_FECHO = ('<p class="font-headline-sm text-headline-sm italic text-on-surface border-l-4 border-secondary pl-space-md">'
                 'A empresa financeiramente forte não é a que cresce a qualquer custo. É a que cresce com retorno, caixa e capacidade de atravessar ciclos.</p>')
_riscos = ('<ul class="flex flex-col gap-2">' + ''.join(
    '<li class="flex gap-3"><span class="material-symbols-outlined text-[20px] text-secondary mt-0.5">warning</span><span>%s</span></li>' % r for r in CRESCER_RISCOS) + '</ul>')
_perg = ('<ol class="flex flex-col gap-2 bg-surface-container p-space-md rounded-xl shadow-sm">' + ''.join(
    '<li class="flex gap-3 text-on-surface"><span class="shrink-0 w-6 h-6 rounded-full bg-secondary text-on-secondary flex items-center justify-center font-bold text-xs mt-0.5">%d</span><span>%s</span></li>' % (i + 1, q)
    for i, q in enumerate(CRESCER_PERGUNTAS)) + '</ol>')
T_CRESCER = 'Crescer não basta: retorno, caixa e capacidade de atravessar ciclos'
art_crescer = artigo('artigo', T_CRESCER, paras(CRESCER_A) + '\n' + _riscos + '\n' + paras(CRESCER_B) + '\n' + _perg + '\n' + paras(CRESCER_C) + '\n' + CRESCER_FECHO)

# ---------- PIB do 3º trimestre de 2026 ----------
PIB_A = """
O PIB brasileiro caiu 0,4% no terceiro trimestre de 2026 em relação ao trimestre anterior, segundo o IBGE. É a primeira queda trimestral desde o segundo trimestre de 2021. O IBGE também revisou para baixo o primeiro semestre: alta de 1,0% no primeiro trimestre e de 0,3% no segundo. Na comparação com o terceiro trimestre de 2025, a economia ainda cresce 1,1%.

O número em si é pequeno. O que preocupa é a composição. O consumo das famílias recuou pela segunda vez seguida, algo que não acontecia desde 2020, e o investimento (formação bruta de capital fixo) caiu 0,7%. Os serviços, cerca de 70% da economia, recuaram 0,4%, puxados pelo comércio. A indústria cresceu 1,0%, e a agropecuária, 0,6%, mas desacelerou bastante depois de um primeiro semestre forte.

A leitura é clara: juros altos por mais tempo, com a Selic mantida em 13,75% em novembro, e famílias endividadas estão esfriando a demanda, mesmo com o mercado de trabalho ainda firme. Parte do mercado já fala em risco de recessão técnica, que são dois trimestres seguidos de queda. Não é o cenário de todos, mas entrou no radar.
"""
PIB_B = """
Para as empresas, a pergunta não é se o PIB vai cair mais um pouco. É quanto do caixa está exposto a um cenário de vendas mais fracas e juros altos por mais tempo. Cinco cuidados para os próximos meses:
"""
PIB_LISTA = [
    ('<strong class="text-on-surface">Refaça o orçamento de 2027 com cenários.</strong> Monte ao menos um cenário base e um de estresse, com vendas menores e prazos de recebimento mais longos, e defina antes o que muda em cada um.'),
    ('<strong class="text-on-surface">Proteja o capital de giro.</strong> Consumidor endividado atrasa pagamentos, e o atraso sobe pela cadeia. Acompanhe a inadimplência por cliente e revise prazos e limites de crédito.'),
    ('<strong class="text-on-surface">Reveja a dívida.</strong> Com juros altos por mais tempo, alongue prazos, evite dívida curta financiando investimento longo e confira se os covenants aguentam uma queda de margem.'),
    ('<strong class="text-on-surface">Priorize o Capex.</strong> Mantenha os projetos com retorno acima do custo de capital e adie os que não se pagam nesse cenário de juros.'),
    ('<strong class="text-on-surface">Olhe o setor, não só a média.</strong> Comércio e serviços sentem primeiro. Indústria e agro ainda crescem, mas o agro já perdeu fôlego.'),
]
PIB_C = """
Desaceleração não é sinônimo de crise, mas pune quem descobre o problema de caixa depois que ele aparece. A empresa que enxerga o caixa com antecedência ajusta o ritmo com calma. A que olha só para trás ajusta com pressa.
"""
_pib_lista = ('<ul class="flex flex-col gap-2 bg-surface-container p-space-md rounded-xl shadow-sm">' + ''.join(
    '<li class="flex gap-3"><span class="material-symbols-outlined text-[20px] text-secondary mt-0.5">check_circle</span><span>%s</span></li>' % t for t in PIB_LISTA) + '</ul>')
PIB_CALC = ('<p class="font-body-md text-body-md">Para uma conta rápida de quanto caixa está preso no seu capital de giro, use a '
            '<a class="font-semibold text-secondary underline underline-offset-4" href="/servicos/calculadora-ciclo-de-caixa">calculadora do ciclo de caixa</a>.</p>')
PIB_FONTE = ('<p class="font-body-sm text-body-sm text-outline border-t border-outline-variant pt-space-sm">'
             'Fonte dos dados: IBGE, Contas Nacionais Trimestrais, divulgadas em 2 de dezembro de 2026. Selic: Banco Central do Brasil.</p>')
T_PIB = 'PIB cai no 3º trimestre: o que muda para o caixa das empresas'
art_pib = artigo('artigo', T_PIB, paras(PIB_A) + '\n' + paras(PIB_B) + '\n' + _pib_lista + '\n' + paras(PIB_C) + '\n' + PIB_CALC, PIB_FONTE)

# ---------- Fluxo de caixa projetado para pedir crédito ----------
FCP_A = """
Quando a empresa vai ao banco pedir crédito, a primeira pergunta do gerente, dita ou não, é sempre a mesma: com que dinheiro essa dívida será paga? A resposta não está no faturamento nem no lucro do último balanço. Está no fluxo de caixa projetado.

Um bom fluxo de caixa projetado mostra, mês a mês, quanto entra, quanto sai e quanto sobra depois de pagar a operação, os impostos, os investimentos e as dívidas que já existem. Se o que sobra cobre as parcelas novas com folga, o pedido fica de pé. Se não cobre, é melhor descobrir antes da reunião do que durante.

Montar essa projeção não exige software caro. Exige método. Seis passos ajudam a chegar a uma projeção que o banco leva a sério:
"""
FCP_PASSOS = [
    ('<strong class="text-on-surface">Comece pelo realizado.</strong> Use os últimos 12 meses de entradas e saídas do extrato e do contas a pagar e a receber, e não só a DRE. O caixa real mostra a sazonalidade e os atrasos que o resultado contábil esconde.'),
    ('<strong class="text-on-surface">Projete as vendas e, depois, o recebimento.</strong> Vender não é receber. Aplique os prazos médios de recebimento e a inadimplência histórica para saber em que mês cada venda vira dinheiro.'),
    ('<strong class="text-on-surface">Separe os custos que acompanham a venda dos que não acompanham.</strong> Matéria-prima, frete e comissões sobem com o volume; folha, aluguel e sistemas, não. Essa separação mostra quanto a empresa aguenta se as vendas caírem.'),
    ('<strong class="text-on-surface">Inclua impostos, investimentos e todas as dívidas atuais.</strong> É comum esquecer parcelamentos de tributos, leasing e cartão. O banco não esquece: ele consulta o seu endividamento total.'),
    ('<strong class="text-on-surface">Coloque o novo crédito na conta.</strong> Lance a entrada do dinheiro, a carência, os juros e as parcelas exatamente como na proposta do banco. Assim a projeção mostra o caixa com a dívida nova, e não sem ela.'),
    ('<strong class="text-on-surface">Faça ao menos três cenários.</strong> Base, otimista e de estresse, com vendas menores e recebimento mais lento. Se o caixa fica positivo no cenário de estresse, o pedido ganha força; se fica negativo, você sabe quanto precisa ajustar.'),
]
FCP_B = """
Na conversa com o banco, três números costumam pesar mais do que qualquer apresentação bonita: a geração de caixa operacional, a relação entre a dívida total e o EBITDA, e a cobertura do serviço da dívida, ou seja, quantas vezes o caixa gerado cobre os juros e as parcelas do período. Uma projeção bem feita deixa esses três números à vista e explica as premissas por trás deles.

Também vale escolher bem o crédito antes de pedir. Dívida de curto prazo para financiar investimento de longo prazo pressiona o caixa justamente quando o investimento ainda não deu retorno. Prazo, carência e garantias precisam conversar com o ciclo do negócio.

O fluxo de caixa projetado não serve só para o banco. Ele mostra para os próprios sócios se o crédito é mesmo necessário, quanto pedir e em que momento. Às vezes a resposta está em liberar caixa preso em estoque ou em prazo de recebimento, e não em uma dívida nova.
"""
FCP_LINKS = ('<p class="font-body-md text-body-md">Para medir quanto caixa está preso no seu capital de giro, use a '
             '<a class="font-semibold text-secondary underline underline-offset-4" href="/servicos/calculadora-ciclo-de-caixa">calculadora do ciclo de caixa</a>. '
             'Para projetos maiores, com DRE, fluxo de caixa e balanço integrados e vários cenários, conheça a '
             '<a class="font-semibold text-secondary underline underline-offset-4" href="/servicos/modelagem-de-a-a-z">Modelagem de A a Z</a>. '
             'E, se quiser um olhar de fora antes de ir ao banco, o '
             '<a class="font-semibold text-secondary underline underline-offset-4" href="/servicos/diagnostico-financeiro">Diagnóstico Financeiro HAUMA</a> '
             'mostra em 3 a 5 semanas onde o caixa fica preso e quanto custa a dívida.</p>')
_fcp_passos = ('<ol class="flex flex-col gap-2 bg-surface-container p-space-md rounded-xl shadow-sm">' + ''.join(
    '<li class="flex gap-3"><span class="shrink-0 w-6 h-6 rounded-[9999px] bg-secondary text-on-secondary flex items-center justify-center font-bold text-xs mt-0.5">%d</span><span>%s</span></li>' % (i + 1, t)
    for i, t in enumerate(FCP_PASSOS)) + '</ol>')
FCP_FECHO = ('<p class="font-headline-sm text-headline-sm italic text-on-surface border-l-4 border-secondary pl-space-md">'
             'O banco empresta para quem mostra como vai pagar. O fluxo de caixa projetado é essa demonstração.</p>')
T_FCP = 'Fluxo de caixa projetado: como montar o seu antes de pedir crédito ao banco'
art_fcp = artigo('artigo', T_FCP, paras(FCP_A) + '\n' + _fcp_passos + '\n' + paras(FCP_B) + '\n' + FCP_FECHO + '\n' + FCP_LINKS)

# ---------- Como o banco analisa o pedido de crédito ----------
def _numerada(itens):
    return ('<ol class="flex flex-col gap-2 bg-surface-container p-space-md rounded-xl shadow-sm">' + ''.join(
        '<li class="flex gap-3"><span class="shrink-0 w-6 h-6 rounded-[9999px] bg-secondary text-on-secondary flex items-center justify-center font-bold text-xs mt-0.5">%d</span><span>%s</span></li>' % (i + 1, t)
        for i, t in enumerate(itens)) + '</ol>')
BCO_A = """
Para o empresário, o pedido de crédito parece uma conversa com o gerente. Para o banco, é uma análise com etapas, critérios e sistemas que dão uma nota à empresa antes mesmo da reunião. Saber o que entra nessa análise ajuda a pedir o valor certo, na linha certa, e a chegar preparado.

Cada banco tem a sua política, mas a lógica é parecida em todos. Seis pontos costumam pesar mais:
"""
BCO_OLHA = [
    ('<strong class="text-on-surface">Capacidade de pagamento.</strong> É o ponto central. O banco quer ver se o caixa que a operação gera cobre as parcelas novas e as que já existem, com folga. Faturamento alto com caixa apertado não convence.'),
    ('<strong class="text-on-surface">Endividamento total.</strong> O banco consulta o SCR, o sistema do Banco Central que reúne as dívidas da empresa em todas as instituições financeiras. Parcelamentos, conta garantida e cartão aparecem ali, mesmo que você não mencione.'),
    ('<strong class="text-on-surface">Histórico de pagamento.</strong> Atrasos, protestos e restrições em cadastros pesam muito, inclusive os dos sócios. Um atraso antigo e já resolvido costuma pesar menos do que um atual.'),
    ('<strong class="text-on-surface">Qualidade das informações.</strong> Balanço, DRE e faturamento precisam conversar entre si e com o que a empresa movimenta no banco. Números que não batem derrubam a confiança, mesmo quando a empresa é boa.'),
    ('<strong class="text-on-surface">Garantias.</strong> Imóveis, recebíveis, aplicações, aval dos sócios ou fundos garantidores reduzem o risco do banco e podem melhorar a taxa. Mas a garantia não substitui a capacidade de pagamento: ela é a segunda linha de defesa.'),
    ('<strong class="text-on-surface">Finalidade do crédito.</strong> Capital de giro, investimento e troca de dívida têm prazos, taxas e linhas diferentes. Pedir dinheiro curto para investimento longo, ou sem explicar para que serve, enfraquece o pedido.'),
]
BCO_B = """
Com essas informações, o banco classifica o risco da empresa e define quanto pode emprestar, a que taxa e com quais garantias. Uma empresa bem organizada não muda as regras do banco, mas costuma conseguir condições melhores dentro delas.

Antes de marcar a reunião, vale preparar:
"""
BCO_PREP = [
    ('<strong class="text-on-surface">Consulte o próprio SCR.</strong> O Registrato, do Banco Central, é gratuito e mostra as dívidas da empresa e dos sócios do jeito que o banco vê. Assim você não é surpreendido na reunião.'),
    ('<strong class="text-on-surface">Organize os demonstrativos.</strong> Balanço e DRE dos últimos dois anos e do ano corrente, faturamento mensal e a relação das dívidas atuais, com saldo, parcela e prazo.'),
    ('<strong class="text-on-surface">Monte o fluxo de caixa projetado.</strong> Com o novo crédito incluído e pelo menos um cenário de estresse. É o documento que responde à pergunta principal do banco.'),
    ('<strong class="text-on-surface">Defina valor, prazo e finalidade.</strong> Saiba quanto precisa, para quê, e qual parcela o caixa aguenta. Chegar com essa resposta pronta muda o tom da conversa.'),
    ('<strong class="text-on-surface">Compare propostas pelo custo total.</strong> Além da taxa de juros, olhe tarifas, seguros, IOF e reciprocidades exigidas. O Custo Efetivo Total (CET) é o número que permite comparar.'),
]
BCO_FECHO = ('<p class="font-headline-sm text-headline-sm italic text-on-surface border-l-4 border-secondary pl-space-md">'
             'O banco não empresta para quem fatura mais. Empresta para quem mostra, com números, como vai pagar.</p>')
BCO_LINKS = ('<p class="font-body-md text-body-md">Para montar a projeção, veja o passo a passo em '
             '<a class="font-semibold text-secondary underline underline-offset-4" href="/noticias/fluxo-de-caixa-projetado">fluxo de caixa projetado antes de pedir crédito</a>. '
             'Para medir quanto caixa está preso no capital de giro, use a '
             '<a class="font-semibold text-secondary underline underline-offset-4" href="/servicos/calculadora-ciclo-de-caixa">calculadora do ciclo de caixa</a>. '
             'E, se quiser chegar ao banco com os números revisados por alguém de fora, o '
             '<a class="font-semibold text-secondary underline underline-offset-4" href="/servicos/diagnostico-financeiro">Diagnóstico Financeiro HAUMA</a> '
             'organiza a dívida, o caixa e a projeção em 3 a 5 semanas.</p>')
T_BCO = 'Como o banco analisa o pedido de crédito da sua empresa (e o que preparar antes)'
art_bco = artigo('artigo', T_BCO, paras(BCO_A) + '\n' + _numerada(BCO_OLHA) + '\n' + paras(BCO_B) + '\n' + _numerada(BCO_PREP) + '\n' + BCO_FECHO + '\n' + BCO_LINKS)

# ---------- data de publicação e dados para o Google (schema.org Article) ----------
import json
_MESES = ['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro']
def publicado(html_art, caminho, titulo, iso, resumo):
    a, m, d = (int(x) for x in iso.split('-'))
    data = '<p class="font-body-sm text-body-sm text-outline"><time datetime="%s">Publicado em %d de %s de %d</time></p>' % (iso, d, _MESES[m - 1], a)
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": titulo, "description": resumo,
          "datePublished": iso, "dateModified": iso, "inLanguage": "pt-BR",
          "mainEntityOfPage": "https://haumaconsultoria.com.br" + caminho,
          "image": "https://haumaconsultoria.com.br/img/og-hauma.jpg",
          "author": {"@type": "Person", "name": "José Mario dos Santos", "jobTitle": "Economista",
                     "url": "https://haumaconsultoria.com.br/sobre"},
          "publisher": {"@type": "Organization", "name": "HAUMA Soluções Empresariais",
                        "logo": {"@type": "ImageObject", "url": "https://haumaconsultoria.com.br/logo-hauma.png"}}}
    script = '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False)
    assert html_art.count(AUTOR) == 1
    return html_art.replace(AUTOR, AUTOR + data + script)

RESUMOS = {
    'econ': 'Economia de empresas vai muito além de câmbio, juros e inflação, e é a empresa familiar de médio porte que mais perde sem essa leitura.',
    'curva': 'A diferença entre o juro de hoje e os juros que o mercado negocia para o futuro, e o que isso muda para a sua empresa.',
    'ctrl': 'Mais do que relatórios: como a controladoria conecta números, indicadores e estratégia para apoiar decisões que geram valor.',
    'crescer': 'Crescimento, EBITDA positivo e expansão não bastam: por que retorno sobre o capital e geração de caixa definem a saúde da empresa.',
    'fcp': 'Seis passos para montar um fluxo de caixa projetado que o banco leva a sério, e os três números que mais pesam no pedido de crédito.',
    'bco': 'Os seis pontos que o banco analisa antes de liberar crédito para a empresa e o que preparar antes da reunião com o gerente.',
    'pib': 'A economia encolheu pela primeira vez desde 2021. O que os dados do IBGE mostram e cinco cuidados com o caixa, a dívida e o orçamento de 2027.',
}
art_econ = publicado(art_econ, '/noticias/economista-na-empresa', T_ECON, '2026-11-23', RESUMOS['econ'])
art_curva = publicado(art_curva, '/noticias/curva-de-juros', T_CURVA, '2026-11-23', RESUMOS['curva'])
art_ctrl = publicado(art_ctrl, '/noticias/controladoria-estrategica', T_CTRL, '2026-11-23', RESUMOS['ctrl'])
art_crescer = publicado(art_crescer, '/noticias/crescer-com-retorno', T_CRESCER, '2026-11-23', RESUMOS['crescer'])
art_fcp = publicado(art_fcp, '/noticias/fluxo-de-caixa-projetado', T_FCP, '2026-12-10', RESUMOS['fcp'])
art_bco = publicado(art_bco, '/noticias/como-o-banco-analisa-credito', T_BCO, '2026-12-23', RESUMOS['bco'])
art_pib = publicado(art_pib, '/noticias/pib-terceiro-trimestre-2026', T_PIB, '2026-12-03', RESUMOS['pib'])

lista = ('<!-- ==================== LISTA DE ARTIGOS ==================== -->\n'
         '<section id="artigos" class="px-margin-mobile py-space-xl flex flex-col gap-space-md">'
         '<div class="flex flex-col gap-space-xs">'
         '<span class="font-label-badge text-label-badge uppercase tracking-widest text-secondary">Conteúdo</span>'
         '<h1 class="font-headline-lg text-headline-lg text-on-surface">Notícias e Artigos</h1></div>'
         '<div class="grid sm:grid-cols-2 gap-space-md">'
         + card('/noticias/como-o-banco-analisa-credito', T_BCO, RESUMOS['bco'], 'assured_workload')
         + card('/noticias/fluxo-de-caixa-projetado', T_FCP, RESUMOS['fcp'], 'account_balance')
         + card('/noticias/pib-terceiro-trimestre-2026', T_PIB, 'A economia encolheu pela primeira vez desde 2021. O que os dados do IBGE mostram e cinco cuidados com o caixa, a dívida e o orçamento de 2027.', 'trending_down')
         + card('/noticias/crescer-com-retorno', T_CRESCER, 'Crescimento, EBITDA positivo e expansão não bastam: por que retorno sobre o capital e geração de caixa definem a saúde da empresa.', 'trending_up')
         + card('/noticias/controladoria-estrategica', T_CTRL, 'Mais do que relatórios: como a controladoria conecta números, indicadores e estratégia para apoiar decisões que geram valor.', 'monitoring', '/img/controladoria-capa.webp')
         + card('/noticias/economista-na-empresa', T_ECON, 'Economia de empresas vai muito além de câmbio, juros e inflação, e é a empresa familiar de médio porte que mais perde sem essa leitura.', 'domain')
         + card('/noticias/curva-de-juros', T_CURVA, 'A diferença entre o juro de hoje e os juros que o mercado negocia para o futuro, e o que isso muda para a sua empresa.', 'show_chart')
         + '</div></section>\n')

for name, frag in [('art_bco.html', art_bco), ('art_fcp.html', art_fcp), ('art_pib.html', art_pib), ('art_crescer.html', art_crescer), ('art_ctrl.html', art_ctrl), ('art_econ.html', art_econ), ('art_curva.html', art_curva), ('noticias_lista.html', lista)]:
    open(os.path.join(D, name), 'w', encoding='utf-8').write(frag)
print('ok')
