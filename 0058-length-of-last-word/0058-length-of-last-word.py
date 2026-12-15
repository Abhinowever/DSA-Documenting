class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        lists = s.split(" ")
        # print(lists)
        last = 0
        i = 0
        while i < len(s):
            curr = ''
            while i<len(s) and s[i] in set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ") :
                curr += s[i]
                i += 1
            i+= 1
            if len(curr) > 0 :
                last = len(curr)
        return last
