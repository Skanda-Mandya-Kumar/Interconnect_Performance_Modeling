module round_robin #(parameter N=4, W=(N<=1?1:$clog2(N)))(input logic clk,reset,accept,input logic [N-1:0] request,output logic [N-1:0] grant);
logic [W-1:0] cursor;integer idx;logic found;
always_comb begin
 grant='0;found=0;idx=0;
 for(int i=0;i<N;i++)begin
 idx=(int'(cursor)+i)%N;
 if(request[idx]&&!found)begin grant[idx]=1;found=1;end
 end
end
always_ff @(posedge clk)begin
 if(reset)cursor<=0;
 else if(accept)for(int i=0;i<N;i++)if(grant[i])cursor<=(i+1)%N;
end
endmodule
