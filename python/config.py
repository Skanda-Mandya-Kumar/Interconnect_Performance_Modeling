from dataclasses import dataclass
@dataclass(frozen=True)
class Config:
    width_bits:int=128
    frequency_ghz:float=1
    propagation_ns:int=5
    credits:int=16
    buffer_entries:int=16
    ordering:str="per_id"
    arbitration:str="fifo"
    def __post_init__(self):
        if self.width_bits<=0 or self.width_bits%8 or self.frequency_ghz<=0 or self.propagation_ns<0 or min(self.credits,self.buffer_entries)<1 or self.ordering not in ("strict","per_id","relaxed") or self.arbitration not in ("fifo","priority","deadline"):raise ValueError("invalid config")
    @property
    def bytes_per_ns(self):return self.width_bits*self.frequency_ghz/8
