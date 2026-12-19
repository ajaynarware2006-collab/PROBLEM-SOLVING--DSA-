def isPrefixString(s, words):
        x=""
        for i in words:
            if i in s:
                x += i
            else:
                break

        if x == s:
            return True
        return False
    
    
print(isPrefixString("iloveleetcode",["i","love","leetcode","apples"]))
print(isPrefixString("iloveleetcode",["apples","i","love","leetcode"]))