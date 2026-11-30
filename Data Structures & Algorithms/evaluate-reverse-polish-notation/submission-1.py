class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        hashs = {"*", "-", "+", "/"}

        for tok in tokens:
            if tok not in hashs:
                stack.append(int(tok))
            else:
                num2 = stack.pop()
                num1 = stack.pop()
                if tok == "+":
                    num3 = num1 + num2
                    stack.append(num3)
                elif tok == "-":
                    num3 = num1 - num2
                    stack.append(num3)
                elif tok == "*":
                    num3 = num1 * num2
                    stack.append(num3)
                elif tok == "/":
                    num3 = int(num1 / num2)
                    stack.append(num3)
        return stack.pop()