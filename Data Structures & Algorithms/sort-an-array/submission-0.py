class Solution:
    def sortArray(self, arr: List[int]) -> List[int]:
        if len(arr) <=1:
            return arr

        mid=len(arr)//2
        left=self.sortArray(arr[:mid])
        right=self.sortArray(arr[mid:])

        return self.merge(left,right)

    def merge(self,left,right):
        i=j=0
        res=[]

        while i <len(left) and j < len(right):
            if left[i]<=right[j]:
                res.append(left[i])
                i=i+1
            else:
                res.append(right[j])
                j=j+1

        res.extend(left[i:])
        res.extend(right[j:])

        return res
