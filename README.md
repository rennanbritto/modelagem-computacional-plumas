# Detecção e caracterização espaço-temporal de plumas de fumaça
**Projeto acadêmico · Modelagem Computacional · UNIFESP**

Visão computacional com **YOLO11**, segmentação **MobileSAM**, revisão visual, geometria discreta, análise temporal e dados meteorológicos **ERA5**.

[Notebook executado](notebooks/Projeto_Pluma_Entrega_Final.ipynb) · [Auditoria científica](documentacao/AUDITORIA.md) · [Matriz do enunciado](documentacao/MATRIZ_REQUISITOS.md) · [Reprodução](documentacao/REPRODUCAO.md) · [Roteiro de apresentação](documentacao/ROTEIRO_APRESENTACAO.md)

## 1. Problema e objetivo
Detectar fumaça visível em imagens, delimitar sua região e medir atributos aparentes ao longo do tempo, investigando compatibilidade direcional com vento estimado por reanálise. Excluir nuvens, sombras e estruturas sem fumaça; registrar incerteza. Não é um sistema operacional de alerta nem uma simulação física de trajetória.

## 2. Metodologia
```mermaid
flowchart TD
    A[Dados e metadados] --> B[YOLO A B C e protocolo C+]
    B --> C[MobileSAM: propostas de máscaras]
    C --> D[Revisão visual humana]
    D --> E[Geometria em pixels]
    E --> F[Associação temporal e lacunas]
    G[ERA5: grade e UTC] --> H[Comparação direcional condicional]
    F --> H
```
A: florestal; B: adaptação industrial; C: treinamento misto. C+ reutiliza C com resolução maior, conf 0,15 e tiles sobrepostos. Divisões por câmera/origem quando disponíveis; grupos por hash aproximado quando desconhecidas. Auditoria sem candidatos, não prova de independência. Os experimentos históricos não são novos testes cegos.

| Modelo | Treino | Validação | Teste |
|---|---:|---:|---:|
| A | 999 | 200 | 200 |
| B | 430 | 130 | 260 |
| C | 2.902 | 928 | 1.058 |

[Dados e licenças](dados/README.md) · [Pesos e configurações](modelos/README.md)

## 3. Avaliação histórica de detecção
mAP50 em teste por domínio (inferência comum histórica a 640; percentuais):

| Domínio | A | B | C |
|---|---:|---:|---:|
| Florestal | 58,08 | 4,97 | 57,54 |
| Industrial | 0,14 | 40,90 | 40,08 |
| Smoke | 0,79 | 2,24 | 57,63 |

![Desempenho histórico](resultados/figuras/yolo_historico.png)

A tem mAP50 florestal ligeiramente maior; B tem mAP50 industrial maior; C amplia desempenho entre domínios, especialmente Smoke. O F1 operacional de C foi maior nos três domínios históricos, sob limiares de operação distintos. A mudança de dados, arquitetura, resolução e épocas simultâneas impede atribuir ganho exclusivamente à mistura. [Tabela completa](resultados/tabelas/metricas_yolo_historicas.csv).

## 4. Super-resolução
41 imagens industriais (29 positivas e 12 negativas), mesmo detector B. Comparação pareada:

| Modo | F1 detecção | IoU máscara | Dice máscara |
|---|---:|---:|---:|
| Nativa | 47,62% | 27,35% | 32,39% |
| Baixa | 42,11% | 20,16% | 23,56% |
| Bicúbica | 42,11% | 20,24% | 23,63% |
| Real-ESRGAN | 46,81% | 29,27% | 35,30% |

![Comparação super-resolução](resultados/figuras/super_resolucao.png)

![Exemplo real IJmond](resultados/figuras/exemplo_sr_ijmond.png)

Exemplo histórico real, IJmond (Y.C. Hsu, 2026, CC BY 4.0, https://doi.org/10.21942/uva.31847188); redução, ampliação e sobreposição adicionadas. O Real-ESRGAN melhora IoU/Dice em relação à nativa nesse recorte, mas não F1; falsos positivos 7 vs 3. Não há benefício consistente nem garantia de recuperação de detalhes. [CSV](resultados/tabelas/sr_historico.csv).

## 5. Estudo de caso principal — Whittier, HPWREN (08/07/2017)
81 imagens de câmera fixa, 60 s entre capturas, 42 selecionadas (8 diagnóstico, 34 avaliação). 19:57:43–21:17:43 UTC. A revisão confirmou **19 positivas, 23 negativas**; 9 máscaras positivas aprovadas, 9 parciais, 1 rejeitada. Os 42 julgamentos foram feitos visualmente, sem novos polígonos independentes.

### Presença de fumaça (34 frames comuns de avaliação)
| Protocolo | TP | FP | FN | TN | Precisão | Recall | F1 | Acurácia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 2 | 0 | 13 | 19 | 100% | 13,33% | 23,53% | 61,76% |
| B | 0 | 0 | 15 | 19 | — | 0% | 0% | 55,88% |
| C | 6 | 0 | 9 | 19 | 100% | 40% | 57,14% | 73,53% |
| C+ | 15 | 19 | 0 | 0 | 44,12% | 100% | 61,22% | 44,12% |

![Presença por imagem](resultados/figuras/validacao_presenca.png)

B não tem positivos preditos, portanto precisão indefinida. C+ marca todos os frames (também os negativos); o F1 maior não implica capacidade superior de discriminação. C tem maior acurácia nesta amostra. C+ é uma fonte de propostas para revisão, não um detector autônomo validado. Métricas de presença, não de localização de caixas. [Tabela completa](resultados/tabelas/validacao_presenca_resumo.csv) · [Decisões por frame](resultados/tabelas/decisoes_humanas.csv) · [Exemplos HPWREN e vídeo](resultados/EXEMPLOS_HPWREN.md).

## 6. Geometria e evolução temporal
Área, largura, altura, razão, centroide, orientação por PCA e fração da imagem: medidas aparentes. 9 máscaras positivas aprovadas; ausência confirmada (23 frames) tem área zero, e 10 positivas não aprovadas permanecem lacunas. Não ligar lacunas nem converter pixels em metros.

![Geometria revisada](resultados/figuras/geometria_revisada.png)

![Centroides](resultados/figuras/centroides.png)

41 pares adjacentes estáveis pelo controle ORB/RANSAC, 7 associados com máscaras aprovadas, todos com 2 min entre capturas. Velocidade aparente do centroide entre **21,81 e 161,43 px/min**. O último par tem mudança grande de forma/orientação e exige cautela.

![Deslocamentos](resultados/figuras/deslocamentos.png)

[Tabela de pares](resultados/tabelas/deslocamentos_revisados.csv).

## 7. Integração ERA5
6 horas × 5 × 5 células = 150 registros, 18–23 UTC. Grade mais próxima (34,50; −120,00), ~7,32 km do incêndio. Vento a 10 m, temperatura a 2 m; interpolação temporal de componentes para os 42 frames. Durante a janela amostrada, velocidade interpolada aproximadamente 2,99–3,68 m/s.

![Vento e temperatura na grade](resultados/figuras/era5_series.png)

![Compatibilidade direcional](resultados/figuras/vento_deslocamento.png)

Sete pares com deslocamento horizontal para a direita e projeção lateral do vento positiva, condicionados ao azimute norte nominal e cenários ±30°. Não são sete eventos independentes, nem evidência causal. Expansão/dissipação, perspectiva e altura desconhecida limitam interpretação. [Dados por frame](resultados/tabelas/era5_por_frame_exibido.csv).

## 8. Caso complementar — fumaça industrial BBC
[Vídeo de origem](https://www.bbc.com/news/av/uk-england-essex-68676118), 26/03/2024. A e B: 0/42 com caixa; C: 42/42. Não é acurácia. Filmagem editada por drone e horário de captura desconhecido; sem análise física temporal. Mídia não redistribuída.

## 9. Conclusão e limitações
O fluxo possibilita caracterização geométrica e temporal das plumas que foram segmentadas satisfatoriamente, e uma comparação meteorológica exploratória. A qualidade do detector e das máscaras continua sendo o gargalo. Não há prova de generalização irrestrita, independência plena dos dados, IoU/Dice independente novo para HPWREN, velocidade física ou causalidade. A exigência de vídeo próprio do enunciado **não foi atendida**; autorização da professora está pendente. Pesos e registros completos do Drive precisam ser compartilhados de forma autorizada para reprodução por terceiros.

## 10. Reprodutibilidade e referências
Consulte [instruções do Colab](documentacao/REPRODUCAO.md), [registro das modificações](documentacao/ALTERACOES.md), [referências](documentacao/REFERENCIAS.md), [matriz do roteiro](documentacao/MATRIZ_REQUISITOS.md), [origem das figuras/tabelas](resultados/README.md). Os notebooks históricos em `notebooks/historicos/` registram os treinamentos; **não execute novamente para apresentar**. O exportador copia resultados existentes do Drive em uma nova pasta e ZIP. Não há publicação automática no GitHub, nem acesso implícito ao Drive privado.

Data courtesy of HPWREN, University of California San Diego (https://www.hpwren.ucsd.edu/).

HPWREN data are not intended to be used as a decision-making tool, or as a replacement for such tools.

Dados HPWREN históricos: CC BY-NC 4.0, uso acadêmico não comercial. ERA5: C3S/ECMWF, [DOI 10.24381/cds.adbb2d47](https://doi.org/10.24381/cds.adbb2d47). Licenças específicas em [dados/README](dados/README.md).
