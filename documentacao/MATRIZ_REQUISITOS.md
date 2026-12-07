# Matriz de atendimento ao enunciado
Base: PDF “Projeto de detecção e análise de pluma”, 5 páginas; evidência: notebook V2 revisão em lote (2). Seções abaixo referem-se à numeração original mantida no notebook.

| Roteiro | Requisito | Evidência | Estado / pendência |
|---|---|---|---|
| 1 | Fluxo, definição de pluma, atributos e comparação vento | Introdução; §§ 8–12, 42 frames, 9 máscaras positivas | Atendido para caso observacional, sem trajetória física |
| 2 | Perguntas verificáveis; dados independentes | §§ 2, 6, 10–12; comparação por domínio | Parcial: autocorrelação, sobreposição desconhecida e histórico já consultado |
| 3.1 | Vídeo próprio documentado e validação nele, exemplos positivos/negativos | §§ 5, 10; HPWREN público, 19 positivas/23 negativas | Não atendido no vídeo próprio; autorização da professora não confirmada |
| 3.2 | Metadados, coordenadas e UTC | §§ 1, 4–5; catálogo 81 capturas, horário UTC, câmera nominal | Parcial: geolocalização e azimute aproximados; BBC sem hora de captura |
| 4 | Partições antes de ajuste e agrupamento | §§ 2, 6; 1.399/820/4.888; auditoria sem candidatos | Parcial: origem Smoke desconhecida, dHash não prova independência; treino/val IJmond com câmera comum |
| 5 | Transformações, pares de SR, teste, artefatos | § 3; 41 imagens IJmond; comparação nativa/baixa/bicúbica/Real-ESRGAN e cinco painéis | Parcial: inspeção qualitativa disponível, registro sistemático de artefatos não demonstrado; teste histórico não cego |
| 6 | Treinar YOLO, registrar versão, resolução, épocas, seed/augmentações e predições | § 2; históricos A/B/C; curvas e tabelas; § 8 | Implementado; recuperar `args.yaml`, hashes e manifestos completos para auditoria externa |
| 7 | SAM revisado e atributos de máscaras validadas | §§ 8–11, revisão 42/42, 9 aprovadas, 23 ausências, 10 lacunas positivas | Atendido no procedimento visual; sem IoU/Dice independente novo, incerteza subjetiva |
| 8 | Associação temporal, lacunas, deslocamento aparente | §§ 9b, 11; 41 pares estáveis; 7 associados; px/min | Atendido para a amostra, não trajetória física |
| 9 | ERA5 variáveis, unidade/nível, resolução, localização, UTC, sinais | §§ 4, 12; NetCDF 150 registros; 42 interpolados; 7 pares | Atendido como associação condicional; azimute e altura da pluma desconhecidos |
| 10 | Versões, splits, transformações, métricas, figuras, pesos/predições versionados e código reproduzível | §§ 1–15; IDs de run, caches, históricos, ZIP e exportador | Parcial: pesos, registros originais, manifestos e ambiente completo ainda precisam ser compartilhados; execução externa não testada |

O roteiro não exige novo IoU/Dice do HPWREN nem simulação numérica de advecção-difusão. A gravação própria é explicitamente requerida. Não atribuímos nota ou porcentagem arbitrária.
