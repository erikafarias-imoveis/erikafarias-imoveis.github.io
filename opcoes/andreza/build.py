#!/usr/bin/env python3
"""Página de opções da Andreza (3 quartos prontos, Espinheiro, varredura fresca 28/12/2026, atualizada em 02/01/2027 com os critérios dela (localização, prédio não antigo, condomínio)).
Regra da Erika: sem localização, sem nome do prédio, sem endereço."""
import re

MODEL = open('/home/hatch/workspace/proactivity/opcoes-modelo/modelo-opcoes-erika.html').read()
S3 = 'https://nogueira-hub.s3.sa-east-1.amazonaws.com/imovel'
W = 'WhatsApp%20Image%20'

OPTS = [
    dict(
        titulo='Apartamento de 3 quartos com suíte',
        specs='107,30 m² · 3 quartos · 1 suíte · 1 vaga',
        fotos=[f'{S3}/S4259/{W}2025-10-28%20at%2011.04.41.jpeg',
               f'{S3}/S4259/{W}2025-10-28%20at%2011.04.38.jpeg',
               f'{S3}/S4259/{W}2025-10-28%20at%2011.04.42.jpeg',
               f'{S3}/S4259/{W}2025-10-28%20at%2011.04.38%20(1).jpeg',
               f'{S3}/S4259/{W}2025-10-28%20at%2011.04.42%20(3).jpeg'],
        valor='R$ 380.000', cond='R$ 850', iptu='R$ 203', area='107,30 m²',
        desc=('É a opção com o condomínio mais em conta: R$ 850, já com água e gás inclusos, '
              'o único abaixo dos mil que você pediu. Também tem o andar mais baixo e o menor '
              'valor. Onde foge do seu perfil: a área é maior que os 70 a 80 m², tem 107,30 m², '
              'e o prédio é de 1985, o ponto fraco dele no critério de prédio não antigo. '
              'O terreno é próprio.'),
        itens=['3 quartos, sendo 1 suíte', '1º andar', 'Prédio de 1985', 'Terreno próprio', 'Condomínio com água e gás inclusos', '1 vaga de garagem', 'Pronto pra morar'],
    ),
    dict(
        titulo='Apartamento de 3 quartos com suíte',
        specs='101,93 m² · 3 quartos · 1 suíte · 2 vagas',
        fotos=[f'{S3}/S3053/{W}2025-06-06%20at%2010.50.46%20(1).jpeg',
               f'{S3}/S3053/{W}2025-06-06%20at%2010.50.46.jpeg',
               f'{S3}/S3053/{W}2025-06-06%20at%2010.50.53.jpeg',
               f'{S3}/S3053/{W}2025-06-06%20at%2010.50.54.jpeg',
               f'{S3}/S3053/{W}2025-06-06%20at%2010.50.55%20(1).jpeg'],
        valor='R$ 680.000', cond='R$ 1.150', iptu='R$ 381', area='101,93 m²',
        desc=('É o prédio mais novo entre as opções, de 1998, e o apartamento é bem '
              'conservado, com 2 vagas e os móveis fixos inclusos. Onde foge do seu perfil: '
              'o condomínio é R$ 1.150, fica R$ 150 acima do limite que você passou, e a '
              'área também é maior, com 101,93 m². É terreno de marinha, ponto que a gente '
              'conversa com calma se ele te agradar.'),
        itens=['3 quartos, sendo 1 suíte', '2º andar', 'Prédio de 1998', '2 vagas de garagem', 'Móveis fixos ficam', 'Terreno de marinha', 'Pronto pra morar'],
    ),
]

def card(i, o, total):
    thumbs = []
    for j, f in enumerate(o['fotos']):
        cls = ' class="active"' if j == 0 else ''
        thumbs.append(f'        <img{cls} src="{f}" alt="Foto {j+1}" onclick="troca({i},this)">')
    itens = '\n'.join(f'        <li>{t}</li>' for t in o['itens'])
    return f'''  <section class="card">
    <div class="opt">Opção {i} de {total}</div>
    <h2>{o['titulo']}</h2>
    <div class="specs">{o['specs']}</div>
    <div class="gallery">
      <img class="main" id="main-{i}" src="{o['fotos'][0]}" alt="Apartamento de 3 quartos, foto 1">
      <div class="thumbs">
{chr(10).join(thumbs)}
      </div>
    </div>
    <div class="stats">
      <div class="stat"><b>{o['valor']}</b><span>valor</span></div>
      <div class="stat"><b>{o['cond']}</b><span>condomínio/mês</span></div>
      <div class="stat"><b>{o['iptu']}</b><span>IPTU/mês</span></div>
      <div class="stat"><b>{o['area']}</b><span>área</span></div>
    </div>
    <div class="desc">
      <p>{o['desc']}</p>
      <p style="margin-top:10px">O apartamento dispõe de:</p>
      <ul>
{itens}
      </ul>
    </div>
  </section>'''

html = MODEL
html = html.replace('[URL absoluta da foto de capa da primeira opção]',
                    'https://erikafarias.com/opcoes/andreza/capa.jpg')
html = html.replace('<h1>Oi, [nome do cliente]!</h1>', '<h1>Oi, Andreza!</h1>')
html = html.replace('<p>Como você está buscando [tipologia] em [região/bairro], separei essas opções pra você.</p>',
                    '<p>Você me disse que o que mais pesa é localização, prédio não antigo e valor do condomínio. Fiz uma varredura nova com esse olhar e atualizei as opções pra você. Hoje são só 2 que se aproximam do seu perfil, e em cada uma eu anotei onde ela foge dele.</p>')
html = html.replace('https://wa.me/5581997590088', 'https://wa.me/5581999701652')
html = re.sub(r'<div class="badge-modelo">.*?</div>\s*', '', html, flags=re.S)
start = html.index('<main>')
end = html.index('</main>') + len('</main>')
cards = '\n\n'.join(card(i + 1, o, len(OPTS)) for i, o in enumerate(OPTS))
html = html[:start] + '<main>\n' + cards + '\n</main>' + html[end:]
open('/home/hatch/workspace/site-erika/opcoes/andreza/index.html', 'w').write(html)
print('index.html gerado:', len(html), 'bytes')
