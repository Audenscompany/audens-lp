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
def js(v): return str(v).replace('\\','\\\\').replace("'","\\'")
for d in dores:
    v = {k:val for k,val in of.items() if not k.startswith('_')}
    v.update({'SLUG':d['slug'],'DOR_ID':js(d['id']),'DOR_NOME':js(d['nome']),'H1':d['h1'],
              'SUB':d['sub']+' '+of['SUB_OFERTA'],'TITULO':d['titulo'],
              'DESCRICAO':re.sub('<[^>]+>','',d['sub']+' '+of['SUB_OFERTA']).replace('"','')[:300],
              'DESAFIO':js(of['DESAFIO']+' · dor: '+d['nome'])})
    v['FAIXAS_VERMELHAS'] = json.dumps(of['FAIXAS_VERMELHAS'],ensure_ascii=False)
    v['FAIXAS_BRANCAS'] = json.dumps(of['FAIXAS_BRANCAS'],ensure_ascii=False)
    h = modelo
    for _ in range(3):
        h = re.sub(r'\{\{([A-Z0-9_]+)\}\}', lambda m: str(v[m.group(1)]) if m.group(1) in v else m.group(0), h)
    falta = set(re.findall(r'\{\{([A-Z0-9_]+)\}\}', h))
    if falta: sys.exit('faltou na oferta/dor: '+', '.join(sorted(falta)))
    os.makedirs(os.path.join(B,d['slug']),exist_ok=True)
    open(os.path.join(B,d['slug'],'index.html'),'w',encoding='utf-8').write(h)
    print('ok  /lp/'+d['slug']+'/  ('+d['nome']+')')
