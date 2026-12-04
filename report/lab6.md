# Lab 6

### If Statement Design
When trying to declare a signle variable inside an if statement without a block, you could do one of three things. Option One is to add an implicit block, but that means the variable exists only in that block and is utterly useless. Option Two is to declare it in the scope just outside the if statement, but this can lead to a lot of confusion. Scyode, following the designs of C-family languages and Lox, goes with Option Three, which is to bar this practice outright, producing an error. In the case of a dangling else, Scyode, again following Lox, chooses to attach it to the nearest if.

### For Statement Design
Copy of parsing code:
```
def for_statement(self):
    self.consume(TokenType.LEFT_PAREN, "Expect '(' after 'for'")

    if self.match(TokenType.SEMICOLON):
        initializer = None
    elif self.match(TokenType.VAR):
        initializer = self.var_declaration()
    else:
        initializer = self.expression_statement()

    condition = None
    if not self.check(TokenType.SEMICOLON):
            condition = self.expression()
    self.consume(TokenType.SEMICOLON, "Expect ';' after loop condition")

    increment = None
    if not self.check(TokenType.RIGHT_PAREN):
        increment = self.expression()
    self.consume(TokenType.RIGHT_PAREN, "Expect ')' after for clauses")
    body = self.statement()

    if increment is not None:
        body = Stmt.Block([body, Stmt.Expression(increment)])

    if condition is None: condition = Expr.Literal(True)
    body = Stmt.While(condition, body)

    if initializer is not None:
        body = Stmt.Block([initializer, body])

    return body
```
To implement the for statements in Scyode, we use a process called desugaring. Desugaring is a process where we let the user write something in a more writable format, but we translate and interpret that code with processes Scyode already knows how to handle. In this case, we are translating a for loop into a while loop and reusing the while loop execution. 

### Setup/ Run Instructions
There are no required dependancies to run Scyode (other than Python). Once you have downloaded the source code and are in your parent directory, you can access the interactive shell using ```python src/scyode.py``` or run a .vv file using ```python src/scyode [file_path]```. The files to run the tests documented below are in the lab5 folder under the test folder and can be run using ```python src/scyode test/lab6/[test_file]```.

### Test Cases

1. if.vv

    This test demonstrates a functioning if statement system.

    Input: 
    ```
    if (true) {
    print "yay!";
    }
    if (false) {
        print "yay again!";
    } else {
        print "aw...";
    }
    ```

    Expected Output:
    ```
    yay!
    aw...
    ```

    Actual Output:
    ```
    yay!
    aw...
    ```

    Matches Expected: ✔

2. while.vv

    This test demonstrates a functioning while statement system.

    Input:
    ```
    var i = 0;
    while (i < 10) {
        print i;
        i = i + 1;
    }
    ```

    Expected Output:
    ```
    0
    1
    2
    3
    4
    5
    6
    7
    8
    9
    ```

    Actual Output:
    ```
    0
    1
    2
    3
    4
    5
    6
    7
    8
    9
    ```

    Matches Expected: ✔

3. ifvar.vv

    This test demonstrates the generation of an error when trying to declare a variable in a one-line if statement.

    Input: ```if (a) var a = 4;```

    Expected Output: ```[line 1] Error at 'var': Expect expression```

    Actual Output: ```[line 1] Error at 'var': Expect expression```

    Matches Expected: ✔

4. danglingelse.vv

    This test demonstrates how a dangling else is tacked on to the nearest if.

    Input: ```if (true) if (false) print 1; else print 2;```

    Expected Output: ```if (true) if (false) print 1; else print 2;```

    Actual Output: ```if (true) if (false) print 1; else print 2;```

    Matches Expected: ✔

5. noparen.vv

    This test demonstrates how sytax errors are reported when incorrectly utilizing parentheses in if, while, and for statements.

    Input: 
    ```
    if true print 1;
    while true) print 2;
    for (var i = 0; print 3;
    ```

    Expected Output:
    ```
    [line 1] Error at 'true': Expect '(' after 'if'
    [line 2] Error at 'true': Expect '(' after 'while'
    [line 3] Error at 'print': Expect expression
    ```

    Actual Output:
    ```
    [line 1] Error at 'true': Expect '(' after 'if'
    [line 2] Error at 'true': Expect '(' after 'while'
    [line 3] Error at 'print': Expect expression
    ```

    Matches Expected: ✔

6. for.vv

    This test demonstrates a functioning for statement system.

    Input:
    ```
    var a = 0;
    var temp;

    for (var b = 1; a < 10000; b = temp + b) {
    print a;
    temp = a;
    a = b;
    }
    ```

    Expected Output:
    ```
    0
    1
    1
    2
    3
    5
    8
    13
    21
    34
    55
    89
    144
    233
    377
    610
    987
    1597
    2584
    4181
    6765
    ```

    Actual Output:
    ```
    0
    1
    1
    2
    3
    5
    8
    13
    21
    34
    55
    89
    144
    233
    377
    610
    987
    1597
    2584
    4181
    6765
    ```

    Matches Expected: ✔

7. logops.vv

    This test demonstrates a functioning system of locical operators, namely 'and' and 'or'.

    Input: ```if (true or true and false) print true; else print false;```

    Expected Output: ```True```

    Actual Output: ```True```

    Matches Expected: ✔