// bist_gold.v — Correcao B. Mesmo CUT/contador de bist.v, mais golden_direct.
// Mantem o monitor (para diagnostico diferencial) e acrescenta gold_bad.
// FAULT: 0=controle, 1=a3 stuck-at-0, 2=a5 removida, 3=AND inserido,
//        4/5=XNOR (4 e 5 sao o mesmo CUT; aqui o golden e' sempre direto, b+a).
`default_nettype none
module bist_gold #(
    parameter N = 8,
    parameter FAULT = 0
) (
    input  wire clk,
    input  wire rst,
    output reg  [N-1:0] E,
    output wire f_in,
    output wire bad,
    output wire b_learned,
    output wire [N-1:0] a_learned,
    output wire gold_bad,
    output reg  done,
    output reg  [N-1:0] first_gold_E,
    output reg  first_gold_valid
);
    wire [N-1:0] a_raw = E;
    reg  [N-1:0] a_cut;
    reg  f_cut;
    always @* begin
        case (FAULT)
            1: a_cut = {a_raw[7:4], 1'b0, a_raw[2:0]};
            2: a_cut = {a_raw[7:6], 1'b0, a_raw[4:0]};
            default: a_cut = a_raw;
        endcase
        if (FAULT == 3)
            f_cut = (^a_raw) ^ (a_raw[0] & a_raw[1]);
        else if (FAULT == 4 || FAULT == 5)
            f_cut = ~^a_raw;
        else
            f_cut = ^a_cut;
    end
    assign f_in = f_cut;

    affine_monitor #(.N(N)) mon (
        .clk(clk), .rst(rst), .E(E), .f_in(f_in),
        .b(b_learned), .a(a_learned), .bad(bad)
    );
    golden_direct #(.N(N)) gd (
        .clk(clk), .rst(rst), .E(E), .f_in(f_in), .gold_bad(gold_bad)
    );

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

    // primeiro E em que o golden direto rejeita (f_in != f_exp, pre-borda)
    wire [N-1:0] a_star_c = {N{1'b1}};
    wire f_exp = 1'b0 ^ (^(a_star_c & E));
    wire mismatch_gold = !rst && !done && (f_in != f_exp);
    always @(posedge clk) begin
        if (rst) begin
            first_gold_E <= {N{1'b0}};
            first_gold_valid <= 1'b0;
        end else if (mismatch_gold && !first_gold_valid) begin
            first_gold_E <= E;
            first_gold_valid <= 1'b1;
        end
    end
endmodule
`default_nettype wire
