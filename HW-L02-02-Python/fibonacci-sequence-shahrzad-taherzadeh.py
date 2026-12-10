inputNumber = int(input("please write your number: "))
fibonacciFirstNumber = 0
fibonacciSecondNumber = 1

for i in range(inputNumber):
    print(fibonacciFirstNumber, end=" ")
    fibonacciFirstNumber, fibonacciSecondNumber = fibonacciSecondNumber, fibonacciFirstNumber + fibonacciSecondNumber
