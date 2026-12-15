// jna_empacotador.v — Fase 2, peca 3: JCTM [5|1|4] + CRC-8/MAXIM + COBS
// em hardware combinacional. Mesma fronteira da peca 4 da Fase 1
// (software): leitura de 10 bits vira frame COBS de ate 4 bytes,
// delimitador 0x00 e do chamador. Sem registradores: entra leitura,
// sai frame no mesmo ciclo — o Uno so entrega os campos e transmite.
//
// Saida: frame[31:0] com o primeiro byte em [31:24], frame_len = 2..4
// bytes validos. Payload antes do COBS: [pack0][pack1][crc].
module jna_empacotador (
    input  wire [4:0] sensor,
    input  wire       status,
    input  wire [3:0] valor,
    output reg  [31:0] frame,
    output reg  [2:0]  frame_len
);
    wire [9:0] bits = {sensor, status, valor};
    wire [7:0] pack0 = bits[9:2];
    wire [7:0] pack1 = {bits[1:0], 6'b0};

    // CRC-8/MAXIM (0x31 refletido = 0x8C), combinacional sobre 2 bytes
    function [7:0] crc8_maxim;
        input [15:0] dados;
        integer i, b;
        reg [7:0] crc;
        begin
            crc = 8'd0;
            for (i = 1; i >= 0; i = i - 1) begin
                crc = crc ^ dados[i*8 +: 8];
                for (b = 0; b < 8; b = b + 1)
                    crc = crc[0] ? ((crc >> 1) ^ 8'h8C) : (crc >> 1);
            end
            crc8_maxim = crc;
        end
    endfunction

    wire [7:0] crc = crc8_maxim({pack0, pack1});
    wire [7:0] p0 = pack0, p1 = pack1, p2 = crc;

    // COBS de 3 bytes: casos pelo padrao de zeros do payload.
    // codigo = distancia ate o proximo zero (ou fim + 1).
    always @* begin
        if (p0 != 0 && p1 != 0 && p2 != 0) begin
            frame = {8'd4, p0, p1, p2};       frame_len = 3'd4;
        end else if (p0 == 0 && p1 != 0 && p2 != 0) begin
            frame = {8'd1, 8'd3, p1, p2};    frame_len = 3'd4;
        end else if (p0 != 0 && p1 == 0 && p2 != 0) begin
            frame = {8'd2, p0, 8'd2, p2};    frame_len = 3'd4;
        end else if (p0 != 0 && p1 != 0 && p2 == 0) begin
            frame = {8'd3, p0, p1, 8'd1};    frame_len = 3'd4;
        end else if (p0 == 0 && p1 == 0 && p2 != 0) begin
            frame = {8'd1, 8'd1, 8'd2, p2};  frame_len = 3'd4;
        end else if (p0 == 0 && p1 != 0 && p2 == 0) begin
            frame = {8'd1, 8'd2, p1, 8'd1};  frame_len = 3'd4;
        end else if (p0 != 0 && p1 == 0 && p2 == 0) begin
            frame = {8'd2, p0, 8'd1, 8'd1};  frame_len = 3'd4;
        end else begin
            frame = {8'd1, 8'd1, 8'd1, 8'd1}; frame_len = 3'd4;
        end
    end
endmodule
