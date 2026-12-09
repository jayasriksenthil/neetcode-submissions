import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
       
        op={
            "+":operator.add,
            "-":operator.sub,
            "*":operator.mul,
            "/":operator.truediv
        }
        stack=[]
        for token in tokens:
            if token in op:
                second=stack.pop()
                first=stack.pop()

                result=int(op[token](first,second))
                stack.append(result)
            else:
                stack.append(int(token))
        return stack[0]

            