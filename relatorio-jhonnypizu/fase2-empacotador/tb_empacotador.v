// tb_empacotador.v — bancada exaustiva: 1024 leituras [5|1|4].
// Decodifica o COBS na bancada, confere campos e CRC de forma
// independente do circuito (mesma especificacao, outro codigo).
`timescale 1ns/1ps
module tb;
    reg [4:0] sensor;
    reg status;
    reg [3:0] valor;
    wire [31:0] frame;
    wire [2:0] frame_len;
    integer falhas = 0, s, st, v, i;

    jna_empacotador dut(.sensor(sensor), .status(status), .valor(valor),
                        .frame(frame), .frame_len(frame_len));

    function [7:0] crc_ref;
        input [15:0] dados;
        integer i, b;
        reg [7:0] crc;
        begin
            crc = 0;
            for (i = 1; i >= 0; i = i - 1) begin
                crc = crc ^ dados[i*8 +: 8];
                for (b = 0; b < 8; b = b + 1)
                    crc = crc[0] ? ((crc >> 1) ^ 8'h8C) : (crc >> 1);
            end
            crc_ref = crc;
        end
    endfunction

    task confere;
        reg [7:0] f [0:3];
        reg [7:0] payload [0:2];
        integer leitura, escrita, codigo, j;
        reg [9:0] bits;
        begin
            #1;
            if (frame_len !== 3'd4) falhas = falhas + 1;
            for (i = 0; i < 4; i = i + 1) begin
                f[i] = frame[31 - i*8 -: 8];
                if (f[i] == 0) falhas = falhas + 1; // COBS: sem zero
            end
            leitura = 0; escrita = 0;
            while (leitura < 4) begin
                codigo = f[leitura]; leitura = leitura + 1;
                for (j = 1; j < codigo; j = j + 1) begin
                    payload[escrita] = f[leitura];
                    escrita = escrita + 1; leitura = leitura + 1;
                end
                if (codigo < 255 && leitura < 4) begin
                    payload[escrita] = 0; escrita = escrita + 1;
                end
            end
            if (escrita !== 3) falhas = falhas + 1;
            bits = {payload[0], payload[1][7:6]};
            if (bits !== {sensor, status, valor}) falhas = falhas + 1;
            if (crc_ref({payload[0], payload[1]}) !== payload[2])
                falhas = falhas + 1;
        end
    endtask

    initial begin
        for (s = 0; s < 32; s = s + 1)
        for (st = 0; st < 2; st = st + 1)
        for (v = 0; v < 16; v = v + 1) begin
            sensor = s; status = st; valor = v;
            confere;
        end
        $display("1024 leituras [5|1|4]: %0d falhas", falhas);
        if (falhas == 0) $display("EXAUSTIVO OK");
        $finish;
    end
endmodule
