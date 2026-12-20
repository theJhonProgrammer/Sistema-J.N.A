// golden_direct.v — Correcao B, 2026-12-10
// Golden DIRETO de saida esperada: conhece (b*,a*) do gabarito (parity8: b*=0, a*=FF),
// calcula f_exp = b* ^ XOR(a*[j] & E[j]) a cada E e compara com f_in.
// Nao aprende coeficientes: (b*,a*) sao carregados no reset e nao mudam.
// Estado conceitual: b* (1) + a* (N) + gold_bad (1) = N+2 bits, igual ao monitor.
// Na sintese, b*/a* constantes propagam e sobra so' gold_bad como FF —
// isso sera reportado como medido, sem forcar.
`default_nettype none
module golden_direct #(
    parameter N = 8
) (
    input  wire clk,
    input  wire rst,
    input  wire [N-1:0] E,
    input  wire f_in,
    output reg gold_bad
);
    reg b_star;
    reg [N-1:0] a_star;
    wire f_exp = b_star ^ (^(a_star & E));
    always @(posedge clk) begin
        if (rst) begin
            b_star <= 1'b0;
            a_star <= {N{1'b1}};
            gold_bad <= 1'b0;
        end else if (f_in != f_exp) begin
            gold_bad <= 1'b1;
        end
    end
endmodule
`default_nettype wire
