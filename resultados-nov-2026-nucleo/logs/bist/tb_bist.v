// tb_bist.v — Missao 2. Compilar com -DFAULT=<n> -DGOLDEN_MODE=<0|1>, um caso por vez.
// iverilog -DFAULT=1 -DGOLDEN_MODE=1 -o bist_f1.vvp tb_bist.v bist.v ../monitor/affine_monitor.v
// vvp bist_f1.vvp
`timescale 1ns/1ps
`ifndef FAULT
 `define FAULT 0
`endif
`ifndef GOLDEN_MODE
 `define GOLDEN_MODE 1
`endif
module tb_bist;
    reg clk = 0;
    reg rst = 1;
    wire [7:0] E;
    wire f_in, bad, b_learned, done, golden_mismatch, detected, first_bad_valid;
    wire [7:0] a_learned, first_bad_E;
    bist #(.N(8), .FAULT(`FAULT), .GOLDEN_MODE(`GOLDEN_MODE)) dut (
        .clk(clk), .rst(rst), .E(E), .f_in(f_in), .bad(bad),
        .b_learned(b_learned), .a_learned(a_learned), .done(done),
        .golden_mismatch(golden_mismatch), .detected(detected),
        .first_bad_E(first_bad_E), .first_bad_valid(first_bad_valid)
    );
    always #5 clk = ~clk;
    // traco: primeiros ciclos e qualquer ciclo com bad=1 (amostrado na borda de descida, E estavel)
    always @(negedge clk) begin
        if (!rst && !done && (E < 8 || bad))
            $display("TRACE E=%0d f=%b b=%b a=%h bad=%b", E, f_in, b_learned, a_learned, bad);
    end
    initial begin
        $display("CASE FAULT=%0d GOLDEN_MODE=%0d (0=so a_j, 1=b+a_j)", `FAULT, `GOLDEN_MODE);
        repeat (2) @(posedge clk);
        #1 rst = 0;
        wait (done == 1);
        repeat (2) @(posedge clk);
        #1;
        $display("RESULT FAULT=%0d GOLDEN_MODE=%0d done=%b learned_b=%b learned_a=%h golden_b=0 golden_a=ff bad=%b first_bad_valid=%b first_bad_E=%0d golden_mismatch=%b detected=%b",
                 `FAULT, `GOLDEN_MODE, done, b_learned, a_learned, bad, first_bad_valid, first_bad_E, golden_mismatch, detected);
        $finish;
    end
endmodule
