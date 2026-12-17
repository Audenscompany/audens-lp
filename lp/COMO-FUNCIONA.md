# LPs por dor — como funciona (Criador de LP da Audens)

Decidido pelo Lucas em 17/12/2026.

## Estrutura
- **Modelo:** `lp/modelo.html` = estrutura da LP da Black Friday (/black/). Não mexer na estrutura sem o Lucas pedir.
- **Topo das páginas de dor fala SÓ da dor** (decisão do Lucas, 17/12): 2 parágrafos (a cena que o dono vive; tira a culpa dele e diz que a gente sabe o caminho) e 3 itens ✓ da dor. A condição do mês NÃO aparece no topo das páginas de dor (nem no selo grande): fica só nas faixas que passam e na seção da oferta mais abaixo. Só a página da campanha (/lp/2027/) tem o selo grande e fala da condição no topo (decisão do Lucas, 17/12 15h). O formulário das páginas de dor também fala da dor: título e botão vêm do CTA do bloco da dor (ex.: "Quero ver o dinheiro sobrar"); "Garanta o preço de 2026" só na /lp/2027/.
- **O que muda por página:** a headline (h1), o texto de apoio (sub), os 3 itens ✓ e o **bloco da dor** (sintomas, culpa, como a gente resolve em 4 passos, depoimento). Arquivo: `lp/dores.json`.
- **O que muda por mês:** a condição do mês (faixas que passam, selo, prazo, contagem, destaque da oferta, bônus, FAQ da condição, barra fixa, textos do formulário). Arquivo: `lp/ofertas/AAAA-MM.json` + nome em `lp/oferta-atual.txt`.
- **Gerar:** `python3 lp/gerar.py` cria `lp/<slug>/index.html` pra cada dor. Endereço: https://assessoriaaudens.com.br/lp/<slug>/

## Condição de janeiro/2027
"2027 com preço de 2026 · Inicie 2027 com planejamento e estrutura pra bater recordes de vendas." Mesma condição do Natal: plano semestral + 1 mês de assessoria de presente + 6 meses de Audens Finance + 6 meses de AudensFOOD. Prazo 31/01/2027.

## Formulário, CRM e eventos
- Faixas: até 30 mil · 30 a 60 mil · 60 a 100 mil · acima de 100 mil.
- Até 30 mil: entra no CRM com destino "club" (NÃO como "vivendo"); o João chama no WhatsApp e puxa pro Audens Club. Tela final mostra o botão do Club.
- 60 mil+ = ICP: dispara `LeadQualificado` no pixel 288150133971064 com eventID; o CRM manda o mesmo evento pela API de conversões com o mesmo event_id.
- O lead leva `dor`, `dor_nome`, `oferta` e `desafio` ("... · dor: <nome>"); o CRM grava dor_lp/oferta_lp e o aviso do João mostra a dor.

## Páginas atuais
| slug | dor | depoimento/prova |
|---|---|---|
| 2027 | campanha, sem dor | — |
| nao-sobra-dinheiro | vende muito e não sobra dinheiro | vídeo Gerrá (Gerrá Burguer, BH) |
| refem-do-ifood | dependente do iFood/99 | vídeo Naliatis (Jundiaí) |
| faturamento-parado | faturamento estagnado | case 63 Hamburgueria (texto) |
| assessoria-funciona | objeção "assessoria não dá certo" | vídeo Alecs (Perto do Fogo) |

## Como escrever o bloco da dor (método)
1. **Fonte:** banco de dores das calls (projeto Comercial, `claude/banco-dores-calls.md`) e mapa de níveis de consciência. Dor que aparece em 3+ calls é padrão.
2. **Headline = a dor na voz do dono**, em pergunta ou cena (ex.: "Seu delivery vende muito e no fim do mês não sobra dinheiro?").
3. **Sub:** a cena + "a gente resolve do jeito que fez nas nossas lojas".
4. **6 sintomas** concretos, com cena do dia a dia, sem número de lead de call.
5. **Culpa:** tira a culpa do dono e nomeia o vilão (taxa do app, preço sem conta, promoção sem margem, agência genérica, impulsionar post).
6. **Como resolve em 4 passos** que o dono consiga imaginar, só com o que a assessoria entrega de fato (tráfego Meta Ads, criativos todo mês, 1 otimização de cardápio, retenção, relatório de métricas, suporte WhatsApp; na condição do mês: Audens Finance e AudensFOOD).
7. **Prova:** depoimento em vídeo do cliente que viveu essa dor (YouTube, toca na página) ou case com número. Objeção vira página própria (ex.: Perto do Fogo quebra "assessoria não dá certo").
8. **CTA do bloco** no tom da dor ("QUERO VER O DINHEIRO SOBRAR").

## Acompanhamento (Lia, Gerente de Conversão)
- **Todas as páginas do site** carregam `/js/lia.js` (menos os painéis internos): visita, rolagem, cada seção vista, formulário começado, erro de campo e envio do lead pro CRM. Página nova tem que ter `<script src="/js/lia.js" defer></script>` antes do `</body>`.
- Cada visita grava em analytics/sessions: página, celular/computador, até onde rolou, seções vistas (topo, dor, oferta, entregaveis, presentes, roi, acCases, faq, final), se começou o formulário, se deu erro e se enviou.
- A Lia cruza isso com os leads do CRM por LP (aparecem como "Dor: <slug>") e manda: todo dia que tiver 20+ visitas, e toda segunda o resumo da semana, com alertas (visita sem envio, erro no formulário, pouca gente chegando no bloco da dor).
- Ela sugere; o Lucas aprova; copy nova vem do Ícaro.

## Regras
- Sem travessão na copy. Nada de política. Nunca citar nome/cidade/faturamento de lead de call.
- Números de case: só os confirmados pelo Lucas (Perto do Fogo 27k → 224k; Gerrá 37k → 90k no vídeo / 120k no case; 63 Hamburgueria 40k → 80k em 60 dias; Naliatis 37,7k → 73,2k em 60 dias; Burguer FC + Pizza FC de 24k a +500k/mês).
- Não prometer o que é bônus de outra campanha (ex.: mentorias com o CEO e 5 criativos eram só da Black).
- Publicar só depois do "pode" do Lucas.
