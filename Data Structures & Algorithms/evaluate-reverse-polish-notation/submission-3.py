class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # on num, push
        # on operator pop twice, apply transformation and push
        operators = ["+", "-", "*", "/"]
        stack = []
        for char in tokens:
            if char in operators:
                # pop twice, apply transformation and push
                b = stack.pop()
                a = stack.pop()

                if char == '+':
                    stack.append(a+b)
                elif char == '-':
                    stack.append(a-b)
                elif char == '*':
                    stack.append(a*b)
                elif char == '/':
                    result = a/b
                    if result < 0:
                        result = math.ceil(result)
                    elif result > 0:
                        result = math.floor(result)
                    stack.append(int(result))
            else:
                stack.append(int(char))

        return stack[0]