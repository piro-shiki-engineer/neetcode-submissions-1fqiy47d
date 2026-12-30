class Solution:
    """
    Get the total number of '1' each [0, n]

    1回目の回答進捗について
    nを定義してみて、各バイナリ値を書き出し規則性がありそうなことを確認はできていた
    また、小さい値の結果をより大きいに再利用できることまでは辿り着いていた

    解説動画を見て思ったのは
    桁数を定義した上で左を0埋めしていたのが難しい
    """
    def countBits(self, n: int) -> List[int]:
        res = [0] * (n + 1)
        offset = 1
        for i in range(1, n+1):
            if 2 * offset == i: # これだと2の倍数、2の累乗であるかを判定したい
                offset = i
            res[i] = 1 + res[i - offset]


        return res