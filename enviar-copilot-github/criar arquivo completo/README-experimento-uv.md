# Teste de legibilidade com MICROSCÓPIO + LUZ ULTRAVIOLETA (09-09-2026)

**Contexto (revelado pelo Jhonatan):** as 9 imagens `ocr-jna-*.png` desta pasta foram
capturadas com a Câmera OCR J.N.A tendo um **MICROSCÓPIO COM LUZ UV** acoplado à lente da
câmera do celular. Não é uma foto comum — é uma captura de lente de aumento com iluminação
ultravioleta.

**Por que isso importa:**
- O filtro **Negativo (tinta clara)** mostrou comportamento INTERESSANTE sob luz UV
  (observação original do Jhonatan) — a luz UV pode fazer certas tintas fluorescerem, e o
  negativo realça/transforma esse efeito de um jeito que só aparece nessa condição.
- As 9 imagens são o MESMO recorte (letras "AC" ampliadas) passado por 9 filtros.

**Resultado do teste de legibilidade (IA/Gemini, notas 1-10):**
| Imagem | Nota | Filtro |
|---|---|---|
| 16-46 | 6 | Binarização P&B limpa (melhor p/ IA) |
| 16-34 | 6 | Alto contraste azul |
| 17-00, 17-03 | 3 | Cor / desfoque |
| 16-39, 16-50, 16-54 | 2 | Pixelado/desfocado |
| 17-07, 17-11 | 2 | Dither/halftone (pior p/ OCR — destrói caracteres) |

**Conclusão:** para IA ler sob UV, binarização limpa e alto contraste vencem; dither é
estético, não serve para OCR.

**Nota:** o `camera_ocr_jna_v1.html` aqui já é a versão com o filtro "Dither Bayer J.N.A"
e com o nome do arquivo salvo contendo o filtro usado (ex.: `ocr-jna-...-binarizado.png`).
