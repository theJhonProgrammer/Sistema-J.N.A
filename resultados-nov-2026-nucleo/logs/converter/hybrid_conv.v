// hybrid_conv.v — Missao 12. Conversor hibrido binario -> BCD.
// Extrai blocos de K digitos decimais por divisao sequencial por DIV=10^K
// (divisor restoring, 1 bit/ciclo) e converte cada bloco (< DIV) em K
// digitos BCD por double dabble pequeno (combinacional, reutiliza
// double_dabble.v da Missao 4).
// Parametros: W (bits de entrada), K (digitos por bloco), DIV=10^K,
// NDIG (digitos decimais de 2^W-1). NB = ceil(NDIG/K) blocos.
// Yosys 0.33, synth_ice40. ulimit -v 1048576. Um circuito por vez.
`default_nettype none
module hybrid_conv #(
    parameter W = 16,
    parameter K = 3,
    parameter DIV = 1000,
    parameter NDIG = 5
) (
    input  wire clk,
    input  wire rst,
    input  wire start,
    input  wire [W-1:0] N,
    output reg done,
    output reg [NDIG*4-1:0] digits
);
    localparam NB = (NDIG + K - 1) / K;
    localparam BW = $clog2(DIV);        // bits p/ um bloco < DIV
    localparam RW = $clog2(2*DIV);      // resto parcial < 2*DIV
    localparam BCW = $clog2(W+1);       // contador de bits

    localparam S_IDLE = 2'd0, S_DIV = 2'd1, S_FIN = 2'd2, S_DONE = 2'd3;
    reg [1:0] state;
    reg [W-1:0] val, quo;
    reg [RW-1:0] rem;
    reg [BCW-1:0] bitcnt;
    reg [31:0] blk_idx;
    reg [BW-1:0] blocks [0:NB-1];

    // Passo do divisor restoring (combinacional, usa estado atual).
    wire [RW-1:0] rem_shift = {rem[RW-2:0], val[bitcnt]};
    wire qbit = (rem_shift >= DIV);
    wire [RW-1:0] rem_final = qbit ? (rem_shift - DIV) : rem_shift;
    wire [W-1:0] quo_new = {quo[W-1:1], qbit};  // valido quando bitcnt==0

    // Um double dabble pequeno por bloco (combinacional).
    wire [K*4-1:0] blk_bcd [0:NB-1];
    wire [(BW-1)*K*4-1:0] blk_int [0:NB-1];
    genvar g;
    generate
        for (g = 0; g < NB; g = g + 1) begin : blkdd
            double_dabble #(.W(BW), .NDIG(K)) dd (
                .N(blocks[g]), .BCD(blk_bcd[g]), .INT(blk_int[g]));
        end
    endgenerate

    // Empacota os digitos: digito p vem do bloco p/K, posicao p%K.
    integer p;
    reg [NDIG*4-1:0] digits_comb;
    always @* begin
        digits_comb = {(NDIG*4){1'b0}};
        for (p = 0; p < NDIG; p = p + 1)
            digits_comb[p*4 +: 4] = blk_bcd[p / K][(p % K)*4 +: 4];
    end

    // Limpa blocos no inicio de cada conversao: blocos nao extraidos
    // (numero com menos blocos que NB) devem valer 0, nao lixo/X.
    integer c;
    always @(posedge clk) begin
        if (rst) begin
            state <= S_IDLE; done <= 1'b0; digits <= {(NDIG*4){1'b0}};
            val <= {W{1'b0}}; quo <= {W{1'b0}}; rem <= {RW{1'b0}};
            bitcnt <= {BCW{1'b0}}; blk_idx <= 0;
            for (c = 0; c < NB; c = c + 1) blocks[c] <= {BW{1'b0}};
        end else case (state)
            S_IDLE: begin
                done <= 1'b0;
                if (start) begin
                    val <= N; quo <= {W{1'b0}}; rem <= {RW{1'b0}};
                    bitcnt <= W-1; blk_idx <= 0; state <= S_DIV;
                    for (c = 0; c < NB; c = c + 1) blocks[c] <= {BW{1'b0}};
                end
            end
            S_DIV: begin
                rem <= rem_final;
                quo[bitcnt] <= qbit;
                if (bitcnt == 0) begin
                    blocks[blk_idx] <= rem_final[BW-1:0];
                    if (quo_new == {W{1'b0}}) begin
                        state <= S_FIN;
                    end else begin
                        val <= quo_new;
                        quo <= {W{1'b0}}; rem <= {RW{1'b0}};
                        bitcnt <= W-1;
                        blk_idx <= blk_idx + 1;
                        state <= S_DIV;
                    end
                end else begin
                    bitcnt <= bitcnt - 1;
                end
            end
            S_FIN: begin
                digits <= digits_comb;
                done <= 1'b1;
                state <= S_DONE;
            end
            S_DONE: begin
                if (start) begin
                    done <= 1'b0;
                    val <= N; quo <= {W{1'b0}}; rem <= {RW{1'b0}};
                    bitcnt <= W-1; blk_idx <= 0; state <= S_DIV;
                    for (c = 0; c < NB; c = c + 1) blocks[c] <= {BW{1'b0}};
                end
            end
            default: state <= S_IDLE;
        endcase
    end
endmodule
`default_nettype wire
