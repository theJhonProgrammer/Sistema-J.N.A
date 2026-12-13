// csa4x4.v — M3b opcao A: 4 operandos x 4 bits = 16 entradas, 65535 passos.
// a,b,c,d 4b cada, soma max 60 (6b). Rotulo [4][2][2][4] do caso concreto.
// ripple ((a+b)+c)+d; csa: CSA(a,b,c)->s1,c1; CSA(s1,c1<<1,d)->s2,c2;
// final s2+(c2<<1). INT exclui SUM.
`default_nettype none
module col_ripple4 (
    input wire [3:0] a, input wire [3:0] b,
    input wire [3:0] c, input wire [3:0] d,
    output wire [5:0] SUM,
    output wire [4:0] t1, output wire [5:0] t2
);
    assign t1 = {1'b0,a} + {1'b0,b};
    assign t2 = {1'b0,t1} + {2'b0,c};
    assign SUM = t2 + {2'b0,d};
endmodule
module col_csa4 (
    input wire [3:0] a, input wire [3:0] b,
    input wire [3:0] c, input wire [3:0] d,
    output wire [5:0] SUM,
    output wire [3:0] s1, output wire [3:0] c1,
    output wire [4:0] s2, output wire [4:0] c2
);
    assign s1 = a ^ b ^ c;
    assign c1 = (a & b) | (a & c) | (b & c);
    wire [4:0] c1s = {c1,1'b0};
    wire [4:0] s1x = {1'b0,s1};
    wire [4:0] dx  = {1'b0,d};
    assign s2 = s1x ^ c1s ^ dx;
    assign c2 = (s1x & c1s) | (s1x & dx) | (c1s & dx);
    assign SUM = {1'b0,s2} + {c2,1'b0};
endmodule
`default_nettype wire
