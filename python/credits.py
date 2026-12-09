class Credits:
    def __init__(self,capacity):
        if capacity<1:raise ValueError("capacity")
        self.capacity=capacity;self.available=capacity
    def acquire(self,n=1):
        if n<1:raise ValueError("credits")
        if n>self.available:return False
        self.available-=n;return True
    def release(self,n=1):
        if n<1 or self.available+n>self.capacity:raise ValueError("credit overflow")
        self.available+=n
