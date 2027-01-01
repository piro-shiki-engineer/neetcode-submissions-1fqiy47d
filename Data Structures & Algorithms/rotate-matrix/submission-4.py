class Solution:
    """
    Task: Return the matrix rotate it by 90 degree
    (0, 0) -> (2, 0)
    (0, 1) -> (1, 2)
    (0, 2) -> (2, 2)
    (1, 0) -> (0, 1)
    (1, 1) -> (1, 1)
    (1, 2) -> (2, 1)
    (2, 0) -> (0, 0)
    (2, 1) -> (1, 0)
    (2, 2) -> (2, 0)

    一番外側の層からまずは90度回転させる At first, rotate 90 degree outermost layer
    How we rotate the outermost layer ?

    Next, rotating the one inner layer is just the subproblem. 

    """
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        l, r = 0, n - 1

        while l < r:
            t, b = l, r
            for i in range(r - l):
                # save the top left
                topLeft = matrix[t][l + i]

                # move bottom left into top left
                matrix[t][l + i] = matrix[b - i][l]

                # move bottom right into bottom left
                matrix[b - i][l] = matrix[b][r - i]

                # move top right into bottom right
                matrix[b][r - i] = matrix[t + i][r]

                # move top left into top right
                matrix[t + i][r] = topLeft
            
            # change the target layer to more inner
            l += 1
            r -= 1


class Solution:
    """
    Task: Return the matrix rotate it by 90 degree
    (0, 0) -> (2, 0)
    (0, 1) -> (1, 2)
    (0, 2) -> (2, 2)
    (1, 0) -> (0, 1)
    (1, 1) -> (1, 1)
    (1, 2) -> (2, 1)
    (2, 0) -> (0, 0)
    (2, 1) -> (1, 0)
    (2, 2) -> (2, 0)

    一番外側の層からまずは90度回転させる At first, rotate 90 degree outermost layer
    How we rotate the outermost layer ?

    Next, rotating the one inner layer is just the subproblem. 

    """
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        l, r = 0, n - 1

        while l < r:
            for i in range(r - l):
                t, b = l, r
                # save the top left
                topLeft = matrix[t][l + i]

                # move bottom left into top left
                matrix[t][l + i] = matrix[b - i][l]

                # move bottom right into bottom left
                matrix[b - i][l] = matrix[b][r - i]

                # move top right into bottom right
                matrix[b][r - i] = matrix[t + i][r]

                # move top left into top right
                matrix[t + i][r] = topLeft
            
            # change the target layer to more inner
            l += 1
            r -= 1


        
        