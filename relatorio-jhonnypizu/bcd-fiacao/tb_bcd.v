`timescale 1ns/1ps
module tb;
  reg [3:0] m,c,d,u; integer n, erros;
  wire [9:0] n3a,n3b,n3c,n3d,n3e; wire [13:0] n4a,n4b,n4c,n4d,n4e;
  bcd3_A a3(c,d,u,n3a); bcd3_B b3(c,d,u,n3b); bcd3_C c3(c,d,u,n3c);
  bcd3_D d3(c,d,u,n3d); bcd3_E e3(c,d,u,n3e);
  bcd4_A a4(m,c,d,u,n4a); bcd4_B b4(m,c,d,u,n4b); bcd4_C c4(m,c,d,u,n4c);
  bcd4_D d4(m,c,d,u,n4d); bcd4_E e4(m,c,d,u,n4e);
  initial begin
    erros=0;
    for (n=0;n<10000;n=n+1) begin
      m=n/1000; c=(n/100)%10; d=(n/10)%10; u=n%10; #1;
      if (n4a!==n[13:0]||n4b!==n[13:0]||n4c!==n[13:0]||n4d!==n[13:0]||n4e!==n[13:0]) erros=erros+1;
      if (n<1000 && (n3a!==n[9:0]||n3b!==n[9:0]||n3c!==n[9:0]||n3d!==n[9:0]||n3e!==n[9:0])) erros=erros+1;
    end
    $display("exaustivo 0000-9999 + 000-999: erros=%0d", erros);
    $finish;
  end
endmodule
