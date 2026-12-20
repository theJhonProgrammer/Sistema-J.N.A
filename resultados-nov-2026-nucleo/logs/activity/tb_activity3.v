// tb_activity3.v — Missao 3, fechamento com mecanismo.
// Fase 0: vetor de custo isolado. P[8:0]={A[3:0],B[3:0],Cin}; indice v:
//   v0=Cin, v1=B0, v2=B1, v3=B2, v4=B3, v5=A0, v6=A1, v7=A2, v8=A3.
//   Para cada v e cada estado s (0..511): mede toggles ao virar so' v.
//   Media = soma/512 (cada par nao ordenado contado 2x, media inalterada).
// Fase 1: enumeracao (MAP x ORDER). MAP como em tb_activity2.v; ORDER 0=natural, 1=Gray refletido.
//   Atribuicao por entrada (so' Gray, 1 bit por passo, atribuicao exata).
//   Cancelamento (natural): previsto = soma dos custos isolados medios dos bits
//   que mudaram no passo; real = toggles do passo; razao = real/previsto.
//   Ponderado: w = prim*1 + x1*2 + (a1,a2)*1 + carry*2.
// Compilar: iverilog -DMAP=<0..3> -DORDER=<0|1> -o act3_m<MAP>_<o>.vvp tb_activity3.v ripple4.v
`timescale 1ns/1ps
`ifndef MAP
 `define MAP 0
`endif
`ifndef ORDER
 `define ORDER 1
`endif
module tb_activity3;
    reg [8:0] X;
    reg [8:0] P;
    reg phase; // 0=isolado (usa P), 1=enumeracao (usa X via MAP)
    reg [3:0] A, B;
    reg Cin;
    wire [3:0] S;
    wire Cout;
    wire [11:0] INT;
    wire [2:0] CARRY;
    ripple4 dut (.A(A), .B(B), .Cin(Cin), .S(S), .Cout(Cout), .INT(INT), .CARRY(CARRY));
    wire [4:0] PRIM = {Cout, S};
    always @* begin
        if (phase == 0) begin
            A = P[8:5]; B = P[4:1]; Cin = P[0];
        end else begin
            case (`MAP)
                1: begin A = X[3:0]; B = X[7:4]; Cin = X[8]; end
                2: begin A = {X[5],X[6],X[7],X[8]}; B = {X[1],X[2],X[3],X[4]}; Cin = X[0]; end
                3: begin A = {X[6],X[4],X[2],X[0]}; B = {X[7],X[5],X[3],X[1]}; Cin = X[8]; end
                default: begin A = X[8:5]; B = X[4:1]; Cin = X[0]; end
            endcase
        end
    end
    function integer e2v(input integer j);
        begin
            case (`MAP)
                1: case (j) 0: e2v=5; 1: e2v=6; 2: e2v=7; 3: e2v=8; 4: e2v=1; 5: e2v=2; 6: e2v=3; 7: e2v=4; default: e2v=0; endcase
                2: case (j) 0: e2v=0; 1: e2v=4; 2: e2v=3; 3: e2v=2; 4: e2v=1; 5: e2v=8; 6: e2v=7; 7: e2v=6; default: e2v=5; endcase
                3: case (j) 0: e2v=5; 1: e2v=1; 2: e2v=6; 3: e2v=2; 4: e2v=7; 5: e2v=3; 6: e2v=8; 7: e2v=4; default: e2v=0; endcase
                default: e2v=j;
            endcase
        end
    endfunction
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
    integer v, s, i, j;
    reg [4:0] prev_prim;
    reg [11:0] prev_int;
    reg [2:0] prev_carry;
    integer prim_t, int_t, carry_t, x1_t, w_t;
    integer iso_sp [0:8], iso_si [0:8], iso_sc [0:8], iso_sw [0:8];
    integer attr_p [0:8], attr_i [0:8], attr_c [0:8], attr_w [0:8];
    integer total_prim, total_int, total_carry, total_w, total_inflips;
    integer peak_prim, peak_prim_step, peak_int, peak_int_step, peak_w, peak_w_step, peak_tot, peak_tot_step;
    real pred_r, act_sum_r, pred_sum_r;
    integer bin_lo, bin_mid, bin_one, bin_hi;
    initial begin
        for (v=0; v<9; v=v+1) begin
            iso_sp[v]=0; iso_si[v]=0; iso_sc[v]=0; iso_sw[v]=0;
            attr_p[v]=0; attr_i[v]=0; attr_c[v]=0; attr_w[v]=0;
        end
        // ---- Fase 0: custo isolado ----
        phase = 0;
        for (v=0; v<9; v=v+1) begin
            for (s=0; s<512; s=s+1) begin
                P = s; #1;
                prev_prim = PRIM; prev_int = INT; prev_carry = CARRY;
                P = s ^ (1 << v); #1;
                prim_t = pc5(PRIM ^ prev_prim);
                int_t = pc12(INT ^ prev_int);
                carry_t = pc3(CARRY ^ prev_carry);
                x1_t = pc12((INT ^ prev_int) & 12'b100100100100);
                iso_sp[v] = iso_sp[v] + prim_t;
                iso_si[v] = iso_si[v] + int_t;
                iso_sc[v] = iso_sc[v] + carry_t;
                iso_sw[v] = iso_sw[v] + prim_t + 2*x1_t + (int_t - x1_t) + 2*carry_t;
            end
            $display("ISO v=%0d sum_prim=%0d sum_int=%0d sum_carry=%0d sum_w=%0d mean_tot17=%0.3f mean_w=%0.3f",
                     v, iso_sp[v], iso_si[v], iso_sc[v], iso_sw[v],
                     (iso_sp[v]+iso_si[v])*1.0/512, iso_sw[v]*1.0/512);
        end
        // ---- Fase 1: enumeracao ----
        total_prim=0; total_int=0; total_carry=0; total_w=0; total_inflips=0;
        peak_prim=0; peak_prim_step=-1; peak_int=0; peak_int_step=-1;
        peak_w=0; peak_w_step=-1; peak_tot=0; peak_tot_step=-1;
        act_sum_r=0.0; pred_sum_r=0.0; bin_lo=0; bin_mid=0; bin_one=0; bin_hi=0;
        phase = 1;
        X = 0; #1;
        prev_X = X;
        prev_prim = PRIM; prev_int = INT; prev_carry = CARRY;
        for (i=1; i<512; i=i+1) begin
            if (`ORDER == 1) X = i ^ (i >> 1);
            else X = i;
            #1;
            prim_t = pc5(PRIM ^ prev_prim);
            int_t = pc12(INT ^ prev_int);
            carry_t = pc3(CARRY ^ prev_carry);
            x1_t = pc12((INT ^ prev_int) & 12'b100100100100);
            w_t = prim_t + 2*x1_t + (int_t - x1_t) + 2*carry_t;
            total_prim = total_prim + prim_t;
            total_int = total_int + int_t;
            total_carry = total_carry + carry_t;
            total_w = total_w + w_t;
            total_inflips = total_inflips + pc9(X ^ prev_X);
            if (prim_t > peak_prim) begin peak_prim = prim_t; peak_prim_step = i; end
            if (int_t > peak_int) begin peak_int = int_t; peak_int_step = i; end
            if (w_t > peak_w) begin peak_w = w_t; peak_w_step = i; end
            if (prim_t + int_t > peak_tot) begin peak_tot = prim_t + int_t; peak_tot_step = i; end
            // cancelamento + atribuicao: bits de E que mudaram neste passo
            pred_r = 0.0;
            for (j=0; j<9; j=j+1) begin
                if (((X ^ prev_X) >> j) & 1) begin
                    pred_r = pred_r + (iso_sp[e2v(j)] + iso_si[e2v(j)]) * 1.0 / 512;
                    if (`ORDER == 1) begin
                        attr_p[e2v(j)] = attr_p[e2v(j)] + prim_t;
                        attr_i[e2v(j)] = attr_i[e2v(j)] + int_t;
                        attr_c[e2v(j)] = attr_c[e2v(j)] + carry_t;
                        attr_w[e2v(j)] = attr_w[e2v(j)] + w_t;
                    end
                end
            end
            act_sum_r = act_sum_r + (prim_t + int_t);
            pred_sum_r = pred_sum_r + pred_r;
            if (pred_r == 0.0) bin_lo = bin_lo + 1;
            else if ((prim_t+int_t)/pred_r < 0.5) bin_lo = bin_lo + 1;
            else if ((prim_t+int_t)/pred_r < 0.9) bin_mid = bin_mid + 1;
            else if ((prim_t+int_t)/pred_r <= 1.1) bin_one = bin_one + 1;
            else bin_hi = bin_hi + 1;
            prev_prim = PRIM; prev_int = INT; prev_carry = CARRY;
            prev_X = X;
        end
        $display("RESULT3 MAP=%0d ORDER=%0d inflips=%0d total_prim=%0d total_int=%0d total_carry=%0d total_all17=%0d total_w=%0d mean_prim=%0.3f mean_int=%0.3f mean_w=%0.3f peak_prim=%0d at_step=%0d peak_int=%0d at_step=%0d peak_w=%0d at_step=%0d peak_tot=%0d at_step=%0d cancel_ratio=%0.3f bins_lo=%0d bins_mid=%0d bins_one=%0d bins_hi=%0d",
                 `MAP, `ORDER, total_inflips, total_prim, total_int, total_carry, total_prim+total_int, total_w,
                 total_prim*1.0/511, total_int*1.0/511, total_w*1.0/511,
                 peak_prim, peak_prim_step, peak_int, peak_int_step, peak_w, peak_w_step, peak_tot, peak_tot_step,
                 (pred_sum_r > 0.0) ? act_sum_r/pred_sum_r : 0.0, bin_lo, bin_mid, bin_one, bin_hi);
        for (v=0; v<9; v=v+1)
            $display("ATTR v=%0d prim=%0d int=%0d carry=%0d w=%0d", v, attr_p[v], attr_i[v], attr_c[v], attr_w[v]);
        $finish;
    end
    reg [8:0] prev_X;
endmodule
