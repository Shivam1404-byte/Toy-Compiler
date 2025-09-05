from parser import ASTNode

def evaluate(node,env=0):
        if env is None:
            env = {}
        
        if node.left == None and node.right == None:
              if node.value.isdigit():
                return int(node.value)
              else:
                  return env.get(node.value,0)
        
        left_val = evaluate(node.left,env)
        right_val = evaluate(node.right,env)

        if node.value == '+':
            return left_val+right_val
        elif node.value == '-':
            return left_val - right_val
        elif node.value == '*':
            return left_val * right_val
        elif node.value == '/':
            return left_val / right_val
        elif node.value == '%':
            return left_val % right_val
        else:
            raise Exception(f"Unknown Operator : {node.value}")
