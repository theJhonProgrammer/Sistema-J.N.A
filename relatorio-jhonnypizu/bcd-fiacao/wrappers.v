module wrap3_A(input clk, input [3:0] c,d,u, output reg [9:0] n);
 reg [3:0] cr,dr,ur; wire [9:0] w;
 bcd3_A core(cr,dr,ur,w);
 always @(posedge clk) begin cr<=c; dr<=d; ur<=u; n<=w; end
endmodule
module wrap4_A(input clk, input [3:0] m,c,d,u, output reg [13:0] n);
 reg [3:0] mr,cr,dr,ur; wire [13:0] w;
 bcd4_A core(mr,cr,dr,ur,w);
 always @(posedge clk) begin mr<=m; cr<=c; dr<=d; ur<=u; n<=w; end
endmodule
module wrap3_B(input clk, input [3:0] c,d,u, output reg [9:0] n);
 reg [3:0] cr,dr,ur; wire [9:0] w;
 bcd3_B core(cr,dr,ur,w);
 always @(posedge clk) begin cr<=c; dr<=d; ur<=u; n<=w; end
endmodule
module wrap4_B(input clk, input [3:0] m,c,d,u, output reg [13:0] n);
 reg [3:0] mr,cr,dr,ur; wire [13:0] w;
 bcd4_B core(mr,cr,dr,ur,w);
 always @(posedge clk) begin mr<=m; cr<=c; dr<=d; ur<=u; n<=w; end
endmodule
module wrap3_C(input clk, input [3:0] c,d,u, output reg [9:0] n);
 reg [3:0] cr,dr,ur; wire [9:0] w;
 bcd3_C core(cr,dr,ur,w);
 always @(posedge clk) begin cr<=c; dr<=d; ur<=u; n<=w; end
endmodule
module wrap4_C(input clk, input [3:0] m,c,d,u, output reg [13:0] n);
 reg [3:0] mr,cr,dr,ur; wire [13:0] w;
 bcd4_C core(mr,cr,dr,ur,w);
 always @(posedge clk) begin mr<=m; cr<=c; dr<=d; ur<=u; n<=w; end
endmodule
module wrap3_D(input clk, input [3:0] c,d,u, output reg [9:0] n);
 reg [3:0] cr,dr,ur; wire [9:0] w;
 bcd3_D core(cr,dr,ur,w);
 always @(posedge clk) begin cr<=c; dr<=d; ur<=u; n<=w; end
endmodule
module wrap4_D(input clk, input [3:0] m,c,d,u, output reg [13:0] n);
 reg [3:0] mr,cr,dr,ur; wire [13:0] w;
 bcd4_D core(mr,cr,dr,ur,w);
 always @(posedge clk) begin mr<=m; cr<=c; dr<=d; ur<=u; n<=w; end
endmodule
module wrap3_E(input clk, input [3:0] c,d,u, output reg [9:0] n);
 reg [3:0] cr,dr,ur; wire [9:0] w;
 bcd3_E core(cr,dr,ur,w);
 always @(posedge clk) begin cr<=c; dr<=d; ur<=u; n<=w; end
endmodule
module wrap4_E(input clk, input [3:0] m,c,d,u, output reg [13:0] n);
 reg [3:0] mr,cr,dr,ur; wire [13:0] w;
 bcd4_E core(mr,cr,dr,ur,w);
 always @(posedge clk) begin mr<=m; cr<=c; dr<=d; ur<=u; n<=w; end
endmodule
