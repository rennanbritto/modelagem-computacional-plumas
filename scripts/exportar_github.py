"""Exporta somente arquivos permitidos do run original, sem alterar a origem.
Não exige GPU. No Colab, monte o Drive e chame exportar_github(...).
"""
from pathlib import Path
from datetime import datetime, timezone
import csv, json, hashlib, shutil, zipfile, re

RUN = 'projeto_final/v2/hpwren/95b8c36d8153e75d'
PRED_RUN = RUN + '/predicoes/54a7914088b1c52a'
HIST_RUN = 'modelo_C_misto_v2/resultados/e42556037be1e3aa/2eb3a26300189a64'
PESOS_REL = {
    'A':'modelos/4f1b0390c472/weights/best.pt',
    'B':'industrial_v1/modelos/67334f1dafbf4da8/weights/best.pt',
    'C':'modelo_C_misto_v2/modelos/e42556037be1e3aa/weights/best.pt',
    'SAM':'modelos/mobile_sam.pt',
}

def sha256_file(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1024*1024), b''): h.update(b)
    return h.hexdigest()

def ler_csv(p):
    with Path(p).open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))

def exportar_github(raiz, pacote_base, incluir_hpwren=False, incluir_video=False):
    raiz=Path(raiz).resolve(); pacote_base=Path(pacote_base)
    pred=raiz/PRED_RUN; rv=raiz/RUN
    if not pacote_base.is_file(): raise FileNotFoundError('Envie o ZIP base: '+str(pacote_base))
    if not pred.is_dir(): raise FileNotFoundError('Run original ausente: '+str(pred))
    # Não reutilizar uma pasta de resultados de outro experimento.
    if not (pred/'config.json').is_file(): raise FileNotFoundError('config.json original ausente')
    cfg=json.loads((pred/'config.json').read_text())
    if cfg.get('principal')!='C_PLUS' or cfg.get('configs',{}).get('C_PLUS',{}).get('conf')!=.15:
        raise ValueError('Protocolo diferente do run publicado.')
    # Verifica a revisão em relação à evidência estática, ANTES de criar o pacote.
    origem_rev=pred/'revisao_visual.csv'
    if not origem_rev.is_file(): raise FileNotFoundError(origem_rev)
    with zipfile.ZipFile(pacote_base) as z:
        alvo='modelagem-computacional-plumas/resultados/tabelas/decisoes_humanas.csv'
        esperado=list(csv.DictReader(z.read(alvo).decode('utf-8-sig').splitlines()))
    cols=['id','grupo','presenca','caixa','mascara','status_geometria']
    def comparar(rows): return sorted(tuple(r[k] for k in cols) for r in rows)
    atual=ler_csv(origem_rev)
    if len(atual)!=42 or comparar(atual)!=comparar(esperado):
        raise ValueError('Revisão diverge da execução auditada; não exportar como o mesmo resultado.')
    # Verifica também a matriz de confusão da execução antes de aceitar arquivos.
    val=ler_csv(pred/'validacao_presenca_resumo.csv')
    esperado_conf={'A':(2,0,13,19),'B':(0,0,15,19),'C':(6,0,9,19),'C_PLUS':(15,19,0,0)}
    observado={r['modelo']:tuple(int(float(r[k])) for k in ['TP','FP','FN','TN']) for r in val if r['grupo']=='avaliacao'}
    if observado!=esperado_conf: raise ValueError('Matriz de confusão diferente da execução auditada.')
    geom=ler_csv(pred/'geometria_revisada.csv')
    if len(geom)!=42 or sum(r['status']=='aceita' for r in geom)!=9: raise ValueError('Geometria divergente da execução auditada.')
    pares=ler_csv(pred/'deslocamentos_revisados.csv')
    if len(pares)!=41 or sum(r['status_par']=='associado' for r in pares)!=7: raise ValueError('Pares temporais divergentes da execução auditada.')
    carimbo=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    saida=raiz/'publicacao'/('github_'+carimbo); saida.mkdir(parents=True,exist_ok=False)
    with zipfile.ZipFile(pacote_base) as z:
        for info in z.infolist():
            p=Path(info.filename)
            if p.is_absolute() or '..' in p.parts or not p.parts or p.parts[0]!='modelagem-computacional-plumas' or (info.external_attr>>16)&0o170000==0o120000:
                raise ValueError('Entrada de ZIP insegura: '+info.filename)
        z.extractall(saida)
    repo=saida/'modelagem-computacional-plumas'; destino=repo/'resultados/originais_drive'; destino.mkdir(parents=True,exist_ok=True)
    registros=[]
    # Allowlist: nenhum arquivo de mídia BBC, credencial, dataset bruto ou checkpoint.
    proibido=re.compile(r'(?i)(?:gh[pousr]_[A-Za-z0-9]{20,}|hf_[A-Za-z0-9]{20,}|AKIA[A-Z0-9]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|https?://[^/\s:@]+:[^/\s@]+@|[\w.+-]+@[\w.-]+\.(?:com|org|net|edu|br)\b|(?:api[_-]?key|access[_-]?token|password|secret)\s*[:=]\s*["\']?[^\s,;"\']{12,})')
    def anotar(orig,dest,status,sha='',sha_dest=''):
        registros.append(dict(origem=str(orig),destino=str(dest),status=status,sha256_origem=sha,sha256_publicado=sha_dest))
    def copiar(rel, dest_rel=None):
        rel=Path(rel); src=raiz/rel; out=destino/(dest_rel or rel)
        if not src.is_file(): anotar(rel,out.relative_to(repo),'ausente'); return False
        if not src.resolve().is_relative_to(raiz): anotar(rel,out.relative_to(repo),'bloqueado_link_externo'); return False
        if src.suffix.lower() not in {'.csv','.json','.yaml','.yml','.txt','.png','.jpg','.jpeg','.mp4'}:
            anotar(rel,out.relative_to(repo),'bloqueado_tipo');return False
        if src.stat().st_size>25*1024*1024: anotar(rel,out.relative_to(repo),'maior_25MiB_nao_copiado');return False
        hs=sha256_file(src); out.parent.mkdir(parents=True,exist_ok=True)
        if src.suffix.lower() in {'.csv','.json','.yaml','.yml','.txt'}:
            s=src.read_text(encoding='utf-8-sig')
            if proibido.search(s): anotar(rel,out.relative_to(repo),'revisar_privacidade');return False
            # Remover prefixos locais do Drive, sem modificar dados científicos.
            s2=s.replace(str(raiz)+'/', 'projeto_pluma_v1/').replace('/content/drive/MyDrive/projeto_pluma_v1/','projeto_pluma_v1/')
            if s2!=s: out.write_text(s2,encoding='utf-8')
            else: shutil.copy2(src,out)
            situacao='copiado_caminho_relativizado' if s2!=s else 'copiado'
        else:
            shutil.copy2(src,out); situacao='copiado'
        anotar(rel,out.relative_to(repo),situacao,hs,sha256_file(out));return True
    for nome in ['config.json','predicoes.csv','erros_inferencia.csv','contagem_predicoes.csv','validacao_presenca_por_frame.csv','validacao_presenca_resumo.csv','validacao_presenca_individual.csv','revisao_visual.csv','revisao_visual_resumo.csv','geometria_revisada.csv','geometria_automatica_EXPLORATORIA.csv','deslocamentos_revisados.csv','vento_deslocamento_CONDICIONAL.csv']:
        copiar(f'{PRED_RUN}/{nome}',f'predicoes/{nome}')
    for nome in ['frames.csv','era5_por_frame.csv','auditoria/resumo.csv','estabilidade/qualidade.csv','estabilidade/cortes_manuais.csv']:
        copiar(f'{RUN}/{nome}',f'hpwren/{nome}')
    for nome in ['configuracao.json','catalogo_capturas.csv']:
        copiar(f'projeto_final/v2/metadados/{nome}',f'metadados/{nome}')
    for nome in ['status_requisitos.csv','sr_historico.csv']:
        copiar(f'projeto_final/v2/tabelas/{nome}',f'historico/{nome}')
    nc=raiz/'era5/whittier/4a04829affa1fea17e693a59f2b8fcbc.nc'
    if nc.is_file():
        era_id=hashlib.sha256(json.dumps([[(nc.name,sha256_file(nc))],'era-v1'],sort_keys=True,default=str).encode()).hexdigest()[:16]
        for nome in ['era5_convertido.csv','era5_convertido.json','grade_incendio.csv','grade_camera.csv','distancias_grade.csv']:
            copiar(f'projeto_final/v2/era5/{era_id}/{nome}',f'era5/{nome}')
    else: anotar('era5/whittier/'+nc.name,'era5/','netcdf_ausente_para_localizar_cache')
    for nome in ['protocolo.json']:
        copiar(f'{HIST_RUN}/{nome}',f'historico/{nome}')
    # Registros por frame e modelo; nunca publicar imagens de datasets de treino.
    for r in atual:
        fid=r['id']
        if not re.fullmatch(r'j\d+',fid): raise ValueError('ID de frame inválido')
        copiar(f'{PRED_RUN}/revisao_visual/C_PLUS/registros/{fid}.json',f'revisao/C_PLUS/{fid}.json')
        for mod in ['A','B','C','C_PLUS']+(['C_1280_040','C_1280_015'] if r['grupo']=='diagnostico' else []):
            copiar(f'{PRED_RUN}/{mod}/registros/{fid}.json',f'predicoes_por_frame/{mod}/{fid}.json')
    copiar(f'{PRED_RUN}/galeria_lote/C_PLUS/mapa.json','hpwren/mapa_galeria.json')
    for rel in ['dados/manifesto_b80f4e7dbcdf.csv','modelo_C_misto_v2/dados/manifesto_48015c5df5781464.csv','industrial_v1/dados/figshare_v3.json']:
        copiar(rel,'manifestos/'+Path(rel).name)
    # Hashes e argumentos, não cópia dos pesos.
    hashes=[]
    for mod,rel in PESOS_REL.items():
        p=raiz/rel
        if mod=='SAM' and not p.is_file():
            for alt in ['projeto_final/v1/pesos/mobile_sam.pt','projeto_final/v2/pesos/mobile_sam.pt']:
                if (raiz/alt).is_file(): rel=alt;p=raiz/alt;break
        hs=sha256_file(p) if p.is_file() else None
        exp=cfg.get('sam') if mod=='SAM' else cfg.get('pesos',{}).get(mod)
        hashes.append(dict(modelo=mod,caminho=rel,sha256=hs,sha256_run=exp,coincide=bool(hs and exp and hs==exp)))
        if hs and exp and hs!=exp: anotar(rel,'não publicado','peso_divergente',hs)
        if mod=='SAM': continue
        run=Path(rel).parent.parent
        for nome in ['args.yaml','results.csv','treino_concluido.json' if mod=='A' else 'concluido.json']:
            copiar(run/nome,f'modelos/{mod}/{nome}')
    (repo/'modelos/hashes_pesos.json').write_text(json.dumps(hashes,ensure_ascii=False,indent=2),encoding='utf-8')
    # Mídia acadêmica HPWREN opcional. Preservar marcas e atribuição; não publicar se houver dúvida.
    exemplos=repo/'resultados/EXEMPLOS_HPWREN.md'; links=[]
    if incluir_hpwren:
        from PIL import Image, ImageDraw
        for n in [1,24,28,36,41,42]:
            rel=f'{PRED_RUN}/galeria_lote/C_PLUS/frames/frame_{n:02d}.jpg'; src=raiz/rel
            out=repo/'resultados/figuras/exemplos_hpwren'/f'frame_{n:02d}.jpg'; out.parent.mkdir(parents=True,exist_ok=True)
            if not src.is_file(): anotar(rel,out.relative_to(repo),'ausente');continue
            with Image.open(src) as im:
                im=im.convert('RGB'); canvas=Image.new('RGB',(im.width,im.height+100),'white');canvas.paste(im,(0,0));draw=ImageDraw.Draw(canvas)
                draw.text((15,im.height+12),'Data courtesy of HPWREN, University of California San Diego (https://www.hpwren.ucsd.edu/).',fill='black')
                draw.text((15,im.height+40),'CC BY-NC 4.0 | Modified: YOLO boxes, MobileSAM overlay, labels and resizing.',fill='black')
                canvas.save(out,quality=92)
            anotar(rel,out.relative_to(repo),'derivado_com_credito',sha256_file(src),sha256_file(out));links.append(f'### Frame {n:02d}\n![Comparação real](figuras/exemplos_hpwren/{out.name})')
    if incluir_video:
        # O vídeo original do projeto tem legenda sobre a borda superior, que pode ocultar marcas.
        # Só copie após inspeção humana das marcas/timestamps e atribuição externa no README.
        rel=f'{PRED_RUN}/timelapse_anotado_amostra.mp4';src=raiz/rel;out=repo/'resultados/videos/timelapse_anotado_amostra.mp4'
        if src.is_file() and src.stat().st_size<=25*1024*1024:
            out.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,out);anotar(rel,out.relative_to(repo),'copiado_verificar_credito',sha256_file(src),sha256_file(out));links.append('[Timelapse anotado, reprodução a 2 fps](videos/timelapse_anotado_amostra.mp4)')
        else: anotar(rel,out.relative_to(repo),'ausente_ou_maior_25MiB')
    if links:
        with exemplos.open('a',encoding='utf-8') as f: f.write('\n\n## Materiais recuperados do Drive\n\n'+'\n\n'.join(links)+'\n')
    log=repo/'documentacao/EXPORTACAO_DRIVE.csv'
    with log.open('w',encoding='utf-8',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=['origem','destino','status','sha256_origem','sha256_publicado']);wr.writeheader();wr.writerows(registros)
    soma=repo/'SHA256SUMS.txt';soma.write_text('\n'.join(f'{sha256_file(p)}  {p.relative_to(repo).as_posix()}' for p in sorted(repo.rglob('*')) if p.is_file() and p!=soma)+'\n',encoding='utf-8')
    zip_final=Path(shutil.make_archive(str(saida/'Repositorio_Plumas_GitHub_COMPLETO'),'zip',root_dir=saida,base_dir=repo.name))
    print('Pacote:',zip_final); print('Verifique o log:',log)
    print('Pesos disponíveis e coincidentes:',sum(h['coincide'] for h in hashes),'/',len(hashes))
    print('Atenção: revise licenças, marcas HPWREN e itens ausentes antes de publicar.')
    return zip_final

# Colab: monte o Drive e, após enviar o ZIP base para a pasta publicacao, execute:
# exportar_github('/content/drive/MyDrive/projeto_pluma_v1',
#                 '/content/drive/MyDrive/projeto_pluma_v1/publicacao/Repositorio_Plumas_GitHub.zip')
