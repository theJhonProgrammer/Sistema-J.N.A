// affine_monitor.v — Missao 1, PIZU (agente) sintetizando o MONITOR de afinidade
// do METODO PIZU de Jhonatan. Nao confundir os dois "PIZU".
// Regra (E = contador EXTERNO, nao conta nos FFs):
//   E=0        -> b <= f_in
//   E potencia de 2 -> a[ctz(E)] <= f_in ^ b
//   senao      -> pred = b ^ XOR(a[j] & E[j]); se f_in != pred, bad <= 1
// Estado: b (1), a[N] (N), bad (1) => N+2 FFs previstos.
// Yosys 0.33, synth_ice40 -top affine_monitor; stat
// ulimit -v 1048576 em cada comando. Um circuito por vez.
`default_nettype none
module affine_monitor #(
    parameter N = 8
) (
    input  wire clk,
    input  wire rst,
    input  wire [N-1:0] E,
    input  wire f_in,
    output reg b,
    output reg [N-1:0] a,
    output reg bad
);
    wire is_pow2 = (E != {N{1'b0}}) && ((E & (E - 1'b1)) == {N{1'b0}});
    wire pred = b ^ (^(a & E));

    // ctz(E): indice do unico bit 1, valido quando is_pow2
    reg [$clog2(N)-1:0] ctz;
    integer i;
    always @* begin
        ctz = 0;
        for (i = 0; i < N; i = i + 1) begin
            if (E[i])
                ctz = i[$clog2(N)-1:0];
        end
    end

    always @(posedge clk) begin
        if (rst) begin
            b <= 1'b0;
            a <= {N{1'b0}};
            bad <= 1'b0;
        end else if (E == {N{1'b0}}) begin
            b <= f_in;
        end else if (is_pow2) begin
            a[ctz] <= f_in ^ b;
        end else if (f_in != pred) begin
            bad <= 1'b1;
        end
    end
endmodule
`default_nettype wire
