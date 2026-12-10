module asm8_alu(
 input logic [7:0] a,b,
 input logic [2:0] op,
 output logic [7:0] y,
 output logic z,n,c
);
 logic [8:0] tmp;
 always_comb begin
  tmp=9'd0; y=8'd0; c=1'b0;
  case(op)
   3'd0: begin tmp={1'b0,a}+{1'b0,b}; y=tmp[7:0]; c=tmp[8]; end
   3'd1: begin tmp={1'b0,a}-{1'b0,b}; y=tmp[7:0]; c=(a>=b); end
   3'd2: y=a&b;
   3'd3: y=a|b;
   3'd4: y=a^b;
   3'd5: begin y=a<<1; c=a[7]; end
   3'd6: begin y=a>>1; c=a[0]; end
   3'd7: y=~a;
  endcase
  z=(y==0); n=y[7];
 end
endmodule
