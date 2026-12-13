// dd_seq.v — M2: double dabble SEQUENCIAL (o baseline que faltava).
// 1 bit/ciclo: add3 em cada digito >=5, shift esquerda trazendo proximo bit.
// W ciclos. Estado: BCD NDIG*4 + sr W + cnt + done.
`default_nettype none
module dd_seq #(
    parameter W = 32,
    parameter NDIG = 10
) (
    input  wire clk,
    input  wire rst,
    input  wire start,
    input  wire [W-1:0] N,
    output reg done,
    output reg [NDIG*4-1:0] BCD
);
    localparam CW = $clog2(W+1);
    reg [W-1:0] sr;
    reg [CW-1:0] cnt;
    reg busy;
    function [3:0] add3(input [3:0] d);
        begin add3 = (d >= 4'd5) ? (d + 4'd3) : d; end
    endfunction
    wire [NDIG*4-1:0] bcd_a3;
    genvar g;
    generate
        for (g = 0; g < NDIG; g = g + 1) begin : dig
            assign bcd_a3[g*4+3 -: 4] = add3(BCD[g*4+3 -: 4]);
        end
    endgenerate
    wire [NDIG*4-1:0] bcd_next = {bcd_a3[NDIG*4-2:0], sr[W-1]};
    always @(posedge clk) begin
        if (rst) begin
            sr <= {W{1'b0}}; cnt <= {CW{1'b0}}; busy <= 1'b0;
            done <= 1'b0; BCD <= {(NDIG*4){1'b0}};
        end else if (start && !busy) begin
            sr <= N; cnt <= {CW{1'b0}}; busy <= 1'b1;
            done <= 1'b0; BCD <= {(NDIG*4){1'b0}};
        end else if (busy) begin
            BCD <= bcd_next;
            sr <= {sr[W-2:0], 1'b0};
            if (cnt == W-1) begin
                busy <= 1'b0; done <= 1'b1;
            end
            cnt <= cnt + 1'b1;
        end
    end
endmodule
// dd_comb_bcdonly: double dabble combinacional expondo SO BCD (sem INT),
// para baseline justo vs sequencial/hibrido (INT exposto infla LUTs).
module dd_comb_bcdonly #(
    parameter W = 32,
    parameter NDIG = 10
) (
    input  wire [W-1:0] N,
    output wire [NDIG*4-1:0] BCD
);
    function [3:0] add3(input [3:0] d);
        begin add3 = (d >= 4'd5) ? (d + 4'd3) : d; end
    endfunction
    wire [NDIG*4-1:0] st [0:W];
    wire [NDIG*4-1:0] st_a3 [0:W-1];
    assign st[0] = {(NDIG*4){1'b0}};
    genvar s, d;
    generate
        for (s = 0; s < W; s = s + 1) begin : stage
            for (d = 0; d < NDIG; d = d + 1) begin : digit
                assign st_a3[s][d*4+3 -: 4] = add3(st[s][d*4+3 -: 4]);
            end
            assign st[s+1] = {st_a3[s][NDIG*4-2:0], N[W-1-s]};
        end
    endgenerate
    assign BCD = st[W];
endmodule
`default_nettype wire
