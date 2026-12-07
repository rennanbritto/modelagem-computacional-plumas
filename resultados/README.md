# Evidências de execução
As tabelas deste pacote foram extraídas das saídas HTML estáticas do notebook executado V2 revisão em lote (2), sem reexecutar GPU. Podem ter arredondamento de exibição; não substituem os CSVs completos existentes no Drive. Gráficos PNG preservam as saídas reais. O exportador acrescenta os arquivos originais e os hashes em `resultados/originais_drive/`, sem sobrescrever esta evidência.

## Proveniência das tabelas (índices de célula base zero no notebook fonte)
| Arquivo | Célula | Tabela HTML | Linhas |
|---|---:|---:|---:|
| `particoes_historicas.csv` | 8 | 0 | 15 |
| `metricas_yolo_historicas.csv` | 8 | 1 | 9 |
| `sr_historico.csv` | 10 | 0 | 4 |
| `grade_incendio.csv` | 13 | 0 | 6 |
| `frames_exibidos.csv` | 16 | 0 | 42 |
| `auditoria_resumo.csv` | 18 | 0 | 3 |
| `estabilidade_exibida.csv` | 33 | 0 | 41 |
| `revisao_visual.csv` | 35 | 0 | 42 |
| `validacao_presenca_resumo.csv` | 35 | 1 | 10 |
| `revisao_visual_resumo.csv` | 35 | 2 | 2 |
| `deslocamentos_revisados.csv` | 37 | 1 | 41 |
| `era5_por_frame_exibido.csv` | 39 | 0 | 42 |
| `bbc_contagem_historica.csv` | 41 | 0 | 3 |
| `status_requisitos_original.csv` | 43 | 0 | 10 |

`decisoes_humanas.csv`: mesma tabela da revisão, acrescida do número 1–42. O arquivo `contagem_predicoes_exibida.txt` conserva a tabela textual de índice múltiplo. Não há tabela completa de geometria nas saídas estáticas (apenas figura e contagem); recupere `geometria_revisada.csv` pelo exportador. As métricas IoU/Dice de super-resolução são históricas, não métricas independentes do HPWREN.

## Figuras
`validacao_presenca`, `geometria_revisada`, `centroides`, `deslocamentos`, `vento_deslocamento`: saídas das células 35, 37, 39. `yolo_historico`, `treino_A/B/C`: célula 8. `super_resolucao`: célula 10. `era5_*`: célula 13. `exemplo_sr_ijmond`: painel real da célula 10, com atribuição adicionada; fonte IJmond, Y.C. Hsu, CC BY 4.0 (https://doi.org/10.21942/uva.31847188), modificações: redução, ampliação e sobreposição de predições. Não se conhece o nome original do frame a partir da saída estática.

As imagens HPWREN processadas e o MP4 não estão neste ambiente; a exportação no Drive seleciona os exemplos 01, 24, 28, 36, 42. BBC: somente resultados numéricos e link para a fonte, sem reprodução de imagens.
