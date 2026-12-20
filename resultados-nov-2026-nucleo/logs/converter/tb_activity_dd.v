// tb_activity_dd.v — Missao 6. Atividade do double dabble W=8 (12 bits BCD).
// PRIM = BCD (12 bits, saida). INT = estagios st[1..7] (84 bits, exclui saida).
// Fase 0: custo isolado por bit de entrada N_j (media sobre 256 estados).
// Fase 1: enumeracao. MAP 0 = identidade (E_j = N_j); MAP 1 = reverso (E_j = N_{7-j}).
//   ORDER 0 = natural, 1 = Gray refletido. Atribuicao por entrada (so' Gray).
//   Cancelamento (natural): previsto = soma dos custos isolados medios dos bits
//   que mudaram; real = toggles do passo.
// Pesos fanout: todos 1 aqui (cada bit de estagio alimenta 1 consumidor) —
//   entao o total ponderado = prim + int; declarado explicitamente.
// Compilar: iverilog -DMAP=<0|1> -DORDER=<0|1> -o actdd_m<MAP>_<o>.vvp tb_activity_dd.v double_dabble.v
`timescale 1ns/1ps
`ifndef MAP
 `define MAP 0
`endif
`ifndef ORDER
 `define ORDER 1
`endif
module tb_activity_dd;
    reg [7:0] X;
    reg [7:0] P;
    reg phase; // 0=isolado (usa P), 1=enumeracao (usa X via MAP)
    reg [7:0] N;
    wire [11:0] BCD;
    wire [83:0] INT;
    double_dabble #(.W(8), .NDIG(3)) dut (.N(N), .BCD(BCD), .INT(INT));
    wire [11:0] PRIM = BCD;
    always @* begin
        if (phase == 0) N = P;
        else if (`MAP == 1) N = {X[0],X[1],X[2],X[3],X[4],X[5],X[6],X[7]};
        else N = X;
    end
    function integer e2n(input integer j);
        begin
            if (`MAP == 1) e2n = 7 - j;
            else e2n = j;
        end
    endfunction
    function integer pc12(input [11:0] v);
        integer k; begin pc12 = 0; for (k=0;k<12;k=k+1) pc12 = pc12 + v[k]; end
    endfunction
    function integer pc84(input [83:0] v);
        integer k; begin pc84 = 0; for (k=0;k<84;k=k+1) pc84 = pc84 + v[k]; end
    endfunction
    function integer pc8(input [7:0] v);
        integer k; begin pc8 = 0; for (k=0;k<8;k=k+1) pc8 = pc8 + v[k]; end
    endfunction
    integer v, s, i, j;
    reg [11:0] prev_prim;
    reg [83:0] prev_int;
    reg [7:0] prev_X;
    integer prim_t, int_t;
    integer iso_sp [0:7], iso_si [0:7];
    integer attr_p [0:7], attr_i [0:7];
    integer total_prim, total_int, total_inflips;
    integer peak_prim, peak_prim_step, peak_int, peak_int_step, peak_tot, peak_tot_step;
    real pred_r, act_sum_r, pred_sum_r;
    integer bin_lo, bin_mid, bin_one, bin_hi;
    initial begin
        for (v=0; v<8; v=v+1) begin
            iso_sp[v]=0; iso_si[v]=0; attr_p[v]=0; attr_i[v]=0;
        end
        phase = 0;
        for (v=0; v<8; v=v+1) begin
            for (s=0; s<256; s=s+1) begin
                P = s; #1;
                prev_prim = PRIM; prev_int = INT;
                P = s ^ (1 << v); #1;
                iso_sp[v] = iso_sp[v] + pc12(PRIM ^ prev_prim);
                iso_si[v] = iso_si[v] + pc84(INT ^ prev_int);
            end
            $display("ISO v=%0d sum_prim=%0d sum_int=%0d mean_tot=%0.3f",
                     v, iso_sp[v], iso_si[v], (iso_sp[v]+iso_si[v])*1.0/256);
        end
        total_prim=0; total_int=0; total_inflips=0;
        peak_prim=0; peak_prim_step=-1; peak_int=0; peak_int_step=-1;
        peak_tot=0; peak_tot_step=-1;
        act_sum_r=0.0; pred_sum_r=0.0; bin_lo=0; bin_mid=0; bin_one=0; bin_hi=0;
        phase = 1;
        X = 0; #1;
        prev_X = X; prev_prim = PRIM; prev_int = INT;
        for (i=1; i<256; i=i+1) begin
            if (`ORDER == 1) X = i ^ (i >> 1);
            else X = i;
            #1;
            prim_t = pc12(PRIM ^ prev_prim);
            int_t = pc84(INT ^ prev_int);
            total_prim = total_prim + prim_t;
            total_int = total_int + int_t;
            total_inflips = total_inflips + pc8(X ^ prev_X);
            if (prim_t > peak_prim) begin peak_prim = prim_t; peak_prim_step = i; end
            if (int_t > peak_int) begin peak_int = int_t; peak_int_step = i; end
            if (prim_t + int_t > peak_tot) begin peak_tot = prim_t + int_t; peak_tot_step = i; end
            pred_r = 0.0;
            for (j=0; j<8; j=j+1) begin
                if (((X ^ prev_X) >> j) & 1) begin
                    pred_r = pred_r + (iso_sp[e2n(j)] + iso_si[e2n(j)]) * 1.0 / 256;
                    if (`ORDER == 1) begin
                        attr_p[e2n(j)] = attr_p[e2n(j)] + prim_t;
                        attr_i[e2n(j)] = attr_i[e2n(j)] + int_t;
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
            prev_prim = PRIM; prev_int = INT;
            prev_X = X;
        end
        $display("RESULT6 MAP=%0d ORDER=%0d inflips=%0d total_prim=%0d total_int=%0d total_all=%0d mean_prim=%0.3f mean_int=%0.3f peak_prim=%0d at_step=%0d peak_int=%0d at_step=%0d peak_tot=%0d at_step=%0d cancel_ratio=%0.3f bins_lo=%0d bins_mid=%0d bins_one=%0d bins_hi=%0d",
                 `MAP, `ORDER, total_inflips, total_prim, total_int, total_prim+total_int,
                 total_prim*1.0/255, total_int*1.0/255,
                 peak_prim, peak_prim_step, peak_int, peak_int_step, peak_tot, peak_tot_step,
                 (pred_sum_r > 0.0) ? act_sum_r/pred_sum_r : 0.0, bin_lo, bin_mid, bin_one, bin_hi);
        for (v=0; v<8; v=v+1)
            $display("ATTR v=%0d prim=%0d int=%0d", v, attr_p[v], attr_i[v]);
        $finish;
    end
endmodule
