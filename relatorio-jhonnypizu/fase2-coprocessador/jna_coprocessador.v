// jna_coprocessador.v — Fase 2, peca 1: periferico de display decimal.
// Double dabble sequencial de 32 bits (binario -> 10 digitos BCD),
// o mesmo que no ledger mediu 94 LUTs/80 FF/32 ciclos isolado.
// Aqui ele ganha interface de barramento simples para o Uno escrever
// o valor e ler os digitos, sem gastar ciclos da CPU na conversao.
//
// Mapa de registradores (addr 4 bits, data 8 bits):
//   escrita 0..3 : valor binario, byte menos significativo primeiro
//   escrita 4    : bit0 = 1 inicia a conversao (32 ciclos)
//   leitura 4    : bit0 = ocupado, bit1 = pronto
//   leitura 5..9 : pares de digitos BCD, [7:4]=digito alto do par
//                  addr5 = digitos 9,8 ... addr9 = digitos 1,0
// Fronteira: somente sem sinal, largura fixa de 10 digitos.
module jna_coprocessador (
    input  wire       clk,
    input  wire       rst,
    input  wire [3:0] addr,
    input  wire [7:0] data_in,
    input  wire       we,
    output reg  [7:0] data_out
);
    reg [31:0] valor;
    reg [39:0] bcd;       // 10 digitos x 4 bits
    reg [31:0] bin;
    reg [5:0]  passos;
    reg        ocupado;
    reg        pronto;

    // add-3 em cada digito >= 5, antes do deslocamento
    function [39:0] add3;
        input [39:0] b;
        integer i;
        begin
            for (i = 0; i < 10; i = i + 1)
                add3[i*4 +: 4] = (b[i*4 +: 4] >= 4'd5)
                                 ? (b[i*4 +: 4] + 4'd3) : b[i*4 +: 4];
        end
    endfunction

    always @(posedge clk) begin
        if (rst) begin
            valor <= 32'd0; bcd <= 40'd0; bin <= 32'd0;
            passos <= 6'd0; ocupado <= 1'b0; pronto <= 1'b0;
        end else if (ocupado) begin
            {bcd, bin} <= {add3(bcd), bin} << 1;
            passos <= passos + 6'd1;
            if (passos == 6'd31) begin
                ocupado <= 1'b0;
                pronto  <= 1'b1;
            end
        end else if (we) begin
            case (addr)
                4'd0: valor[7:0]   <= data_in;
                4'd1: valor[15:8]  <= data_in;
                4'd2: valor[23:16] <= data_in;
                4'd3: valor[31:24] <= data_in;
                4'd4: if (data_in[0]) begin
                          bin     <= valor;
                          bcd     <= 40'd0;
                          passos  <= 6'd0;
                          ocupado <= 1'b1;
                          pronto  <= 1'b0;
                      end
                default: ;
            endcase
        end
    end

    always @* begin
        case (addr)
            4'd4: data_out = {6'b0, pronto, ocupado};
            4'd5: data_out = bcd[39:32];
            4'd6: data_out = bcd[31:24];
            4'd7: data_out = bcd[23:16];
            4'd8: data_out = bcd[15:8];
            4'd9: data_out = bcd[7:0];
            default: data_out = 8'd0;
        endcase
    end
endmodule
