// BCD -> binario, 5 variantes, 3 e 4 digitos. Combinacional.
module bcd3_A(input [3:0] c,d,u, output [9:0] n); assign n = c*100 + d*10 + u; endmodule
module bcd4_A(input [3:0] m,c,d,u, output [13:0] n); assign n = m*1000 + c*100 + d*10 + u; endmodule
module bcd3_B(input [3:0] c,d,u, output [9:0] n);
  assign n = ((c<<6)+(c<<5)+(c<<2)) + ((d<<3)+(d<<1)) + u; endmodule
module bcd4_B(input [3:0] m,c,d,u, output [13:0] n);
  assign n = ((m<<10)-(m<<4)-(m<<3)) + ((c<<6)+(c<<5)+(c<<2)) + ((d<<3)+(d<<1)) + u; endmodule
module bcd3_C(input [3:0] c,d,u, output [9:0] n); assign n = ((c*10)+d)*10+u; endmodule
module bcd4_C(input [3:0] m,c,d,u, output [13:0] n); assign n = (((m*10)+c)*10+d)*10+u; endmodule
module bcd3_D(input [3:0] c,d,u, output [9:0] n);
  wire [8:0] s = (c<<2) + ((d<<3)+(d<<1)) + u;            // 4c+10d+u
  wire [4:0] alta = ((c<<1)+c) + (s>>5);                  // 3c+(s>>5)
  assign n = {alta, s[4:0]}; endmodule
module bcd4_D(input [3:0] m,c,d,u, output [13:0] n);
  wire [8:0] s = (m<<3) + (c<<2) + ((d<<3)+(d<<1)) + u;   // 8m+4c+10d+u
  wire [8:0] alta = ((m<<5)-m) + ((c<<1)+c) + (s>>5);     // 31m+3c+(s>>5)
  assign n = {alta, s[4:0]}; endmodule
// E: double dabble invertido (shift right, -3 se digito>=8), desenrolado
module bcd3_E(input [3:0] c,d,u, output [9:0] n);
  reg [11:0] b; reg [9:0] o; integer i;
  always @* begin
    b = {c,d,u}; o = 0;
    for (i=0;i<10;i=i+1) begin
      o[i] = b[0]; b = b>>1;
      if (b[3:0]>=8)  b[3:0]  = b[3:0]-3;
      if (b[7:4]>=8)  b[7:4]  = b[7:4]-3;
      if (b[11:8]>=8) b[11:8] = b[11:8]-3;
    end
  end
  assign n = o; endmodule
module bcd4_E(input [3:0] m,c,d,u, output [13:0] n);
  reg [15:0] b; reg [13:0] o; integer i;
  always @* begin
    b = {m,c,d,u}; o = 0;
    for (i=0;i<14;i=i+1) begin
      o[i] = b[0]; b = b>>1;
      if (b[3:0]>=8)   b[3:0]   = b[3:0]-3;
      if (b[7:4]>=8)   b[7:4]   = b[7:4]-3;
      if (b[11:8]>=8)  b[11:8]  = b[11:8]-3;
      if (b[15:12]>=8) b[15:12] = b[15:12]-3;
    end
  end
  assign n = o; endmodule
