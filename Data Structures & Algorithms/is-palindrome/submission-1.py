class Solution:
    def isPalindrome(self, s: str) -> bool:
        stack = []
        stack2 = []
        stack3 = []
        string = str(s)


        cleaned = ""

        for char in string:
            if char.isalnum():
                cleaned += char.lower()

        cleaned = cleaned.replace(" ","")        
            



        for s in cleaned:
            stack.append(s)
            stack3.append(s)

     

        for s in cleaned:
            stack2.append(stack.pop())

        for s in cleaned:
            if stack2.pop() == stack3.pop():
                continue
            else:
                return False

        return True                
            


            

        