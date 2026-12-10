module asm8_register_file(
 input logic clk,reset,
 input logic [1:0] read_a,read_b,write_addr,
 input logic [7:0] write_data,
 input logic write_enable,
 output logic [7:0] data_a,data_b
);
 logic [7:0] regs[0:3];
 integer i;
 always_ff @(posedge clk) begin
  if(reset) for(i=0;i<4;i=i+1) regs[i]<=8'd0;
  else if(write_enable) regs[write_addr]<=write_data;
 end
 assign data_a=regs[read_a];
 assign data_b=regs[read_b];
endmodule
