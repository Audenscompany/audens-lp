#!/usr/bin/env python3
"""Gera as LPs de dor: lp/<slug>/index.html = modelo.html + oferta do mês (lp/ofertas/<mes>.json) + dor (lp/dores.json).
Trocar a condição do mês: edite/crie lp/ofertas/<mes>.json, ponha o nome em lp/oferta-atual.txt e rode: python3 lp/gerar.py
Nova dor: acrescente em lp/dores.json e rode de novo."""
import json, os, re, sys
B = os.path.dirname(os.path.abspath(__file__))
mes = open(os.path.join(B,'oferta-atual.txt')).read().strip()
of = json.load(open(os.path.join(B,'ofertas',mes+'.json'),encoding='utf-8'))
dores = json.load(open(os.path.join(B,'dores.json'),encoding='utf-8'))
modelo = open(os.path.join(B,'modelo.html'),encoding='utf-8').read()
def secao_dor(d):
    x = d.get('bloco')
    if not x: return ''
    h = '<!-- DOR -->\n<section class="sec dor" id="dor">\n  <div class="wrap">\n'
    h += '    <p class="eyb">'+x['eyb']+'</p>\n    <h2 class="h2">'+x['h2']+'</h2>\n'
    if x.get('lead'): h += '    <p class="lead">'+x['lead']+'</p>\n'
    h += '    <ul class="dor-sint">'+''.join('<li>'+t+'</li>' for t in x['sintomas'])+'</ul>\n'
    if x.get('culpa'): h += '    <p class="dor-culpa">'+x['culpa']+'</p>\n'
    h += '    <p class="eyb" style="margin-top:48px">'+x['como_eyb']+'</p>\n    <h2 class="h2">'+x['como_h2']+'</h2>\n'
    h += '    <div class="dor-passos">'+''.join('<div class="dor-passo"><div class="n">0'+str(i+1)+'</div><h3>'+p_['t']+'</h3><p>'+p_['p']+'</p></div>' for i,p_ in enumerate(x['passos']))+'</div>\n'
    dp = x.get('depoimento')
    if dp and not dp.get('yt'):
        h += '    <div class="dor-dep sem-vid"><div><blockquote>“'+dp['frase']+'”</blockquote><p class="quem"><b>'+dp['nome']+'</b> · '+dp['quem']+'</p>'+('<p class="ctx">'+dp['ctx']+'</p>' if dp.get('ctx') else '')+'</div></div>\n'
    elif dp:
        h += ('    <div class="dor-dep"><button type="button" class="dor-vid" data-yt="'+dp['yt']+'" aria-label="Assistir o depoimento de '+dp['nome']+'">'
              '<img src="https://i.ytimg.com/vi/'+dp['yt']+'/hqdefault.jpg" alt="" loading="lazy"><span><i><svg width="26" height="26" viewBox="0 0 24 24"><path d="M8 5v14l11-7z" fill="#fff"/></svg></i></span></button>'
              '<div><blockquote>“'+dp['frase']+'”</blockquote><p class="quem"><b>'+dp['nome']+'</b> · '+dp['quem']+'</p>'+('<p class="ctx">'+dp['ctx']+'</p>' if dp.get('ctx') else '')+'</div></div>\n')
    h += '    <a class="btn inline" href="#form" style="margin-top:28px" data-cta="dor">'+x.get('cta','{{CTA_FORM}}')+'</a>\n  </div>\n</section>'
    return h
def js(v): return str(v).replace('\\','\\\\').replace("'","\\'")
for d in dores:
    v = {k:val for k,val in of.items() if not k.startswith('_')}
    v.update({'SLUG':d['slug'],'DOR_ID':js(d['id']),'DOR_NOME':js(d['nome']),'H1':d['h1'],
              'SUB':d['sub']+((' '+of['SUB_OFERTA']) if d.get('com_oferta') else ''),'CHECKS':''.join('<li>'+c+'</li>' for c in d['checks']) if d.get('checks') else of['CHECKS'],'TITULO':d['titulo'],
              'DESCRICAO':re.sub('<[^>]+>',' ',d['sub']).replace('"','')[:300],
              'DESAFIO':js(of['DESAFIO']+' · dor: '+d['nome'])})
    v['SECAO_DOR'] = secao_dor(d)
    if not d.get('com_oferta'): v['SELO'] = ''  # selo grande da condição só na página da campanha (decisão do Lucas 17/12)
    if not d.get('com_oferta') and d.get('bloco'):  # formulário das páginas de dor fala da dor, não do preço
        cta = d['bloco'].get('cta') or 'QUERO RESOLVER ISSO'
        v['FORM_TITULO'] = d.get('form_titulo') or (cta[:1] + cta[1:].lower())
        v['CTA_FORM'] = cta
    v['FAIXAS_VERMELHAS'] = json.dumps(of['FAIXAS_VERMELHAS'],ensure_ascii=False)
    v['FAIXAS_BRANCAS'] = json.dumps(of['FAIXAS_BRANCAS'],ensure_ascii=False)
    h = modelo
    for _ in range(3):
        h = re.sub(r'\{\{([A-Z0-9_]+)\}\}', lambda m: str(v[m.group(1)]) if m.group(1) in v else m.group(0), h)
    h = h.replace('<div class="bf-word"></div>', '')
    falta = set(re.findall(r'\{\{([A-Z0-9_]+)\}\}', h))
    if falta: sys.exit('faltou na oferta/dor: '+', '.join(sorted(falta)))
    os.makedirs(os.path.join(B,d['slug']),exist_ok=True)
    open(os.path.join(B,d['slug'],'index.html'),'w',encoding='utf-8').write(h)
    print('ok  /lp/'+d['slug']+'/  ('+d['nome']+')')
