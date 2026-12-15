// tb_autoteste.v — bancada: os 4 blocos, veredito esperado de cada um.
`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, inicia = 0;
    reg [1:0] sel = 0;
    wire ocupado, pronto, bad, b;
    wire [9:0] a;
    integer falhas = 0;

    jna_autoteste #(.N(10)) dut(.clk(clk), .rst(rst), .inicia(inicia),
        .sel(sel), .ocupado(ocupado), .pronto(pronto),
        .bad(bad), .b(b), .a(a));
    always #5 clk = ~clk;

    task testa(input [1:0] s, input esperado_bad, input [255:0] nome);
        integer ciclos;
        begin
            sel = s;
            @(negedge clk); inicia = 1;
            @(negedge clk); inicia = 0;
            ciclos = 0;
            while (!pronto && ciclos < 3000) begin
                @(posedge clk); #1; ciclos = ciclos + 1;
            end
            $display("%0s: bad=%b (esperado %b) b=%b a=%b ciclos=%0d",
                     nome, bad, esperado_bad, b, a, ciclos);
            if (!pronto || bad !== esperado_bad) falhas = falhas + 1;
        end
    endtask

    initial begin
        @(negedge clk); rst = 0;
        testa(0, 1'b0, "paridade10");
        testa(1, 1'b0, "xnor10");
        testa(2, 1'b1, "and_xor");
        testa(3, 1'b1, "maioria3");
        $display("falhas=%0d", falhas);
        if (falhas == 0) $display("OK");
        $finish;
    end
endmodule
