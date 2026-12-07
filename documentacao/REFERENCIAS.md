# Referências e fundamentação
- Dewangan, A. et al. (2022). FIgLib & SmokeyNet: Dataset and Deep Learning Model for Real-Time Wildland Fire Smoke Detection. *Remote Sensing*, 14(4), 1007. https://doi.org/10.3390/rs14041007
- Hsu, Y.-C.; Touska, D. (2026). IJmond Industrial Smoke Segmentation Dataset. https://arxiv.org/abs/2603.23754; dataset https://doi.org/10.21942/uva.31847188.
- Ultralytics. YOLO11, documentação do modelo. https://docs.ultralytics.com/models/yolo11/
- Kirillov, A. et al. (2023). Segment Anything. https://arxiv.org/abs/2304.02643
- MobileSAM, código e artigo associados. https://github.com/ChaoningZhang/MobileSAM
- Wang, X.; Xie, L.; Dong, C.; Shan, Y. (2021). Real-ESRGAN: Training Real-World Blind Super-Resolution with Pure Synthetic Data. https://arxiv.org/abs/2107.10833
- Hersbach, H. et al. (2020). The ERA5 global reanalysis. *QJRMS*, 146, 1999–2049. https://doi.org/10.1002/qj.3803
- Copernicus Climate Change Service (C3S). ERA5 hourly data on single levels. https://doi.org/10.24381/cds.adbb2d47
- OpenCV. Feature Matching / ORB e estimação robusta de transformações. https://docs.opencv.org/4.x/dc/dc3/tutorial_py_matcher.html
- Pyro-SDIS e Smoke Dataset: links e restrições em [dados/README](../dados/README.md).

## Fundamentos aplicados
Uma pluma de fumaça é uma região de partículas e gases transportados e dispersos no ar. Advecção representa transporte por escoamento; difusão/dispersão representa espalhamento. A equação genérica de transporte de concentração, ∂C/∂t + U·∇C = ∇·(K∇C) + S, contextualiza o fenômeno; **não foi resolvida pelo pipeline**. YOLO localiza regiões candidatas por caixas; SAM segmenta pixels a partir de prompts; super-resolução estima uma imagem ampliada, sem assegurar fidelidade física. A análise geométrica usa momentos discretos e autovetores da covariância dos pixels, e o alinhamento usa ORB + RANSAC. ERA5 é reanálise em grade, não medição local direta. Validação separa presença por imagem, localização por caixa e sobreposição de máscaras.
