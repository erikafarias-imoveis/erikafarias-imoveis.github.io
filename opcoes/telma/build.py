#!/usr/bin/env python3
"""Página de opções da Telma (2 quartos em Boa Viagem, ~54 m², até R$ 290 mil; varredura fresca 02/01/2027).
Regra da Erika: sem localização, sem nome do prédio, sem endereço. Nenhuma opção de 2 quartos
em Boa Viagem fica até R$ 290 mil (a mais barata é R$ 300 mil), então os cards dizem com
transparência onde cada uma foge do perfil."""
import re

MODEL = open('/home/hatch/workspace/proactivity/opcoes-modelo/modelo-opcoes-erika.html').read()
S3 = 'https://nogueira-hub.s3.sa-east-1.amazonaws.com/imovel'

OPTS = [
    dict(
        titulo='Apartamento de 2 quartos com suíte',
        specs='71,14 m² · 2 quartos · 1 suíte · 1 vaga',
        fotos=[f'{S3}/S6738/20220629_110355.jpg',
               f'{S3}/S6738/20220629_110114.jpg',
               f'{S3}/S6738/20220629_110210.jpg',
               f'{S3}/S6738/20220629_110317.jpg',
               f'{S3}/S6738/20220629_103632.jpg'],
        valor='R$ 300.000', cond='R$ 1.100', iptu='R$ 174', area='71,14 m²',
        desc=('É a opção mais próxima do valor que você procura: R$ 300 mil. Ela é bem maior '
              'do que os 54 m² que você busca, com 71,14 m². Um ponto de atenção: hoje o '
              'apartamento está com inquilino.'),
        itens=['2 quartos, sendo 1 suíte', '1 vaga de garagem', 'Água inclusa no condomínio', 'Com inquilino no momento'],
    ),
    dict(
        titulo='Apartamento de 2 quartos',
        specs='72,81 m² · 2 quartos · 1 vaga',
        fotos=[f'{S3}/S3931/WhatsApp%20Image%202025-09-16%20at%2009.53.04.jpeg',
               f'{S3}/S3931/WhatsApp%20Image%202025-09-16%20at%2009.53.11%20(1).jpeg',
               f'{S3}/S3931/WhatsApp%20Image%202025-09-16%20at%2009.53.11.jpeg',
               f'{S3}/S3931/WhatsApp%20Image%202025-09-16%20at%2009.53.13.jpeg',
               f'{S3}/S3931/WhatsApp%20Image%202025-09-16%20at%2009.53.14%20(1).jpeg'],
        valor='R$ 315.000', cond='R$ 200', iptu='R$ 100', area='72,81 m²',
        desc=('O condomínio é o mais baixo das três opções, R$ 200, e já inclui a água. '
              'Também é maior do que você busca, com 72,81 m². O condomínio tem uma taxa '
              'extra de R$ 300 por mais 6 meses.'),
        itens=['2 quartos', '1 vaga de garagem', 'Água inclusa no condomínio', 'Taxa extra de R$ 300/mês por 6 meses no condomínio'],
    ),
    dict(
        titulo='Apartamento de 2 quartos com suíte',
        specs='51,03 m² · 2 quartos · 1 suíte · 1 vaga',
        fotos=[f'{S3}/S6780/WhatsApp%20Image%202026-12-03%20at%2015.33.17%20(1).jpeg',
               f'{S3}/S6780/WhatsApp%20Image%202026-12-03%20at%2015.33.17%20(2).jpeg',
               f'{S3}/S6780/WhatsApp%20Image%202026-12-03%20at%2015.33.18.jpeg',
               f'{S3}/S6780/WhatsApp%20Image%202026-12-03%20at%2015.33.19.jpeg',
               f'{S3}/S6780/WhatsApp%20Image%202026-12-03%20at%2015.33.20%20(1).jpeg'],
        valor='R$ 320.000', cond='R$ 400', iptu='R$ 80', area='51,03 m²',
        desc=('É a mais perto do tamanho que você procura, com 51,03 m². Em compensação, '
              'é a de maior valor entre as três.'),
        itens=['2 quartos, sendo 1 suíte', '1 vaga de garagem', 'Água inclusa no condomínio'],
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
      <img class="main" id="main-{i}" src="{o['fotos'][0]}" alt="Apartamento de 2 quartos, foto 1">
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
                    'https://erikafarias.com/opcoes/telma/capa.jpg')
html = html.replace('<h1>Oi, [nome do cliente]!</h1>', '<h1>Oi, Telma!</h1>')
html = html.replace('<p>Como você está buscando [tipologia] em [região/bairro], separei essas opções pra você.</p>',
                    '<p>Como você está buscando apartamento de 2 quartos, separei essas opções pra você. Sendo transparente: hoje não tem opção de 2 quartos até R$ 290 mil, então deixei as 3 mais próximas do valor, com a observação de onde cada uma foge do que você procura.</p>')
html = html.replace('https://wa.me/5581997590088', 'https://wa.me/5581999701652')
html = re.sub(r'<div class="badge-modelo">.*?</div>\s*', '', html, flags=re.S)
start = html.index('<main>')
end = html.index('</main>') + len('</main>')
cards = '\n\n'.join(card(i + 1, o, len(OPTS)) for i, o in enumerate(OPTS))
html = html[:start] + '<main>\n' + cards + '\n</main>' + html[end:]
open('/home/hatch/workspace/site-erika/opcoes/telma/index.html', 'w').write(html)
print('index.html gerado:', len(html), 'bytes')
