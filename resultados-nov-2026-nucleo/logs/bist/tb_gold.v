// tb_gold.v — Correcao B. Compilar com -DFAULT=<n>, um caso por vez.
// iverilog -DFAULT=1 -o gold_f1.vvp tb_gold.v bist_gold.v golden_direct.v ../monitor/affine_monitor.v
// vvp gold_f1.vvp
`timescale 1ns/1ps
`ifndef FAULT
 `define FAULT 0
`endif
module tb_gold;
    reg clk = 0;
    reg rst = 1;
    wire [7:0] E;
    wire f_in, bad, b_learned, gold_bad, done, first_gold_valid;
    wire [7:0] a_learned, first_gold_E;
    bist_gold #(.N(8), .FAULT(`FAULT)) dut (
        .clk(clk), .rst(rst), .E(E), .f_in(f_in), .bad(bad),
        .b_learned(b_learned), .a_learned(a_learned), .gold_bad(gold_bad),
        .done(done), .first_gold_E(first_gold_E), .first_gold_valid(first_gold_valid)
    );
    always #5 clk = ~clk;
    initial begin
        $display("GOLD FAULT=%0d", `FAULT);
        repeat (2) @(posedge clk);
        #1 rst = 0;
        wait (done == 1);
        repeat (2) @(posedge clk);
        #1;
        $display("RESULT GOLD FAULT=%0d done=%b learned_b=%b learned_a=%h monitor_bad=%b gold_bad=%b first_gold_valid=%b first_gold_E=%0d gold_detected=%b",
                 `FAULT, done, b_learned, a_learned, bad, gold_bad, first_gold_valid, first_gold_E, gold_bad);
        $finish;
    end
endmodule
