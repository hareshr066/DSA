class Solution:
    def interpret(self, command: str) -> str:
        # stack=deque()
        # res=""
        # for c in command :
        #     if stack and stack[-1]=='(' and c==')':
        #         stack.pop()
        #         res+='o'
        #     if stack and stack[-1]== 'l' and c==')':
        #         stack.pop()
        #         stack.pop()
        #         stack.pop()
        #         res+='al'
        #     if c=='G':
        #         res+='G'
        #     stack.append(c)
        # return res
        command = command.replace("()","o")
        command = command.replace("(al)","al")
        return command 
        