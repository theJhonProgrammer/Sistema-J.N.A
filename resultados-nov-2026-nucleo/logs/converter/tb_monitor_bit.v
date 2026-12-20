// tb_monitor_bit.v — Missao 5. Monitor de afinidade num bit de saida do conversor.
// MODE 0: pizu_comb (base 2^K), saida DIG[BIT] — previsao: afim, suporte <= 1 (projecao).
// MODE 1: double_dabble (base 10), saida BCD[BIT] — previsao: nao-afim na maioria.
// W=8, N=8 entradas. E ascendente 0..255 (coeficientes aprendidos antes do uso).
// Compilar: iverilog -DMODE=<0|1> -DK=<k> -DBIT=<b> -o mon_m<MODE>_k<K>_b<B>.vvp tb_monitor_bit.v affine_monitor.v pizu_pow2.v double_dabble.v
//   (para MODE=1, K e ignorado; BIT 0..11; para MODE=0, BIT 0..7)
`timescale 1ns/1ps
`ifndef MODE
 `define MODE 0
`endif
`ifndef K
 `define K 4
`endif
`ifndef BIT
 `define BIT 0
`endif
module tb_monitor_bit;
    reg clk = 0;
    reg rst = 1;
    reg [7:0] E = 0;
    wire f_pizu, f_dd;
    wire [7:0] DIG;
    wire [11:0] BCD;
    wire [83:0] INT_UNUSED;
    pizu_comb #(.K(`K), .W(8)) cut_p (.N(E), .DIG(DIG));
    double_dabble #(.W(8), .NDIG(3)) cut_d (.N(E), .BCD(BCD), .INT(INT_UNUSED));
    assign f_pizu = DIG[`BIT];
    assign f_dd = BCD[`BIT];
    wire f_in = (`MODE == 0) ? f_pizu : f_dd;
    wire b;
    wire [7:0] a;
    wire bad;
    affine_monitor #(.N(8)) mon (.clk(clk), .rst(rst), .E(E), .f_in(f_in), .b(b), .a(a), .bad(bad));
    integer i;
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); rst = 0;
        for (i = 0; i < 256; i = i + 1) begin
            E = i;
            @(posedge clk); #1;
        end
        $display("RESULT5 MODE=%0d K=%0d BIT=%0d learned_b=%0d learned_a=%02h bad=%0d",
                 `MODE, `K, `BIT, b, a, bad);
        $finish;
    end
endmodule
