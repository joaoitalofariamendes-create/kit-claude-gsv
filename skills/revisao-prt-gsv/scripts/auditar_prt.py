"""Inspeção e comparação somente leitura; não recalcula Excel nem altera propostas."""
from pathlib import Path
from decimal import Decimal,ROUND_HALF_UP
import argparse,json,re,hashlib,unicodedata
import openpyxl
from openpyxl.formula.tokenizer import Tokenizer

def norm(value):
    return unicodedata.normalize('NFKD',str(value or '')).encode('ascii','ignore').decode().lower()

def numeric(value):
    return isinstance(value,(int,float,Decimal)) and not isinstance(value,bool)

def inspect(path,sheet_name=None,total_cell=None):
    path=Path(path).resolve(strict=True)
    wb=openpyxl.load_workbook(path,data_only=False,keep_links=True)
    values=openpyxl.load_workbook(path,data_only=True,keep_links=True)
    candidates=[]
    for s in wb:
        if sheet_name and s.title!=sheet_name:continue
        for c in list(s._cells.values()):
            if norm(c.value).strip().rstrip(':').strip()=='custo total da prt':
                for q in s[c.row]:
                    if q.column>c.column and (q.data_type=='f' or numeric(q.value)):
                        candidates.append((s.title,q.coordinate))
    if total_cell:
        if not sheet_name:raise ValueError('--total requer --aba para evitar escolher a aba errada.')
        total_cell=total_cell.upper().replace('$','')
        if (sheet_name,total_cell) not in candidates:
            raise ValueError('A célula informada não é um total à direita do rótulo Custo Total da PRT.')
        candidates=[(sheet_name,total_cell)]
    if len(candidates)!=1:raise ValueError(f'Total ambíguo/ausente: {candidates}; informe --aba e --total.')
    sn,coord=candidates[0];s=wb[sn];v=values[sn]
    total=v[coord].value;formula=s[coord].value
    errors=[];active_links=[];pq={}
    for ws in wb:
        cached=values[ws.title]
        for c in ws._cells.values():
            cv=cached[c.coordinate]
            if cv.data_type=='e' or (c.data_type=='f' and '#REF!' in str(c.value)):
                errors.append({'aba':ws.title,'celula':c.coordinate,'visibilidade':ws.sheet_state,'erro':cv.value})
            if c.data_type=='f' and re.search(r'\[[^\]]+\][^!]*!',str(c.value)):active_links.append(f'{ws.title}!{c.coordinate}')
        if ws.title.strip().upper()=='PQ':
            occurrences={}
            for row in ws.iter_rows():
                if len(row)<6:continue
                code=row[0].value;price=cached.cell(row[0].row,6).value
                if code is not None and row[2].value and numeric(price):
                    code=str(code).strip();occurrences[code]=occurrences.get(code,0)+1
                    key=f'{code}|ocorrencia{occurrences[code]}'
                    pq[key]={'preco':str(price),'formula':row[5].value if row[5].data_type=='f' else None}
    constants=[]
    if s[coord].data_type=='f':
        constants=[t.value for t in Tokenizer(formula).items if t.type=='OPERAND' and t.subtype=='NUMBER' and Decimal(t.value)!=0]
    identifiers=sorted(set(m.group(0) for c in s._cells.values() if c.row<=10 and isinstance(c.value,str) and 'prt' in norm(c.value) for m in re.finditer(r'(?<!\d)50\d{2}(?!\d)',c.value)))
    history=[c.coordinate for c in s._cells.values() if c.row<=20 and c.data_type=='f' and re.search(r'(?<![A-Z0-9_])'+re.escape(coord)+r'(?!\d)',str(c.value).replace('$','').upper())]
    info={'arquivo':str(path),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'aba':sn,'total_celula':coord,
          'total_cache':str(total) if numeric(total) else total,'total_formula':formula,'total_e_formula':s[coord].data_type=='f',
          'constantes_na_formula_total':constants,'prts_cabecalho':identifiers,'erros':errors,
          'vinculos_ativos':active_links,'pq':pq,'calculo':str(wb.calculation),'modo_calculo':wb.calculation.calcMode if wb.calculation else None,
          'cabecalho_ligado_ao_total':history,
          'limite':'Valores em cache: recalcular e salvar uma cópia no Excel antes de usá-los para certificar uma revisão.'}
    wb.close();values.close();return info

def audit(new,base=None,approved=None,exact=True):
    problems=[];result={'nova':new}
    if not new['total_e_formula']:problems.append('Total final substituído por constante.')
    if new['constantes_na_formula_total']:problems.append('Há constante numérica não zero na fórmula do total; conferir ajuste manual.')
    if not numeric_cache(new['total_cache']):problems.append('Total sem cache numérico válido.')
    if new['erros']:problems.append('Há erros em abas; verificar dependência do total. Não corrigir a base aprovada automaticamente.')
    if new.get('modo_calculo')=='manual':problems.append('Cálculo manual: cache não comprova recálculo atualizado.')
    if len(new['prts_cabecalho'])!=1:problems.append('Identificação da PRT no cabeçalho ausente ou ambígua.')
    if base:
        result['base']=base
        if new['prts_cabecalho']!=base['prts_cabecalho']:problems.append('PRTs diferentes ou identificações divergentes.')
        changes=[{'chave':k,'antes':base['pq'].get(k),'depois':new['pq'].get(k)} for k in sorted(set(base['pq'])|set(new['pq'])) if base['pq'].get(k)!=new['pq'].get(k)]
        result['alteracoes_precos_pq']=changes
        if changes:problems.append('PQ/preços/fórmulas de preço alterados; exige justificativa contratual explícita.')
    target=approved if approved is not None else (base['total_cache'] if base else None)
    if target is not None and numeric_cache(new['total_cache']) and numeric_cache(target):
        a=Decimal(str(new['total_cache']));b=Decimal(str(target));delta=a-b
        monetary=a.quantize(Decimal('.01'),rounding=ROUND_HALF_UP)==b.quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
        result.update(valor_referencia=str(b),diferenca_integral=str(delta),mesmo_valor_exato=delta==0,mesmo_valor_em_centavos=monetary)
        if (delta!=0 if exact else not monetary):problems.append('O valor total não mantém a referência no critério selecionado.')
    elif target is not None:problems.append('Referência financeira inválida ou total-base sem cache; não comparar.')
    if target is None:problems.append('Sem referência financeira: diagnóstico não comprova manutenção do total.')
    result.update(criterio='exato' if exact else 'centavos_HALF_UP_explicito',problemas=problems,
                  alertas=['Congelar valores de revisões anteriores que estejam ligados ao total, após conferir a base.'] if new.get('cabecalho_ligado_ao_total') else [],
                  status='PENDENTE' if problems else 'SEM_DIVERGENCIA_TECNICA_NESTES_CHECKS',
                  ressalva='Cache não prova recálculo. Não valida aprovação, verba, escopo, preços do formulário, códigos ausentes com IFERROR=0, cobertura dos subtotais, diff financeiro por linha ou preservação do histórico. Conferência independente obrigatória antes de entregar.')
    return result

def numeric_cache(value):
    try:return Decimal(str(value)).is_finite()
    except Exception:return False

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('arquivo');p.add_argument('--base');p.add_argument('--aba');p.add_argument('--total')
    p.add_argument('--aba-base');p.add_argument('--total-base');p.add_argument('--valor-aprovado')
    precision=p.add_mutually_exclusive_group()
    precision.add_argument('--exato',dest='exato',action='store_true',help='Comparação integral (padrão).')
    precision.add_argument('--centavos',dest='exato',action='store_false',help='Somente após decisão explícita sobre precisão; compara HALF_UP em 2 casas.')
    p.set_defaults(exato=True);p.add_argument('--saida')
    args=p.parse_args()
    new=inspect(args.arquivo,args.aba,args.total)
    base=inspect(args.base,args.aba_base,args.total_base) if args.base else None
    result=audit(new,base,args.valor_aprovado,args.exato)
    output=json.dumps(result,ensure_ascii=False,indent=2)
    if args.saida:
        out=Path(args.saida)
        if out.suffix.lower()!='.json':raise ValueError('Saída deve ser JSON; não gravar relatório sobre Excel.')
        out.write_text(output,encoding='utf8')
    print(json.dumps({k:v for k,v in result.items() if k not in ('nova','base','alteracoes_precos_pq')},ensure_ascii=False,indent=2))
    return 1 if result['problemas'] else 0

if __name__=='__main__':raise SystemExit(main())
