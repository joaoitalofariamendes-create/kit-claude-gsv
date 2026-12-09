---
name: gsv-design
description: Identidade visual da GSV ("Relatório Executivo": papel branco, navy #283C78, laranja #F06428 só como destaque, tokens, tipografia e regras de composição). Use como referência ao criar relatórios, páginas HTML ou telas com a marca GSV. Veio do frontend Next.js do GSV Controle de Custos (projeto do Matheus): os caminhos e componentes citados (components/app, rota /estilo) só existem lá.
---

# GSV — Sistema Visual 2.0 "Relatório Executivo"

Aprovado pelo PO em 2026-07-19. Leia junto: `.interface-design/system.md` (tokens e
medidas) e, para o porquê de cada decisão, `controle_de_custos/FRONTEND_2.0_PLANO.md`.

**Referência viva:** rota `/estilo` renderiza todos os componentes com estados.
**Fonte de verdade:** `frontend/app/globals.css` + `frontend/components/app/`.

## A metáfora

Um **relatório executivo impresso em papel bom**. Papel branco, tinta navy
institucional, laranja como marca-texto — do jeito que o gestor destaca UMA linha
antes da reunião com o cliente. Confiável como extrato de banco, direto como
planilha bem-feita.

**Não é** painel de instrumentos, não é cockpit, não é terminal, não é dark.
Duas direções anteriores foram rejeitadas pelo PO e nunca devem voltar:

| Rejeitada | Por quê | Sinal de que voltou |
|---|---|---|
| 2.0 "Prancheta" | *"só maquiada"* — trocou token sem mexer em estrutura | tela nova nasce como pilha de cards no mesmo chrome |
| 3.0 "Turno da Noite" | *"parece site de bet"* | fundo escuro, mono, caixa alta em rótulo, cantos retos, badge colorido espalhado |

## As 3 anatomias (não improvise uma quarta)

O sistema tem três MOMENTOS, e cada um tem forma própria. Ao criar uma tela, a
primeira decisão é **qual anatomia** — nunca "que cards eu ponho".

### 1. MESA — a home (`/`)
O sistema TRAZ o trabalho; ninguém navega para descobrir pendência.
- Esquerda (~55%): fila "Precisa de você" — chips de filtro com contagem, top-6 por
  impacto, "Ver todas as N". Cada item: dot semântico + frase em português + entidade
  + idade + UMA ação que abre o Modo Foco certo.
- Direita (~45%): "Fora da linha" — `NumeroHeroi` de **dinheiro em jogo** + só os
  contratos em exceção. Os demais viram uma linha ("os outros 9 estão dentro da faixa").
- **Proibido: soma de saldo entre contratos.** Agregado só entra se somar com sentido —
  saldos de contratos diferentes são potes que não se comunicam. O saldo total mora na
  lista de Contratos, como coluna totalizável.
- Filtrada por papel: OPERACIONAL vê a Mesa **sem nenhum R$** (coluna única, documentos
  e horas).

### 2. DOSSIÊ — contrato e PRT
Documento contínuo, não abas. Índice sticky à esquerda (sumário de âncoras, marca a
seção visível no scroll) + coluna de leitura.
- **Capa** = primeiro slide da reunião: identificação + `NumeroHeroi` + `Veredito` +
  `LinhaQueima` + `FaixaKpi`.
- Seções ancoradas (`Secao` + `CabecaSecao`): Execução · Medição · Planejamento ·
  Equipe & Custos · Configuração. Cada uma mostra o essencial + "Ver todos →".
- Não existe seção "Resumo": a capa É o resumo.

### 3. MODO FOCO — agir
Aprovar, revisar, importar, wizard, aditivo. Toma a tela: header mínimo 52px
(voltar · título · entidade), conteúdo (60/40 quando há painel de decisão), **rodapé
fixo com a ação primária**. Decisão não divide palco com dashboard.

Listagem e cadastro: `Pagina` + filtros + `Tabela` sob o chrome global.

## Componentes — use, não recrie

```ts
import { Superficie, Botao, Selo, Veredito, LinhaQueima, NumeroHeroi, HeroiSub,
         Valor, Rotulo, Meta, FaixaKpi, ItemKpi, Pagina, PaginaFormulario,
         CabecaPagina, Secao, CabecaSecao, Tabela, Cabecalho, ColunaCabecalho,
         Corpo, Linha, Celula, Rodape, Codigo, EstadoVazio, Esqueleto,
         EsqueletoFaixa, EsqueletoLista } from "@/components/app";
```

Comportamento/a11y vem de `@base-ui/react` (**não Radix** — `asChild` não existe, use
`render={<a href />}`). Ícones `lucide` 16–18px em `text-tinta-2`.

### As duas assinaturas do produto (preservar sempre)

**`Veredito`** — o sistema escreve a conclusão em português, no formato
`[fato] — [consequência]. [próximo passo].`
> *"No ritmo atual termina consumindo 34,4% do aprovado — cerca de R$ 2.957.534,27 que
> não viram receita. Restam 123 dias para rever escopo. Ver por função →"*

Onde outros dashboards mostram um badge e deixam o gestor traduzir, aqui o sistema fala.
Nunca troque um veredito por um badge colorido.

**`LinhaQueima`** — três marcas na mesma escala: preenchimento navy (consumido), traço
vertical (onde o prazo diz que deveria estar), losango laranja (projeção de término),
faixa hachurada 90–105% (janela-alvo). Adapta-se ao que é significativo: sem `prazo` não
desenha traço, sem `projecao` não desenha losango.

## Regras de composição — violá-las é regressão

1. **1 nível de caixa.** `Superficie` não contém `Superficie`. Dentro dela separa-se por
   filete + espaço; entre seções, por título + 32px de ar. Sem moldura em seção.
2. **1 `NumeroHeroi` por tela.** O resto é `ItemKpi` (22px) dentro de uma `FaixaKpi` —
   que é **uma superfície com divisores**, nunca uma grade de cartões iguais.
3. **1 `Botao variante="primaria"` por tela.** Duas primárias = a tela tem dois
   propósitos e precisa ser dividida.
4. **1 `Selo` por linha**, e o tom vem de `lib/dicionario.ts` — nunca escolhido no local.
5. **Zero hex em componente** (só token) e **zero `fetch` fora de `lib/api.ts`**.
6. **Nada abaixo de 12px, e nada de cartaz.** Corpo 14px, célula 14px, KPI 22px,
   herói 34px (um por tela). O piso é regra; o teto é contido — display grande
   compete com o dado e empurra o gráfico para fora da dobra.
7. **Todo número dinâmico é `tabular-nums`.** Não existe fonte mono nem embarcada —
   a pilha é a nativa (Segoe UI), com pesos reais 400/600/700.
8. **Estado vazio sempre diz o próximo passo** — "Nenhum registro" sozinho é proibido.
9. **Jargão interno nunca aparece na tela** (`NEEDS_REVIEW`, `mv_`, "fuzzy") — passe
   pelo dicionário.

## Tokens essenciais

```
papel #FFFFFF · canvas #F4F6FA · rebaixo #FAFBFD · divisor #E4E8F0
tinta #1C2433 · tinta-2 #4A5468 · tinta-3 #7A8499
navy #283C78 · navy-fundo #EBF0F9 · laranja #F06428 · laranja-tinta #C2410C (texto)
ok #157A4E · atencao #B45309 · critico #BB3226 · info #2563AB · neutro #5A6478
raio 8 (campo) / 12 (superfície) / 16 (modal) · elev-1 (card) · elev-2 (flutuante)
teto 1360px leitura · 1760px listagem · 720px formulário · dossiê 1560px · linha 42px
escala: 12 metadado · 13 rótulo · 14 corpo · 16 seção · 19 página · 22 KPI · 34 herói
fonte: pilha nativa Segoe UI (sem fonte embarcada; pesos só 400/600/700; tracking ≥ −0.01em)
```

Utilitários Tailwind: `bg-papel`, `text-tinta-2`, `border-divisor`, `bg-ok-fundo`,
`text-atencao`, `shadow-elev-1`…

**Laranja tem exatamente 3 empregos:** ação primária, item de navegação ativo, série de
destaque em gráfico. Nunca fundo de área, nunca decoração.

## Sinais de regressão (pare e recomponha)

- Grade de 6–8 cartões de KPI do mesmo tamanho, sem foco.
- Card dentro de card; seção com moldura.
- Badge colorido em toda linha; três estados competindo na mesma célula.
- Rótulo em CAIXA ALTA com tracking largo, ou número em fonte mono.
- Fundo escuro, gradiente, sombra dramática, ou laranja preenchendo área grande.
- Tela nova que não declara qual das 3 anatomias está usando.
- Um número grande que ninguém consegue transformar em ação (ex.: soma de saldos).
