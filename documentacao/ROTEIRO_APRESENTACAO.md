# Roteiro de apresentação pelo GitHub (8–10 min, adaptável)
| Tempo | Abra | Explique |
|---|---|---|
| 0:00–0:45 | README | Questão: localizar e medir fumaça visível, relacionar evolução e vento. |
| 0:45–1:45 | Metodologia / dados | A florestal, B industrial, C misto; separação dos dados e limitações. |
| 1:45–3:00 | Gráfico histórico e tabela de presença | C generaliza melhor em vários cenários, A melhor mAP50 florestal e B industrial; C+ recall alto mas todos negativos falsos positivos. |
| 3:00–4:00 | Super-resolução / exemplo IJmond | F1 nativa 47,62%, Real-ESRGAN 46,81%, IoU/Dice maiores, sem ganho consistente. |
| 4:00–5:00 | Revisão visual e exemplos HPWREN exportados | 42 julgamentos, 19 com fumaça, 9 máscaras aprovadas, 9 parciais, 1 rejeitada. Sem ground truth de máscara independente. |
| 5:00–6:15 | Geometria e centroides | Medidas aparentes em pixels, não metros. Mostrar vídeo anotado se já exportado e autorizado. |
| 6:15–7:30 | Deslocamento e ERA5 | Sete pares, 2 min cada, sinal horizontal compatível sob azimute nominal. Não é velocidade do vento. |
| 7:30–8:30 | Limitações / conclusão | Vídeo próprio pendente de discussão, autocorrelação, falso positivo, incerteza de altura, sem causalidade. |
| 8:30–9:30 | Notebook e documentação | Código executado, matrizes, versões, arquivos de saída, instruções e pendências de reprodução. |

Não execute treino ao vivo. Abra gráficos e notebook previamente, leve o vídeo local se autorizado. Pergunta provável: por que C+ se há muitos falsos positivos? Resposta: é protocolo de propostas com revisão, não um detector autônomo melhor; C apresenta maior acurácia na amostra. Por que só nove máscaras? Porque a análise quantitativa deve excluir segmentações inadequadas. Por que não m/s? Falta calibração de câmera e profundidade. Por que 7/7 não prova causalidade? Mesma sequência, vento de grade, geometria e altitude desconhecidas.
