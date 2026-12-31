class Solution:
    """
    Task: Return the array which the elements means how many bits are requried to express the number from 0 to n
    To make this problem thinkable, I want to confirm the binary representations of each number.
    Example 1. n = 5
    n  binary total offset
    0  0000   0     0
    1  0001   1     0
    2  0010   1     2
    3  0011   2     2
    4  0100   1     4
    5  0101   2     4
    6  0110   2     4
    7  0111   3     4
    8  1000   1     8


    I think there are the patterns.
    """
    def countBits(self, n: int) -> List[int]:
        output = [0] * (n + 1)
        offset = 1
        for i in range(1, n + 1):
            if i == (2 * offset):
                offset = i
            output[i] = 1 + output[i - offset]

        return output