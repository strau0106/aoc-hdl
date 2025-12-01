module dial (
  input logic clock,
  input logic reset,
  input logic direction,
  input logic[31:0] turn,
  output logic[31:0] amount_zeros
  );
  
  logic[31:0] dial_counter, dial_counter_d;
  logic[31:0] amount_zeros_d;


always_comb begin
  amount_zeros_d = amount_zeros;
  if (dial_counter == 0)
    amount_zeros_d = amount_zeros + 1;

  
  case (direction)
    1: begin
      dial_counter_d = dial_counter + turn;
    end
    0: begin
      if (turn > dial_counter) begin
        dial_counter_d = dial_counter + 100 - turn % 100;
      end else begin
        dial_counter_d = dial_counter - turn;
      end
    end
  endcase
  
  dial_counter_d = dial_counter_d % 100;
end

always_ff @(posedge clock) begin 
  if (reset) begin
    dial_counter <= 50;
    amount_zeros <= 0;
  end else begin
    dial_counter <= dial_counter_d;
    amount_zeros <= amount_zeros_d;
  end
  $display(dial_counter, amount_zeros);
end
endmodule
