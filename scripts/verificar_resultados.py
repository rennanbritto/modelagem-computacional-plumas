from pathlib import Path
import csv, math
BASE = Path(__file__).resolve().parents[1]/'resultados/tabelas'
def ler(nome):
    with (BASE/nome).open(encoding='utf-8', newline='') as f: return list(csv.DictReader(f))
rev=ler('decisoes_humanas.csv'); assert len(rev)==42
assert sum(r['presenca']=='sim' for r in rev)==19
assert sum(r['presenca']=='nao' for r in rev)==23
assert sum(r['mascara']=='aceita' for r in rev)==9
assert sum(r['mascara']=='parcial' for r in rev)==9
for r in ler('validacao_presenca_resumo.csv'):
    if r['grupo']!='avaliacao': continue
    tp,fp,fn,tn=map(lambda c:int(r[c]),['TP','FP','FN','TN'])
    assert tp+fp+fn+tn==34
    assert abs(float(r['F1'])-2*tp/(2*tp+fp+fn))<1e-6
    assert abs(float(r['acuracia'])-(tp+tn)/34)<1e-6
    if tp+fp: assert abs(float(r['precision'])-tp/(tp+fp))<1e-6
p=[r for r in ler('deslocamentos_revisados.csv') if r['status_par']=='associado']; assert len(p)==7
for r in p:
    assert float(r['dx_px'])>0 and float(r['dt_min'])==2
    assert abs(math.hypot(float(r['dx_px']),float(r['dy_px']))/float(r['dt_min'])-float(r['vel_px_min']))<2e-6
assert len(ler('era5_por_frame_exibido.csv'))==42
print('Consistência dos resultados estáticos: OK. Não é reexecução da inferência.')
