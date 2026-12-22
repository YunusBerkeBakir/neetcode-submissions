class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        result_list = []
        for i in range(len(arr)-1):
            max = 0
            for j in range(i+1,len(arr)):
                if arr[j] > max:
                    max = arr[j]
            result_list.append(max)
        result_list.append(-1)
        return result_list


        