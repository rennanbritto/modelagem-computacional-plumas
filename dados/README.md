# Dados e licenças
| Fonte | Versão / uso | Termos e política de distribuição |
|---|---|---|
| [Pyro-SDIS](https://huggingface.co/datasets/pyronear/pyro-sdis) | 33.636 imagens na coleta histórica; A: 1.399; C: subconjunto florestal; revisar commit/tag original nos manifestos (v1.0 provável, não comprovado por hash aqui) | Página atual declara Apache-2.0; confirmar termos e proveniência da revisão efetivamente usada antes de redistribuir imagens. Não incluídas. |
| [IJmond](https://uvaauas.figshare.com/articles/dataset/IJmond_Industrial_Smoke_Segmentation_Dataset/31847188) | v3, 24/03/2026; 900 originais, 2.074 recortes; B: 820 amostras | CC BY 4.0, confirmada no registro. Autor Y.C. Hsu; citar [Hsu e Touska (2026)](https://arxiv.org/abs/2603.23754); dados completos não incluídos. |
| [Smoke Dataset](https://figshare.com/articles/dataset/smoke_dataset/28512971) | arquivo histórico `dataset.zip`, 4.105 imagens, 4 negativas; versão/origem não confirmadas | Metadados históricos sem licença identificada. Não redistribuir imagens nem presumir licença; pesos C/C+ sob revisão de termos. |
| [HPWREN / FIgLib](https://www.hpwren.ucsd.edu/FIgLib/) | Whittier, `20170708_Whittier_syp-n-mobo-c`, 81 JPEGs, 42 selecionados | [CC BY-NC 4.0 para arquivo histórico](https://www.hpwren.ucsd.edu/cc.html). Uso acadêmico não comercial, preservar marcas, indicar alterações, atribuição e aviso abaixo. |
| [BBC News](https://www.bbc.com/news/av/uk-england-essex-68676118) | 26/03/2024, incêndio em Saffron Walden, 42 frames históricos | Direitos de redistribuição não confirmados. Apenas link e resultados agregados; não publicar vídeo/frames/overlays. |
| [ERA5 single levels](https://doi.org/10.24381/cds.adbb2d47) | NetCDF de 08/07/2017 18–23 UTC, grade 0,25°, u10/v10 (m/s), t2m (K) | [CDS, licença CC BY indicada no produto](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels?tab=download). Arquivo original fornecido incluído; manter atribuição. |

## Atribuições
Data courtesy of HPWREN, University of California San Diego (https://www.hpwren.ucsd.edu/).

HPWREN data are not intended to be used as a decision-making tool, or as a replacement for such tools.

FIgLib: Dewangan et al. (2022), https://doi.org/10.3390/rs14041007. Imagens derivadas: caixas, máscaras, legendas e redimensionamento; uso acadêmico não comercial. Não retirar marcas existentes.

ERA5: Contains modified Copernicus Climate Change Service information (2017 data; processing in 2026). Fonte C3S/ECMWF, ERA5 hourly data on single levels, DOI acima. O NetCDF é a cópia original fornecida; tabelas e gráficos derivados por seleção de grade, conversão e interpolação. Nem a Comissão Europeia nem ECMWF respondem pela interpretação dos resultados.

## Metadados do caso
[Catálogo oficial da sequência](https://cdn.hpwren.ucsd.edu/HPWREN-FIgLib-Data/20170708_Whittier_syp-n-mobo-c/index.html); [CAL FIRE](https://www.fire.ca.gov/incidents/2017/7/8/whittier-fire). Local do incêndio 34.55096, −119.9494 (aproximado); câmera aproximada 34.527, −119.979; azimute norte nominal, não calibrado. 19:57:43–21:17:43 UTC (12:57:43–14:17:43 PDT), 60 s entre JPEGs; amostra de 42 com intervalos de 1/2 min. Grade mais próxima 34.50, −120.00, ~7,32 km do local. Vento a 100 m não disponível. As fontes externas não substituem os manifestos reais; exporte-os do Drive. Não há licença global para todos os materiais do repositório.

Backups preparados no Drive: `dados/dataset_preparado.zip` (A), `industrial_v1/dados/preparado_b53e6f3e51802568.zip` (B), `modelo_C_misto_v2/dados/mix_48015c5df5781464.zip` (C). Acesso autorizado necessário. Manifestos incorporados aos ZIPs precisam ser extraídos/revisados antes de publicação.
