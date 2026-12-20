// bist.v — Missao 2, BIST completo. CUT = parity8, monitor = affine_monitor (N=8).
// Contador E natural, EXTERNO ao monitor (E e' entrada do monitor, nao FF dele).
// FAULT: 0=sem falha (controle), 1=stuck-at-0 em a3, 2=a5 removida (presa em 0),
//        3=AND pequeno inserido f=parity^(a0&a1), 4=XNOR (f=~parity),
//        5=XNOR (mesmo CUT que 4, golden diferente)
// GOLDEN_MODE: 0= golden compara SO a_j ; 1= golden compara b + a_j
// Golden parity8: b=0, a=8'hFF.
// detected (so' vale em done=1) = bad | golden_mismatch
// first_bad_E: E exato em que o monitor rejeita (pred != f), capturado no
//   proprio ciclo, por logica combinacional duplicada so' para instrumentacao.
`default_nettype none
module bist #(
    parameter N = 8,
    parameter FAULT = 0,
    parameter GOLDEN_MODE = 1
) (
    input  wire clk,
    input  wire rst,
    output reg  [N-1:0] E,
    output wire f_in,
    output wire bad,
    output wire b_learned,
    output wire [N-1:0] a_learned,
    output reg  done,
    output wire golden_mismatch,
    output wire detected,
    output reg  [N-1:0] first_bad_E,
    output reg  first_bad_valid
);
    wire [N-1:0] a_raw = E;
    reg  [N-1:0] a_cut;
    reg  f_cut;
    always @* begin
        case (FAULT)
            1: a_cut = {a_raw[7:4], 1'b0, a_raw[2:0]}; // a3 stuck-at-0
            2: a_cut = {a_raw[7:6], 1'b0, a_raw[4:0]}; // a5 removida -> 0
            default: a_cut = a_raw;
        endcase
        if (FAULT == 3)
            f_cut = (^a_raw) ^ (a_raw[0] & a_raw[1]);
        else if (FAULT == 4 || FAULT == 5)
            f_cut = ~^a_raw; // XNOR8
        else
            f_cut = ^a_cut;
    end
    assign f_in = f_cut;

    affine_monitor #(.N(N)) mon (
        .clk(clk), .rst(rst), .E(E), .f_in(f_in),
        .b(b_learned), .a(a_learned), .bad(bad)
    );

    // golden parity8: b=0, a=FF
    assign golden_mismatch = (GOLDEN_MODE == 0)
        ? (a_learned != {N{1'b1}})
        : ((b_learned != 1'b0) || (a_learned != {N{1'b1}}));
    assign detected = bad | golden_mismatch;

    // contador natural, para em 255 (done no ciclo em que E=255 e' processado)
    always @(posedge clk) begin
        if (rst) begin
            E <= {N{1'b0}};
            done <= 1'b0;
        end else if (!done) begin
            if (E == {N{1'b1}})
                done <= 1'b1;
            else
                E <= E + 1'b1;
        end
    end

    // captura do primeiro E de rejeicao (instrumentacao, usa valores pre-borda)
    wire is_pow2_b = (E != {N{1'b0}}) && ((E & (E - 1'b1)) == {N{1'b0}});
    wire pred_b = b_learned ^ (^(a_learned & E));
    wire mismatch_now = !rst && !done && (E != {N{1'b0}}) && !is_pow2_b && (f_in != pred_b);
    always @(posedge clk) begin
        if (rst) begin
            first_bad_E <= {N{1'b0}};
            first_bad_valid <= 1'b0;
        end else if (mismatch_now && !first_bad_valid) begin
            first_bad_E <= E;
            first_bad_valid <= 1'b1;
        end
    end
endmodule
`default_nettype wire
