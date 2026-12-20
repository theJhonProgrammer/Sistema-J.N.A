// tb_activity.v — Missao 3. Contagem de toggles por passo, via traco (iverilog).
// Verilator --coverage-toggle da' agregado por sinal, nao pico por passo;
// por isso o pico (nos mudando no mesmo passo) exige contagem por passo aqui.
// X[8:0] = {A[3:0], B[3:0], Cin}. 512 vetores, 511 passos entre consecutivos.
// ORDER=0: natural (X=i). ORDER=1: Gray (X=i^(i>>1), 1 bit de entrada muda por passo).
// Compilar: iverilog -DORDER=0 -o act_nat.vvp tb_activity.v ripple4.v && vvp act_nat.vvp
`timescale 1ns/1ps
`ifndef ORDER
 `define ORDER 0
`endif
module tb_activity;
    reg [8:0] X;
    wire [3:0] A = X[8:5];
    wire [3:0] B = X[4:1];
    wire Cin = X[0];
    wire [3:0] S;
    wire Cout;
    wire [11:0] INT;
    ripple4 dut (.A(A), .B(B), .Cin(Cin), .S(S), .Cout(Cout), .INT(INT));
    wire [4:0] PRIM = {Cout, S};
    integer i, step;
    reg [4:0] prev_prim;
    reg [11:0] prev_int;
    integer prim_t, int_t, tot_t;
    integer total_prim, total_int, total_all;
    integer peak_prim, peak_prim_step, peak_int, peak_int_step, peak_tot, peak_tot_step;
    integer peak_tot_prim_at, peak_tot_int_at;
    function integer popcount5(input [4:0] v);
        integer k; begin popcount5 = 0; for (k=0;k<5;k=k+1) popcount5 = popcount5 + v[k]; end
    endfunction
    function integer popcount12(input [11:0] v);
        integer k; begin popcount12 = 0; for (k=0;k<12;k=k+1) popcount12 = popcount12 + v[k]; end
    endfunction
    initial begin
        total_prim = 0; total_int = 0; total_all = 0;
        peak_prim = 0; peak_prim_step = -1; peak_int = 0; peak_int_step = -1;
        peak_tot = 0; peak_tot_step = -1; peak_tot_prim_at = 0; peak_tot_int_at = 0;
        X = 0; #1;
        prev_prim = PRIM; prev_int = INT;
        for (i = 1; i < 512; i = i + 1) begin
            if (`ORDER == 1) X = i ^ (i >> 1);
            else X = i;
            #1;
            prim_t = popcount5(PRIM ^ prev_prim);
            int_t = popcount12(INT ^ prev_int);
            tot_t = prim_t + int_t;
            total_prim = total_prim + prim_t;
            total_int = total_int + int_t;
            total_all = total_all + tot_t;
            if (prim_t > peak_prim) begin peak_prim = prim_t; peak_prim_step = i; end
            if (int_t > peak_int) begin peak_int = int_t; peak_int_step = i; end
            if (tot_t > peak_tot) begin peak_tot = tot_t; peak_tot_step = i; peak_tot_prim_at = prim_t; peak_tot_int_at = int_t; end
            prev_prim = PRIM; prev_int = INT;
        end
        $display("RESULT ACT ORDER=%0d steps=511 total_prim=%0d total_int=%0d total_all=%0d peak_prim=%0d at_step=%0d peak_int=%0d at_step=%0d peak_tot=%0d at_step=%0d peak_tot_prim=%0d peak_tot_int=%0d",
                 `ORDER, total_prim, total_int, total_all, peak_prim, peak_prim_step, peak_int, peak_int_step, peak_tot, peak_tot_step, peak_tot_prim_at, peak_tot_int_at);
        $finish;
    end
endmodule
