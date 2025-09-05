from lexer import lexer

class ASTNode:
    def __init__(self,value,left=None,right=None):
        self.left = left
        self.right = right
        self.value = value

    def __repr__(self):
        return f"{self.value} {self.left} {self.right}"

class Parser:
    def __init__(self,tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None
    
    def eat(self):
        token = self.peek()
        self.pos += 1
        return token
    
    def parse(self):
        return self.parse_expression()

    def parse_expression(self):
        node = self.parse_term()

        while self.peek() in ('+','-'):
            op = self.eat()
            right = self.parse_term()
            node = ASTNode(op,node,right)
        return node
    
    def parse_term(self):
        node = self.parse_factor()

        while self.peek() in ('/','*','%'):
            op = self.eat()
            right = self.parse_factor()
            node = ASTNode(op,node,right)
        return node
    
    def parse_factor(self):
        token = self.eat()
        if token is None:
            raise Exception("Unexpected end input")

        if token.isdigit():
            return ASTNode(token)
        elif token.isalpha():
            return ASTNode(token)
        elif token == '(':
            node = self.parse_expression()
            if self.peek() != ')':
                raise Exception("Expecting closing paranthesis")
            self.eat()
            return node
        else:
            raise Exception(f"Unexpected Token : {token}")
        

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
