class RoundRobin:
    def __init__(self,weights):
        if not weights or any(w<1 for w in weights):raise ValueError("weights")
        self.slots=[i for i,w in enumerate(weights) for _ in range(w)];self.cursor=0
    def select(self,ready):
        for _ in self.slots:
            i=self.slots[self.cursor];self.cursor=(self.cursor+1)%len(self.slots)
            if i in ready:return i
        return None
