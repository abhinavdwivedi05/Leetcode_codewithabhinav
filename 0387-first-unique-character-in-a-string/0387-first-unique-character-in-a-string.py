class Solution:
    def firstUniqChar(self, s: str) -> int:
        mp={}
        arr=[]
        for i in s:
            mp[i]=mp.get(i,0)+1
        for key, value in mp.items():
            if value==1:
                arr.append(key)
        
        if len(arr)==0:
            return -1
        else:
            count=0
            for i in s:
                if i==arr[0]:
                    return count
                count+=1