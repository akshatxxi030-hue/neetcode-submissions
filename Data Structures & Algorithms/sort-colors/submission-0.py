class Solution:
    def sortColors(self, arr: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
       

        def partition(arr,l,r):
            pivot=arr[l]
            i=l+1
            j=r

            while True:
                while i<=j and arr[i]<=pivot:
                    i=i+1

                while i<=j and arr[j]>pivot:
                    j=j-1

                if i<j:
                    arr[i],arr[j]=arr[j],arr[i]

                else:
                    break

            arr[l],arr[j]=arr[j],arr[l]

            return j

        def sort(l,r):
            if l<r:
                p=partition(arr,l,r)

                sort(l,p-1)
                sort(p+1,r)

        sort(0,len(arr)-1)