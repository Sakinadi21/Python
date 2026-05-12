#String & Numeric values can operate together with * 
#repetiton
A,B=2,3
Txt="@"
print(2*Txt*3)

#String & String can operate with +
C,D="2",3
Txt="@"
print((C+Txt)*D)

#Numeric vaalues can operate with all arithmetic operators
A,B=2,3
C=4
print(A+B*C)

#Arithmetic expression with integer and float will result in float
A,B=10,5.0
C=A*B
print(C)

#Result of division operator with two integers will be float
A,B=1,2
D=A/B
print(D)

#Integer division with float and int will give int displayed as float
A,B=1.5,3
C=A//B
print(C,A/B)

