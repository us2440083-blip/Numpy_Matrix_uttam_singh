import numpy as nm

def matrix(a,b):
    l1=[]
    for i in range(0,a):
        l2=[]
        for j in range(0,b):
            num=int(input("enter the element:"))
            l2.append(num)
        l1.append(l2)
    mat=nm.array(l1)
    return mat

def add_matrix(mat1,mat2):
    if mat1.shape == mat2.shape :
        return mat1+mat2
    return "number of rows and coloums of fisrt matrix is not equal to matrix second."

def diff_matrix(mat1,mat2):
    if mat1.shape == mat2.shape :
        return mat1-mat2
    return "number of rows and coloums of fisrt matrix is not equal to matrix second."

def multiply_matrix(mat1,mat2):
    if mat1.shape[1] == mat2.shape[0]:
        row=mat1.shape[0]
        col=mat2.shape[1]
        comman=mat1.shape[1]
        result=nm.zeros((row,col),dtype=int)
        for i in range(0,row):
            for j in range(0,col):
                for k in range(0,comman):
                    result[i][j]+=mat1[i][k]*mat2[k][j]
        return result
    return "matrix multiply not satified.."
    

def constant_malti_matrix(mat1,n):
    return n*mat1

def transpose(mat1,row,col):
    result=nm.zeros((col,row),dtype=int)
    for  i in range(row):
        for j in range(col):
            result[j][i]=mat1[i][j]
    return result

def determinant(mat1):
    return nm.linalg.det(mat1)

def inverse(mat1):
    try:
        return nm.linalg.inv(mat1)
    except:
        return "determinant of matrix is zero, hence inverse cannot possible"



    
while True:
    print("\n✨ Welcome to the NumPy Matrix Calculator ✨")

    print("""
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
           ✦ MATRIX OPERATIONS ✦
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    [1] ➜ Addition
    [2] ➜ Subtraction
    [3] ➜ Multiplication
    [4] ➜ Scalar Multiplication
    [5] ➜ Transpose
    [6] ➜ Determinant
    [7] ➜ Inverse
    [0] ➜ Exit

    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    """)


    choice =input("  ✧ Select an operation: ")

    if choice.isdigit():
       choice = int(choice)
    else:
        print("Please enter a valid choice.")
        continue

    if choice==0:
        break

    elif choice == 1:
        rows1=int(input("enter no. rows in frist matrix: "))
        cols1=int(input("enter no. coloums in frist matrix: "))
        matrix1=matrix(rows1,cols1)
        rows2=int(input("enter no. rows in second matrix: "))
        cols2=int(input("enter no. coloums in second matrix: "))
        matrix2=matrix(rows2,cols2)
        print("Addition of both matrix:")
        print(matrix1)
        print("+",matrix2)
        print(add_matrix(matrix1,matrix2))

    elif choice == 2:
        rows1=int(input("enter no. rows in frist matrix: "))
        cols1=int(input("enter no. coloums in frist matrix: "))
        matrix1=matrix(rows1,cols1)
        rows2=int(input("enter no. rows in second matrix: "))
        cols2=int(input("enter no. coloums in second matrix: "))
        matrix2=matrix(rows2,cols2)
        print("substraction is:")
        print("matrix 1:",matrix1)
        print("matrix 2:",matrix2)
        print("result:",diff_matrix(matrix1,matrix2))

    elif choice == 3:
        rows1=int(input("enter no. rows in frist matrix: "))
        cols1=int(input("enter no. coloums in frist matrix: "))
        rows2=int(input("enter no. rows in second matrix: "))
        cols2=int(input("enter no. coloums in second matrix: "))
        if cols1==rows2:
            matrix1=matrix(rows1,cols1)
            matrix2=matrix(rows2,cols2)
            print("Matrix multiply:")
            print("matrix 1:",matrix1)
            print("matrix 2:",matrix2)
            print(multiply_matrix(matrix1,matrix2))
        else:
            print("matrix multiplication not satisfied.")
       

    elif choice == 4:
        rows1=int(input("enter no. rows in frist matrix: "))
        cols1=int(input("enter no. coloums in frist matrix: "))
        matrix1=matrix(rows1,cols1)
        cons=input("enter the constant number")
        if cons.isdigit():
            con=int(cons)
            print("constant_malti_matrix:")
            print("matrix",matrix1)
            print("constant",con)
            print("result:",constant_malti_matrix(matrix1,con))
        else:
            print("enter only positive integer.")

    elif choice == 5:
        rows1=int(input("enter no. of rows in matrix:"))
        cols1=int(input("enter no. of coloums in matrix:"))
        matrix1=matrix(rows1,cols1)
        print(matrix1,"Transpose is :")
        print(transpose(matrix1,rows1,cols1))

    elif choice == 6:
        rows1=int(input("enter no. of rows in matrix:"))
        cols1=int(input("enter no. of coloums in matrix:"))
        if rows1==cols1:
            matrix1=matrix(rows1,cols1)
            print("matrix is:",matrix1)
            print("Determinant of matrix is:")
            print(determinant(matrix1))
        else:
            print("To find determinant of matrix :(it must be saqure matrix)" )

    elif choice == 7:
        rows1=int(input("enter no. of rows in matrix:"))
        cols1=int(input("enter no. of coloums in matrix:"))
        if rows1==cols1:
            matrix1=matrix(rows1,cols1)
            print("Matrix is:",matrix1)
            print("Inverse of matrix is:")
            print(inverse(matrix1))
        else:
            print("saqure matrix needed to find invers.")







