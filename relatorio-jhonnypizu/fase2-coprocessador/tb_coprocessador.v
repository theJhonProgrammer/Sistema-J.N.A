// tb_coprocessador.v — bancada: escreve valor, inicia, espera pronto,
// le os 5 pares BCD e compara com o decimal esperado.
`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, we = 0;
    reg [3:0] addr = 0;
    reg [7:0] data_in = 0;
    wire [7:0] data_out;
    integer falhas = 0, testes = 0, i;
    reg [31:0] casos [0:11];

    jna_coprocessador dut(.clk(clk), .rst(rst), .addr(addr),
                          .data_in(data_in), .we(we), .data_out(data_out));
    always #5 clk = ~clk;

    task escreve(input [3:0] a, input [7:0] d);
        begin
            @(negedge clk); addr = a; data_in = d; we = 1;
            @(negedge clk); we = 0;
        end
    endtask

    task converte_e_confere(input [31:0] v);
        reg [39:0] bcd_lido;
        reg [31:0] reconstruido;
        integer d, ciclos;
        begin
            testes = testes + 1;
            escreve(0, v[7:0]);  escreve(1, v[15:8]);
            escreve(2, v[23:16]); escreve(3, v[31:24]);
            escreve(4, 8'd1);
            ciclos = 0;
            addr = 4;
            while (!data_out[1] && ciclos < 100) begin
                @(posedge clk); #1; ciclos = ciclos + 1;
            end
            if (!data_out[1]) begin
                falhas = falhas + 1;
                $display("FALHA timeout valor=%0d", v);
            end else begin
                for (d = 0; d < 5; d = d + 1) begin
                    addr = 5 + d; #1;
                    bcd_lido[39 - d*8 -: 8] = data_out;
                end
                reconstruido = 0;
                for (d = 9; d >= 0; d = d - 1)
                    reconstruido = reconstruido * 10 + bcd_lido[d*4 +: 4];
                if (reconstruido !== v) begin
                    falhas = falhas + 1;
                    $display("FALHA valor=%0d reconstruido=%0d bcd=%h",
                             v, reconstruido, bcd_lido);
                end
            end
        end
    endtask

    initial begin
        casos[0]=0; casos[1]=1; casos[2]=9; casos[3]=10; casos[4]=99;
        casos[5]=100; casos[6]=65535; casos[7]=123456789;
        casos[8]=987654321; casos[9]=1000000000; casos[10]=4294967295;
        casos[11]=2147483648;
        @(negedge clk); rst = 0;
        for (i = 0; i < 12; i = i + 1) converte_e_confere(casos[i]);
        // amostra deterministica
        for (i = 0; i < 200; i = i + 1)
            converte_e_confere($random);
        $display("%0d conversoes, %0d falhas", testes, falhas);
        if (falhas == 0) $display("OK");
        $finish;
    end
endmodule
