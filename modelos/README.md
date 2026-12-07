# Pesos e protocolos
Os pesos não foram disponibilizados neste ambiente. Não há links de download inventados. Recupere os checkpoints originais no Drive; registre SHA-256 e disponibilize acesso à professora apenas após verificar licenças das bases e dos frameworks. Não publique pesos privados por padrão. Nunca carregue checkpoints PyTorch de origem não confiável.

| Modelo | Caminho relativo a `projeto_pluma_v1/` | Configuração |
|---|---|---|
| A | `modelos/4f1b0390c472/weights/best.pt` | YOLO11n, 30 épocas, 640; inferência 640/conf 0,50 |
| B | `industrial_v1/modelos/67334f1dafbf4da8/weights/best.pt` | adaptação industrial, 20 épocas, 640; inferência 640/conf 0,40 |
| C | `modelo_C_misto_v2/modelos/e42556037be1e3aa/weights/best.pt` | YOLO11s, 80 épocas planejadas, 960; inferência 960/conf 0,40 |
| C+ | mesmos pesos de C | quadro 1280/conf 0,15; tiles 1024/960, sobreposição 25%; NMS global IoU 0,45, até 30 caixas |
| MobileSAM | `modelos/mobile_sam.pt` (ou cache v1/v2) | [checkpoint oficial utilizado no código](https://github.com/ultralytics/assets/releases/download/v8.3.0/mobile_sam.pt); união das máscaras candidatas |

C: seed 42, batch 4, AdamW, lr0=0,001, patience 15, mosaic 0,5, fliplr 0,5, flipud/mixup 0, HSV 0,01/0,2/0,2, translate 0,05, scale 0,2. `args.yaml`/`results.csv` e marcadores originais são as fontes para configurações completas e épocas efetivas. B selecionado historicamente pela validação industrial (F1 operacional 0,627451 vs C 0,627219). C+ não é um quarto treinamento.

O exportador copia configurações, marcadores e curvas existentes e calcula hashes dos checkpoints sem copiá-los. IDs de análise: C histórico `2eb3a26300189a64`; HPWREN `95b8c36d8153e75d`; predições V2 `54a7914088b1c52a`. Confira os valores de SHA no `config.json` exportado. Licenças de software: [Ultralytics AGPL-3.0 / Enterprise](https://www.ultralytics.com/license), [MobileSAM](https://github.com/ChaoningZhang/MobileSAM), [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN). Avalie as obrigações antes da redistribuição de código derivado/pesos; não atribuímos uma licença única ao repositório sem decisão do autor.
