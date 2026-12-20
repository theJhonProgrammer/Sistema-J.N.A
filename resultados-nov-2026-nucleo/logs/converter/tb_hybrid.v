// tb_hybrid.v — Missao 12. Testbench do conversor hibrido.
// Parametros via -P: W, K, DIV, NDIG. Reconstrói o valor a partir dos
// digitos BCD e compara com a entrada. Icarus 12.0/vvp.
`timescale 1ns/1ps
`default_nettype none
module tb_hybrid;
    parameter W = 16;
    parameter K = 3;
    parameter DIV = 1000;
    parameter NDIG = 5;

    reg clk = 0, rst = 0, start = 0;
    reg [W-1:0] N;
    wire done;
    wire [NDIG*4-1:0] digits;

    hybrid_conv #(.W(W), .K(K), .DIV(DIV), .NDIG(NDIG)) dut (
        .clk(clk), .rst(rst), .start(start), .N(N),
        .done(done), .digits(digits));

    always #5 clk = ~clk;

    reg [W-1:0] vals [0:9];
    integer i, p, errors, total, timeout;
    reg [63:0] mult, recon;

    initial begin
        if (W == 16) begin
            vals[0]=0; vals[1]=1; vals[2]=9; vals[3]=10; vals[4]=99;
            vals[5]=100; vals[6]=999; vals[7]=1000; vals[8]=12345; vals[9]=65535;
        end else begin
            vals[0]=0; vals[1]=1; vals[2]=999; vals[3]=1000; vals[4]=123456789;
            vals[5]=32'hFFFFFFFF; vals[6]=1000000000; vals[7]=987654321;
            vals[8]=100000000; vals[9]=2147483647;
        end
        errors = 0; total = 0;
        rst = 1; #20; rst = 0; #10;
        for (i = 0; i < 10; i = i + 1) begin
            N = vals[i];
            @(posedge clk); start = 1;
            @(posedge clk); start = 0;
            timeout = 0;
            while (!done && timeout < 100000) begin
                @(posedge clk); timeout = timeout + 1;
            end
            if (!done) begin
                $display("FAIL N=%0d timeout", vals[i]); errors = errors + 1;
            end else begin
                mult = 1; recon = 0;
                for (p = 0; p < NDIG; p = p + 1) begin
                    recon = recon + digits[p*4 +: 4] * mult;
                    mult = mult * 10;
                end
                total = total + 1;
                if (recon !== {32'b0, vals[i]} && recon !== vals[i])
                    begin $display("FAIL N=%0d recon=%0d digits=%h", vals[i], recon, digits); errors = errors + 1; end
                else
                    $display("PASS N=%0d recon=%0d", vals[i], recon);
            end
            #10;
        end
        $display("RESULT total=%0d errors=%0d", total, errors);
        $finish;
    end
endmodule
`default_nettype wire
