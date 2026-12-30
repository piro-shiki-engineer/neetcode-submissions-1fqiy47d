class Solution:
    """
    Get the binary representatioin value such that input number "n" are reversed.

    How do we reverse the binary representation value

    unsgined given interger n: 21

    21 = 2 ** 4 + 2 ** 2 + 2 ** 0
    00000000000000000000000000010101
    21 & 1 = 11111111111111111111111111101010

    以下は動画を見てメモったところ

    Bit演算
    & 1(logic and 1)  演算する方法
    0 & 1 -> 0
    1 && 1 -> 1

    logic or 1
    0 || 1 -> 1
    1 || 1 -> 1

    Bit shift left opperation
    example: 01 << 1 ------> 10

    今回の問題を解く際には以下をしっていると解けるらしい
    1. bit shift
    2. logic and
    3. logic or
    """
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(32):
            bit = (n >> i) & 1 # i桁目のbit値を取得
            res = res | (bit << (31 - i)) # i桁目のbitが1の場合は、31 - i桁目を変更、それ以外のbit情報もまたは保持
        
        return res