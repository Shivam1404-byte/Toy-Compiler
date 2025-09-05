from lexer import lexer
from parser import Parser
from Evaluator import evaluate

def printAST(node,indent=0):
    if node is None:
        return
    print(" " * indent + str(node.value))
    if node.left:
        printAST(node.left,indent+1)
    if node.right:
        printAST(node.right,indent+1)

if __name__ == "__main__":
    tokens = lexer("12+3/4")
    print(tokens)
    parser = Parser(tokens)
    ast = parser.parse()
    print("\nAST Structure:")
    printAST(ast)
    print(f"Result : {evaluate(ast)}")