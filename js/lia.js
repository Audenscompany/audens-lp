/* Lia — leitura das páginas da Audens (assessoriaaudens.com.br).
   Registra, em todas as páginas: visita, até onde a pessoa leu (cada seção vista), rolagem, formulário começado, erro de formulário e envio.
   Manda pro CRM (rota /track) e a Lia, agente das LPs, lê tudo por página. Não muda nada no visual.
   Se a página já tem o rastreador próprio (window.__ownTrack), a Lia só soma o que falta (seções e erros) por ele. */
(function(){
  if (window.__liaOn) return; window.__liaOn = 1;
  var TRACK = 'https://receberlead-471063273836.us-central1.run.app/track';
  var own = typeof window.__ownTrack === 'function';
  var q = [], timer = null, sid = '';
  function rid(){ return Date.now().toString(36) + Math.random().toString(36).slice(2, 10); }
  try { sid = sessionStorage.getItem('audens_sid_lia'); if (!sid) { sid = rid(); sessionStorage.setItem('audens_sid_lia', sid); } } catch (e) { sid = rid(); }
  function device(){ return /Mobi|Android|iPhone/i.test(navigator.userAgent) ? 'mobile' : 'desktop'; }
  var U = new URLSearchParams(location.search), UTMS = { source: U.get('utm_source') || '', medium: U.get('utm_medium') || '', campaign: U.get('utm_campaign') || '', content: U.get('utm_content') || '' };
  var pagina = location.pathname.replace(/index\.html$/, '').replace(/\.html$/, '') || '/';
  var variante = 'pg' + (pagina === '/' ? '-home' : pagina.replace(/\/+$/, '').replace(/[^a-z0-9]+/gi, '-'));
  function flush(beacon){
    if (timer) { clearTimeout(timer); timer = null; } if (!q.length) return;
    var payload = JSON.stringify({ sid: sid, page: location.pathname, device: device(), ref: document.referrer || '', utms: UTMS, variante: variante, events: q.splice(0, q.length) });
    try { if (beacon && navigator.sendBeacon) navigator.sendBeacon(TRACK, new Blob([payload], { type: 'text/plain' })); else fetch(TRACK, { method: 'POST', mode: 'cors', keepalive: true, headers: { 'Content-Type': 'application/json' }, body: payload }).catch(function(){}); } catch (e) {}
  }
  function ev(nome, p){
    p = p || {};
    if (own) { try { window.__ownTrack(nome, p); } catch (e) {} return; }
    q.push({ e: nome, p: p, t: Date.now() }); if (!timer) timer = setTimeout(flush, 3000);
  }
  window.__liaTrack = ev;
  addEventListener('pagehide', function(){ flush(true); }); document.addEventListener('visibilitychange', function(){ if (document.visibilityState === 'hidden') flush(true); });
  if (!own) {
    ev('lp_view', { pagina: pagina });
    var marcos = {}; addEventListener('scroll', function(){ var h = document.documentElement, pc = (h.scrollTop + innerHeight) / h.scrollHeight * 100; [25, 50, 75, 100].forEach(function(m){ if (pc >= m - 2 && !marcos[m]) { marcos[m] = 1; ev('scroll_depth', { percent: m }); } }); }, { passive: true });
  }
  // até onde leu: cada seção que aparece na tela
  function nomeSecao(el, i){ var n = el.getAttribute('data-secao') || el.id || String(el.className || '').split(/\s+/).filter(function(c){ return c && c !== 'sec' && c !== 'section'; })[0] || ('secao-' + (i + 1)); return String(n).slice(0, 30); }
  function observar(){
    try {
      var vistos = {}, els = document.querySelectorAll('section, [data-secao]');
      var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (!e.isIntersecting) return; var k = e.target.__liaNome; if (vistos[k]) return; vistos[k] = 1; ev('section_view', { secao: k }); }); }, { threshold: 0, rootMargin: '-45% 0px -45% 0px' });
      Array.prototype.forEach.call(els, function(el, i){ el.__liaNome = nomeSecao(el, i); io.observe(el); });
    } catch (e) {}
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', observar); else observar();
  // formulário: começou, deu erro, enviou
  var comecou = false, ultErro = 0;
  document.addEventListener('focusin', function(e){ if (!comecou && e.target && e.target.closest && e.target.closest('form')) { comecou = true; if (!own) ev('form_start', { form: pagina }); } });
  document.addEventListener('invalid', function(){ if (Date.now() - ultErro > 5000) { ultErro = Date.now(); ev('form_error', { tipo: 'campo' }); } }, true);
  if (!own) { // páginas que usam dataLayer: repassa os eventos de formulário que elas já disparam
    try { window.dataLayer = window.dataLayer || []; var dp = window.dataLayer.push; window.dataLayer.push = function(o){ try { if (o && /^(lead_submit|form_error|cta_click|qualified_lead|icp_lead)$/.test(o.event)) ev(o.event, {}); } catch (e) {} return dp.apply(this, arguments); }; } catch (e) {}
  }
  // enviou: toda página manda o lead pro CRM (receberlead). Quando sai esse envio, a visita conta como convertida.
  try {
    var f0 = window.fetch, enviado = false;
    if (f0) window.fetch = function(u, o){ try { var s = String(u && u.url || u || ''); if (!enviado && /receberlead/.test(s) && !/\/track/.test(s) && o && /post/i.test(o.method || '')) { enviado = true; ev('lead_submit', { via: 'crm' }); flush(true); } } catch (e) {} return f0.apply(this, arguments); };
  } catch (e) {}
})();
