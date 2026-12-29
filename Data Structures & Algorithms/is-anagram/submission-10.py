class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)==len(t):
            s_check=sorted(s)
            t_check=sorted(t)
            count=0

            for i in range(len(s)):
                if ord(s_check[i])-ord(t_check[i])==0:
                    count+=1
            
            if count==len(s):
                return True

        return False

        

