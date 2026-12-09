module credit_counter #(parameter CAP=8,W=$clog2(CAP+1))(input logic clk,reset,send,returned,output logic ready,output logic [W-1:0] credits);
assign ready=credits!=0;
always_ff @(posedge clk)begin
 if(reset)credits<=CAP;
 else case({send&&ready,returned})
 2'b10:credits<=credits-1'b1;
 2'b01:if(credits<CAP)credits<=credits+1'b1;
 default:credits<=credits;
 endcase
end
endmodule
