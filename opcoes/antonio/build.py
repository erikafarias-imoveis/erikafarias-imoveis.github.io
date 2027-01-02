#!/usr/bin/env python3
"""Página de opções do Antônio (lead Bitrix 4828351, Sense): 2 ou 3 quartos em Maragogi
com entrega até o fim de 2028. Varredura PPM + web em 02/01/2027.
Fora do prazo dele e fora da página: Sense (2031), Green Sea (2030), Maragogi Privilege (2029).
Praia de Maragogi (Amorim Coutinho, ago/2027) ficou fora por não ter valor nem foto pública."""
import re

MODEL = open('/home/hatch/workspace/proactivity/opcoes-modelo/modelo-opcoes-erika.html').read()
S3 = 'https://nogueira-hub.s3.sa-east-1.amazonaws.com/imovel'

OPTS = [
    dict(
        titulo='Max Tulum, Praia do Camacho',
        specs='Beira-mar · 2 quartos de 46 a 93 m² · 3 quartos de 57 a 113 m²',
        fotos=['https://cdn.sistemasupremo.com.br/419/empreendimentos/21509/28203/g_p1hr1qqj988ng5jj16jobja1lt9c.jpg'],
        stats=[('a partir de R$ 664.793', 'valor'), ('2026 e 2027', 'entrega'),
               ('46 a 113 m²', 'área'), ('2 e 3', 'quartos')],
        desc=('É a entrega mais rápida da seleção: o Bloco A está previsto pra dezembro '
              'de 2026 e o Bloco B pra junho de 2027. Fica a beira-mar na Praia do Camacho, '
              'a 6 km do novo aeroporto de Maragogi. Tem opções de 2 e 3 quartos com varanda, '
              'jardim, piscina privativa ou rooftop, e lazer completo com piscina, rooftop, '
              'quadra de beach tennis e espaço gourmet. O valor é o de entrada do '
              'empreendimento; a tabela de cada tipologia eu confirmo com a construtora.'),
        itens=['2 quartos de 46 a 93 m²', '3 quartos de 57 a 113 m²',
               'Opções com piscina privativa ou rooftop',
               '1 vaga privativa no 2 quartos e 2 vagas no 3 quartos',
               'Beira-mar, a 6 km do aeroporto'],
    ),
    dict(
        titulo='Beach Class Patacho, Praia do Patacho',
        specs='61,30 m² · 2 quartos · 1 suíte · 1 vaga',
        fotos=[f'{S3}/S6524/img267%20-%20Copia.jpg'],
        stats=[('R$ 990.000', 'valor'), ('2027', 'entrega'),
               ('61,30 m²', 'área'), ('2 (1 suíte)', 'quartos')],
        desc=('Apartamento nascente no 2º andar, mobiliado e de frente para o mar, com sala '
              'para 2 ambientes e varanda. A previsão de entrega é 2027. O condomínio tem '
              'piscina adulto e infantil, quadra de tênis e poliesportiva, sauna e portaria '
              '24 horas. O valor do condomínio não está publicado no anúncio e eu confirmo '
              'pra você.'),
        itens=['2 quartos, sendo 1 suíte', 'Mobiliado', 'Frente para o mar',
               '1 vaga de garagem', 'Portaria 24 horas'],
    ),
    dict(
        titulo='Fox Tower Maragogi, Barra Grande',
        specs='2 quartos com suíte · 48 a 55,70 m² · rooftop com piscina',
        fotos=['https://ngrealfinances.com/assets/projects/foxmaragogi/01-exterior.webp',
               'https://ngrealfinances.com/assets/projects/foxmaragogi/02-rooftop.webp'],
        stats=[('R$ 751.000', 'valor'), ('outubro de 2028', 'entrega'),
               ('48 a 55,70 m²', 'área'), ('2', 'quartos')],
        desc=('Torre única a poucos passos da praia, com rooftop de piscina de borda '
              'infinita, academia, coworking e salão de festas. É a entrega mais longa da '
              'seleção, no limite do seu prazo: outubro de 2028. O valor é o da unidade '
              'de 2 quartos de 48 m² anunciada.'),
        itens=['2 quartos, com ou sem suíte', 'Rooftop com piscina de borda infinita',
               'Academia e coworking', 'Torre única, 74 unidades'],
    ),
]

def card(i, o, total):
    thumbs = []
    for j, f in enumerate(o['fotos']):
        cls = ' class="active"' if j == 0 else ''
        thumbs.append(f'        <img{cls} src="{f}" alt="Foto {j+1}" onclick="troca({i},this)">')
    itens = '\n'.join(f'        <li>{t}</li>' for t in o['itens'])
    stats = '\n'.join(f'      <div class="stat"><b>{v}</b><span>{l}</span></div>' for v, l in o['stats'])
    return f'''  <section class="card">
    <div class="opt">Opção {i} de {total}</div>
    <h2>{o['titulo']}</h2>
    <div class="specs">{o['specs']}</div>
    <div class="gallery">
      <img class="main" id="main-{i}" src="{o['fotos'][0]}" alt="{o['titulo']}, foto 1">
      <div class="thumbs">
{chr(10).join(thumbs)}
      </div>
    </div>
    <div class="stats">
{stats}
    </div>
    <div class="desc">
      <p>{o['desc']}</p>
      <p style="margin-top:10px">Detalhes:</p>
      <ul>
{itens}
      </ul>
    </div>
  </section>'''

html = MODEL
html = html.replace('[URL absoluta da foto de capa da primeira opção]',
                    'https://cdn.sistemasupremo.com.br/419/empreendimentos/21509/28203/g_p1hr1qqj988ng5jj16jobja1lt9c.jpg')
html = html.replace('<h1>Oi, [nome do cliente]!</h1>', '<h1>Oi, Antônio!</h1>')
html = html.replace('<p>Como você está buscando [tipologia] em [região/bairro], separei essas opções pra você.</p>',
                    '<p>Você procura 2 ou 3 quartos em Maragogi, com entrega até o fim de 2028. Vasculhei a base de prontos e os lançamentos da região e separei as 3 opções que se encaixam no seu prazo, da entrega mais rápida pra mais longa.</p>')
html = html.replace('https://wa.me/5581997590088', 'https://wa.me/5581999701652')
html = re.sub(r'<div class="badge-modelo">.*?</div>\s*', '', html, flags=re.S)
start = html.index('<main>')
end = html.index('</main>') + len('</main>')
cards = '\n\n'.join(card(i + 1, o, len(OPTS)) for i, o in enumerate(OPTS))
html = html[:start] + '<main>\n' + cards + '\n</main>' + html[end:]
open('/home/hatch/workspace/site-erika/opcoes/antonio/index.html', 'w').write(html)
print('index.html gerado:', len(html), 'bytes')
