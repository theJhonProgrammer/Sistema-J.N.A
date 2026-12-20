// double_dabble.v — Missao 4/5/6. Binario -> BCD (double dabble), combinacional.
// W bits de entrada -> NDIG digitos decimais (4 bits cada).
// NDIG por W: 8->3, 12->4, 16->5 (passar como parametro).
// Estrutural por estagios: st[0]=0; a cada estagio s, soma 3 nos digitos >=5
// e desloca 1 bit, trazendo N[W-1-s]. st[W] = BCD.
// INT expoe os estagios intermediarios st[1..W-1] (nos internos p/ Missao 6).
// Yosys 0.33, synth_ice40. ulimit -v 1048576. Um circuito por vez.
`default_nettype none
module double_dabble #(
    parameter W = 8,
    parameter NDIG = 3
) (
    input  wire [W-1:0] N,
    output wire [NDIG*4-1:0] BCD,
    output wire [(W-1)*NDIG*4-1:0] INT
);
    function [3:0] add3(input [3:0] d);
        begin
            add3 = (d >= 4'd5) ? (d + 4'd3) : d;
        end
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
        for (s = 1; s < W; s = s + 1) begin : expose
            assign INT[(s-1)*NDIG*4 +: NDIG*4] = st[s];
        end
    endgenerate

    assign BCD = st[W];
endmodule
`default_nettype wire
