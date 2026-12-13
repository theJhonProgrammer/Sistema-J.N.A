# Ledger patch LOCAL (M7 preparado, NAO commitado, aguardando Jhonatan)
Sem outubro/RM/§x. Cada item com fonte local (script/log/sha no relatorio).
1. P1-gauge — assinatura ordem k, intervalo [1,2^(k+1)-1], gauge C(0)~f(0). Fonte: M5 Python.
2. N7-e_b — Mersenne/Thabit orbitas de e1, sementes 1 e 2. Fonte: M5 Python.
3. big-div-formula — big_k(W)=floor(W*log10(2)/k); previsor fixo/Bresenham. Fonte: M1 Python.
4. limit-theorem — denominador impar periodico exato (divNu); log10(2) irracional, sem regra periodica. Fonte: M1+prova.
5. divNu-correction — q=S+floor(D_B(n)/d), r=D_B(n) mod d, casting-out; forma fechada verificada 2026-12-13 (bad=0, w=1..16). Fonte: M0 repo+M1+m3b script.
6. DD-seq-baseline — W32 94/80/32 vence hibrido 536/166/128; latencia ns NAO medida (sem Fmax; profundidade dd_comb 75 celulas W32). Fonte: M2 Yosys.
7. affine-invariant — permutacao E complemento de entradas preserva afinidade (byte-reversal = complemento das 3 variaveis baixas, nao permutacao — correcao Qwen 2.2); many-to-one corrompe; 2796 nao reproduzido. Fonte: M4 Python.
8. bridges-dead — N10/N11/N12/N13 refutadas como escritas. Fonte: M6.
9. CSA (4 operandos x 4 bits, exaustivo 65.536):
   total: nunca ganha — natural +28,7% (512422 vs 398192), Gray empate 0,04% (372526 vs 372663)
   pico interno: ganha so sob Gray (csa 6 vs ripple 10); perde na natural (csa 16 vs ripple 10)
   com fanout (s1/c1 peso2, resto1): natural csa 689534 vs ripple 398192; Gray csa 470686 vs ripple 372663;
   pico total com fanout Gray csa 13 vs ripple 16, natural csa 28 vs ripple 16
   previsao incondicional do Qwen (CSA reduz pico) REFUTADA na natural — erro registrado
   sintese: ripple 15 LUT/14 CARRY, csa 23/4 (logs distintos; somadores ripple mesma largura)
   Fonte: M3b Python+iverilog exaustivo+Yosys.
NAO commitar: RM Out, §x, numeros de outubro nao reproduzidos.
