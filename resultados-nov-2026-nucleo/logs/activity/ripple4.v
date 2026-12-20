// ripple4.v — Missao 3. Somador ripple de 4 bits, estrutural, portas explicitas.
// Nos primarios: S[3:0] + Cout (5 nos).
// Nos internos contados: por full-adder, x1=a^b, a1=a&b, a2=x1&cin (3 x 4 = 12 nos).
// S = x1^cin (xor2) e Cout = a1|a2 (or1) sao os proprios nos primarios.
// INT[11:0] = {x1_3,a1_3,a2_3, x1_2,a1_2,a2_2, x1_1,a1_1,a2_1, x1_0,a1_0,a2_0}
`default_nettype none
module fa (
    input  wire a, b, cin,
    output wire s, cout,
    output wire x1, a1, a2
);
    assign x1 = a ^ b;
    assign a1 = a & b;
    assign s = x1 ^ cin;
    assign a2 = x1 & cin;
    assign cout = a1 | a2;
endmodule

module ripple4 (
    input  wire [3:0] A,
    input  wire [3:0] B,
    input  wire Cin,
    output wire [3:0] S,
    output wire Cout,
    output wire [11:0] INT,
    output wire [2:0] CARRY
);
    wire c1, c2, c3;
    wire x1_0, a1_0, a2_0, x1_1, a1_1, a2_1, x1_2, a1_2, a2_2, x1_3, a1_3, a2_3;
    fa fa0 (.a(A[0]), .b(B[0]), .cin(Cin), .s(S[0]), .cout(c1), .x1(x1_0), .a1(a1_0), .a2(a2_0));
    fa fa1 (.a(A[1]), .b(B[1]), .cin(c1),  .s(S[1]), .cout(c2), .x1(x1_1), .a1(a1_1), .a2(a2_1));
    fa fa2 (.a(A[2]), .b(B[2]), .cin(c2),  .s(S[2]), .cout(c3), .x1(x1_2), .a1(a1_2), .a2(a2_2));
    fa fa3 (.a(A[3]), .b(B[3]), .cin(c3),  .s(S[3]), .cout(Cout), .x1(x1_3), .a1(a1_3), .a2(a2_3));
    assign INT = {x1_3, a1_3, a2_3, x1_2, a1_2, a2_2, x1_1, a1_1, a2_1, x1_0, a1_0, a2_0};
    assign CARRY = {c3, c2, c1};
endmodule
`default_nettype wire
