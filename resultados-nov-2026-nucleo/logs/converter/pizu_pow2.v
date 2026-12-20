// pizu_pow2.v — Missao 4. Conversor PIZU generalizado para base B = 2^K.
// Direto: N -> digitos, LSB primeiro. digit = N & (2^K-1); N >>= K.
// Inverso: digitos (MSB primeiro) -> valor. R = (R<<K) | digit.
// W = largura de N; NDIG = ceil(W/K); W2 = NDIG*K (N estendido com zeros).
// pizu_direct: registrador de deslocamento; 1 digito por ciclo, NDIG ciclos.
// pizu_inverse: 1 digito por ciclo, NDIG ciclos.
// Yosys 0.33, synth_ice40. ulimit -v 1048576. Um circuito por vez.
`default_nettype none

module pizu_direct #(
    parameter K = 4,
    parameter W = 8
) (
    input  wire clk,
    input  wire rst,
    input  wire load,
    input  wire [W-1:0] N,
    output reg [K-1:0] digit,
    output reg done
);
    localparam NDIG = (W + K - 1) / K;
    localparam W2 = NDIG * K;
    localparam CW = (NDIG > 1) ? $clog2(NDIG + 1) : 1;
    reg [W2-1:0] sr;
    reg [CW-1:0] cnt;
    always @(posedge clk) begin
        if (rst) begin
            sr <= {W2{1'b0}};
            cnt <= {CW{1'b0}};
            digit <= {K{1'b0}};
            done <= 1'b0;
        end else if (load) begin
            sr <= {{(W2-W){1'b0}}, N};
            cnt <= {CW{1'b0}};
            digit <= {K{1'b0}};
            done <= 1'b0;
        end else if (!done) begin
            digit <= sr[K-1:0];
            sr <= sr >> K;
            if (cnt == NDIG-1)
                done <= 1'b1;
            cnt <= cnt + 1'b1;
        end
    end
endmodule

module pizu_inverse #(
    parameter K = 4,
    parameter W = 8
) (
    input  wire clk,
    input  wire rst,
    input  wire load,
    input  wire [K-1:0] digit,
    output reg [W-1:0] R,
    output reg done
);
    localparam NDIG = (W + K - 1) / K;
    localparam W2 = NDIG * K;
    localparam CW = (NDIG > 1) ? $clog2(NDIG + 1) : 1;
    reg [W2-1:0] acc;
    reg [CW-1:0] cnt;
    wire [W2-1:0] next_acc = (acc << K) | {{(W2-K){1'b0}}, digit};
    always @(posedge clk) begin
        if (rst) begin
            acc <= {W2{1'b0}};
            cnt <= {CW{1'b0}};
            R <= {W{1'b0}};
            done <= 1'b0;
        end else if (load) begin
            acc <= {W2{1'b0}};
            cnt <= {CW{1'b0}};
            R <= {W{1'b0}};
            done <= 1'b0;
        end else if (!done) begin
            acc <= next_acc;
            if (cnt == NDIG-1) begin
                done <= 1'b1;
                R <= next_acc[W-1:0];
            end
            cnt <= cnt + 1'b1;
        end
    end
endmodule
// pizu_comb: versao combinacional — digitos sao fatias de N estendido com zeros.
// Pura fiacao: agrupamento de k bits, zero aritmetica. Sintese deve dar 0 LUTs.
module pizu_comb #(
    parameter K = 4,
    parameter W = 8
) (
    input  wire [W-1:0] N,
    output wire [(((W + K - 1) / K) * K)-1:0] DIG
);
    localparam NDIG = (W + K - 1) / K;
    localparam W2 = NDIG * K;
    assign DIG = {{(W2-W){1'b0}}, N};
endmodule
`default_nettype wire
