// jna_autoteste.v — Fase 2, peca 2: monitor de afinidade como autoteste.
// Um contador interno varre E=0..2^N-1 alimentando o bloco sob teste e
// o monitor (affine_monitor.v, Missao 1). No fim: bad=0 se o bloco e
// afim (f = b ^ XOR(a[j]&E[j])), bad=1 se nao e. Estado do monitor:
// N+2 FFs; a tabela-verdade teria 2^N bits. N=10 e o ponto onde o
// monitor passa a tabela em LUTs (crossover medido entre N=9 e N=10).
//
// sel escolhe o bloco sob teste (modelo de estudo):
//   0 = paridade de 10 bits        (afim,     bad esperado 0)
//   1 = XNOR de 10 bits            (afim,     bad esperado 0)
//   2 = (E0&E1) ^ E2 ^ E3          (nao afim, bad esperado 1)
//   3 = maioria de E0,E1,E2        (nao afim, bad esperado 1)
// Fronteira: afinidade nao e defeito em si (CRC/ECC devem ser afins);
// o alarme so vale onde o bloco deveria ser nao-linear.
module jna_autoteste #(
    parameter N = 10
) (
    input  wire       clk,
    input  wire       rst,
    input  wire       inicia,
    input  wire [1:0] sel,
    output reg        ocupado,
    output reg        pronto,
    output wire       bad,
    output wire       b,
    output wire [N-1:0] a
);
    reg [N-1:0] E;
    reg rodando;

    wire f_paridade = ^E;
    wire f_xnor     = ~^E;
    wire f_and_xor  = (E[0] & E[1]) ^ E[2] ^ E[3];
    wire f_maioria  = (E[0]&E[1]) | (E[0]&E[2]) | (E[1]&E[2]);
    wire f_in = (sel == 2'd0) ? f_paridade :
                (sel == 2'd1) ? f_xnor :
                (sel == 2'd2) ? f_and_xor : f_maioria;

    wire rst_monitor = rst | (inicia & ~rodando);
    affine_monitor #(.N(N)) monitor (
        .clk(clk), .rst(rst_monitor), .E(E), .f_in(f_in),
        .b(b), .a(a), .bad(bad)
    );

    always @(posedge clk) begin
        if (rst) begin
            E <= {N{1'b0}}; rodando <= 1'b0;
            ocupado <= 1'b0; pronto <= 1'b0;
        end else if (inicia && !rodando) begin
            E <= {N{1'b0}}; rodando <= 1'b1;
            ocupado <= 1'b1; pronto <= 1'b0;
        end else if (rodando) begin
            if (E == {N{1'b1}}) begin
                rodando <= 1'b0; ocupado <= 1'b0; pronto <= 1'b1;
            end else begin
                E <= E + 1'b1;
            end
        end
    end
endmodule
