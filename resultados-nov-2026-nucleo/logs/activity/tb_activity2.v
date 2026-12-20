// tb_activity2.v — Missao 3, adendo 4: sweep de pinout + fanout + flips de entrada.
// X[8:0] e' o vetor de enumeracao (i natural, ou g(i)=i^(i>>1) Gray refletido).
// MAP define qual bit de X vai para cada entrada do somador:
//   MAP=0 orig:      E0=Cin, E1=B0, E2=B1, E3=B2, E4=B3, E5=A0, E6=A1, E7=A2, E8=A3
//   MAP=1 identity:  E0=A0, E1=A1, E2=A2, E3=A3, E4=B0, E5=B1, E6=B2, E7=B3, E8=Cin
//   MAP=2 reverse:   E0=Cin, E1=B3, E2=B2, E3=B1, E4=B0, E5=A3, E6=A2, E7=A1, E8=A0
//   MAP=3 interleave: E0=A0, E1=B0, E2=A1, E3=B1, E4=A2, E5=B2, E6=A3, E7=B3, E8=Cin
// Conjuntos (declarado): PRIM = S[3:0]+Cout (5 nos, peso 1);
//   INT = x1,a1,a2 por FA (12 nos; x1 peso 2, a1/a2 peso 1) — EXCLUI a saida;
//   CARRY = c1,c2,c3 (3 nos, peso 2) — separado, nao entra em PRIM nem INT.
// Fanout: x1 alimenta xor2 e and2 (2); a1/a2 alimentam or (1); S/Cout saida (1);
//   carry alimenta cin do proximo FA, que alimenta xor2 e and2 (2).
// Compilar: iverilog -DMAP=<0..3> -DORDER=<0|1> -o act_m<MAP>_<o>.vvp tb_activity2.v ripple4.v
`timescale 1ns/1ps
`ifndef MAP
 `define MAP 0
`endif
`ifndef ORDER
 `define ORDER 0
`endif
module tb_activity2;
    reg [8:0] X;
    reg [3:0] A, B;
    reg Cin;
    wire [3:0] S;
    wire Cout;
    wire [11:0] INT;
    wire [2:0] CARRY;
    ripple4 dut (.A(A), .B(B), .Cin(Cin), .S(S), .Cout(Cout), .INT(INT), .CARRY(CARRY));
    wire [4:0] PRIM = {Cout, S};
    always @* begin
        case (`MAP)
            1: begin A = X[3:0]; B = X[7:4]; Cin = X[8]; end
            2: begin A = {X[5],X[6],X[7],X[8]}; B = {X[1],X[2],X[3],X[4]}; Cin = X[0]; end
            3: begin A = {X[6],X[4],X[2],X[0]}; B = {X[7],X[5],X[3],X[1]}; Cin = X[8]; end
            default: begin A = X[8:5]; B = X[4:1]; Cin = X[0]; end
        endcase
    end
    integer i;
    reg [8:0] prev_X;
    reg [4:0] prev_prim;
    reg [11:0] prev_int;
    reg [2:0] prev_carry;
    integer prim_t, int_t, carry_t, x1_t, inflips_t;
    integer total_prim, total_int, total_carry, total_inflips, total_w;
    integer peak_prim, peak_prim_step, peak_int, peak_int_step, peak_tot, peak_tot_step;
    integer peak_tot_prim_at, peak_tot_int_at;
    function integer pc5(input [4:0] v);
        integer k; begin pc5 = 0; for (k=0;k<5;k=k+1) pc5 = pc5 + v[k]; end
    endfunction
    function integer pc12(input [11:0] v);
        integer k; begin pc12 = 0; for (k=0;k<12;k=k+1) pc12 = pc12 + v[k]; end
    endfunction
    function integer pc3(input [2:0] v);
        integer k; begin pc3 = 0; for (k=0;k<3;k=k+1) pc3 = pc3 + v[k]; end
    endfunction
    function integer pc9(input [8:0] v);
        integer k; begin pc9 = 0; for (k=0;k<9;k=k+1) pc9 = pc9 + v[k]; end
    endfunction
    initial begin
        total_prim = 0; total_int = 0; total_carry = 0; total_inflips = 0; total_w = 0;
        peak_prim = 0; peak_prim_step = -1; peak_int = 0; peak_int_step = -1;
        peak_tot = 0; peak_tot_step = -1; peak_tot_prim_at = 0; peak_tot_int_at = 0;
        X = 0; #1;
        prev_X = X; prev_prim = PRIM; prev_int = INT; prev_carry = CARRY;
        for (i = 1; i < 512; i = i + 1) begin
            if (`ORDER == 1) X = i ^ (i >> 1);
            else X = i;
            #1;
            inflips_t = pc9(X ^ prev_X);
            prim_t = pc5(PRIM ^ prev_prim);
            int_t = pc12(INT ^ prev_int);
            carry_t = pc3(CARRY ^ prev_carry);
            x1_t = pc12((INT ^ prev_int) & 12'b100100100100);
            total_prim = total_prim + prim_t;
            total_int = total_int + int_t;
            total_carry = total_carry + carry_t;
            total_inflips = total_inflips + inflips_t;
            total_w = total_w + prim_t + (2*x1_t + (int_t - x1_t)) + 2*carry_t;
            if (prim_t > peak_prim) begin peak_prim = prim_t; peak_prim_step = i; end
            if (int_t > peak_int) begin peak_int = int_t; peak_int_step = i; end
            if (prim_t + int_t > peak_tot) begin
                peak_tot = prim_t + int_t; peak_tot_step = i;
                peak_tot_prim_at = prim_t; peak_tot_int_at = int_t;
            end
            prev_X = X; prev_prim = PRIM; prev_int = INT; prev_carry = CARRY;
        end
        $display("RESULT SWEEP MAP=%0d ORDER=%0d steps=511 inflips=%0d total_prim=%0d total_int=%0d total_carry=%0d total_all17=%0d total_w=%0d peak_prim=%0d at_step=%0d peak_int=%0d at_step=%0d peak_tot=%0d at_step=%0d peak_tot_prim=%0d peak_tot_int=%0d",
                 `MAP, `ORDER, total_inflips, total_prim, total_int, total_carry, total_prim+total_int, total_w, peak_prim, peak_prim_step, peak_int, peak_int_step, peak_tot, peak_tot_step, peak_tot_prim_at, peak_tot_int_at);
        $finish;
    end
endmodule
