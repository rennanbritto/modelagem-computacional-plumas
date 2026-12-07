# Reprodução no Google Colab
## 1. Consulta sem executar
Abra [o notebook de entrega](../notebooks/Projeto_Pluma_Entrega_Final.ipynb) no GitHub e as tabelas/figuras. Saídas reais estão preservadas, exceto mídia jornalística de direitos não confirmados. O notebook completo, com toda a mídia, é material interno de trabalho. A reprodução externa não está comprovada.

## 2. Ambiente
No Colab: Arquivo > Fazer upload de notebook; Ambiente de execução > Alterar tipo > GPU T4 (ou equivalente). Use o `requirements.txt` como registro do ambiente, não force CUDA incompatível. A célula 1 instala dependências ausentes e fixa Ultralytics 8.3.200; confira `VERSOES` e registre `pip freeze` localmente (não publique credenciais/URLs privadas). Torch observado 2.14.1+cu130; as demais versões não registradas não são inventadas.

## 3. Estrutura necessária no Drive
```
MyDrive/projeto_pluma_v1/
  modelos/4f1b0390c472/weights/best.pt
  modelos/mobile_sam.pt
  industrial_v1/modelos/67334f1dafbf4da8/weights/best.pt
  modelo_C_misto_v2/modelos/e42556037be1e3aa/weights/best.pt
  modelo_C_misto_v2/resultados/e42556037be1e3aa/2eb3a26300189a64/
  videos/whittier_20170708.mp4
  era5/whittier/4a04829affa1fea17e693a59f2b8fcbc.nc
  projeto_final/v1/    # caches anteriores
  projeto_final/v2/hpwren/95b8c36d8153e75d/predicoes/54a7914088b1c52a/
```
O NetCDF está em `dados/era5/` neste pacote; copie para o caminho indicado. Pesos e dados históricos não estão no ZIP; solicitar ao autor acesso autorizado e verificar SHA-256. O catálogo HPWREN permite obter os JPEGs oficiais históricos (se ainda faltarem), mas prefira os já existentes; não use MP4 como relógio físico. Os arquivos antigos de ERA5 de outras datas não servem ao caso Whittier. Para a auditoria de sobreposição, recuperar datasets/manifestos originais nos caminhos descritos pelo código (seção 6), sem novo download se já existem.

## 4. Repetir análise sem treino
- Preserve v1/v2. Em uma cópia do Drive ou ambiente separado, ajuste somente RAIZ. Use a configuração congelada e caches originais. Para uma leitura/consulta não execute nada.
- Se precisar reproduzir inferência, use §§1–8. O notebook calcula identificadores com hashes e versões; se o ambiente/protocolo divergir, pode criar novo run. Não confunda um novo run com os resultados já publicados. Não execute os notebooks históricos de treino apenas para mostrar resultados.
- §9.2 contém as decisões originais por número; **não reexecute** em novas imagens/predições. O arquivo `decisoes_humanas.csv` é evidência legível, não substitui os registros JSON com vínculo de imagem e máscara. Para reproduzir exatamente, use registros originais e hashes exportados. §9a opcional, não é necessária. Com o cache e revisão originais válidos, execute 9b–15. Não invente avaliações se o cache estiver ausente.
- O código de exportação é independente do kernel da inferência; lê o run concluído, não treina nem baixa dados. Veja a próxima seção.

## 5. Completar pacote com o Drive
1. Envie `Repositorio_Plumas_GitHub.zip` para `MyDrive/projeto_pluma_v1/publicacao/` (crie a pasta).
2. Abra o notebook no Colab, vá ao final (§16) e execute **apenas** a célula de exportação após trocar `EXPORTAR_GITHUB = False` por `True`. Ela monta o Drive se necessário. Alternativa: copie `scripts/exportar_github.py` para uma célula e execute a chamada indicada no arquivo.
3. A célula cria uma pasta e ZIP de publicação novos com data/hora; preserva os originais. Verifique `documentacao/EXPORTACAO_DRIVE.csv` (itens presentes/ausentes) e `SHA256SUMS.txt`. Os CSVs originais são separados das tabelas extraídas do notebook.
4. Se desejar imagens HPWREN e vídeo, habilite as flags específicas **somente após** verificar atribuição, marcas e uso acadêmico não comercial. O exportador não inclui BBC, datasets completos, credenciais ou pesos. Revise os arquivos exportados antes de publicar; pesos/licenças continuam sob responsabilidade do autor.
5. Extraia o novo ZIP e envie a pasta interna ao GitHub. Se os dados privados forem necessários à professora, compartilhe por meio autorizado, não por link público irrestrito.

## 6. Teste independente das tabelas
`python scripts/verificar_resultados.py` verifica consistência aritmética dos resultados estáticos sem GPU. Não é substituto de inferência ou validação independente.
