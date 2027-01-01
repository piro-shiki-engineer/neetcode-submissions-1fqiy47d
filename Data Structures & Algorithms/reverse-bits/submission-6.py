class Solution:
    """
    Task: Reverse the input given the 32 bits singed integer

    To think this problem, I want to see some examples.

    Example 1. n = 43261596, binary = 00000010100101000001111010011100
    00000010100101000001111010011100

    (1) check if the i-th bit is 1 without other bits shift 
    (2) set the bit as (32 - i) th 


    """
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(32):
            bit = (n >> i) & 1 # get the i-th bit and check the bit is 1 or 0
            res = res | (bit << (31 - i)) # set the bit to reversed position like 32 - i th
        
        return res