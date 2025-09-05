# Toy-Compiler
A toy compiler in python that lexes, parse , build AST and evaluate expressions 

#lexer.py (Tokeniser)
- take the Mathematical expression as input including only (+,-,/,*,%,parenthesis)
- separate the operators and operator in the form of sring in a list

#parser.py (Abstract Syntax tree)\
- Create the class to create the nodes of AST and parser to built the AST
- Take the tokens from the lexer as input
- peek() --> Allows to access the tokens
- eat() --> increase the position of the tokens
- Create a binary tree of tokens according to the precedence
- parse_expression() --> Handles the +,- operator
- parse_term() --> Handles the *,/,% operator
- parse_factor --> Handles the null values , parenthesis precedence and invalid operators

#Evaluator.py
- Take the Abstract Syntax tree from the parser.py as input
- It' a traversal in the AST
- Evalute the Mathematical expression and return the result of the expression

#main.py
- import lexer,parser,evaluator
- print the Abstract Sytnax Tree(AST)
- Call all the function and print the result of expression

I build this to try understand How the compiler actually works under the hoods.
Instead of the calculator, It goes through the same stages as real compiler.
lexer -> parser -> AST -> Evaluator

#Features 
- Lexing numbers,operators and identifiers
- parsing with operator precedence (+,-,*,/,%)
- AST printing
- Evaluator for expression

#How to download
git clone https://github.com/yourusername/Toy-Compiler.git
cd Toy-compiler
python main.py

#Example of running main.py :-
['12', '+', '3', '/]

AST Structure:
+
 12
 /
  3
  4
Result : 12.75

Tech Stack :
- Python
- Pure Recursion 
- Binary Tree

Future Plans reagrding he project :-
- Add variable assignment (x = 5)
- Add Functions (max())
- Add Error handling for invalid input
- Build a Simple REPL

This project taught me recursion, Binary tree (Abstract Syntax tree) to built and traverse in the tree and how the parsing works.
It's my first step to understanding how the compiler really works as a project real compiler










