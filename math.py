# from sympy import *
# x,y=symbols('x y')
# u=exp(x)*(x*cos(y)-y*sin(y))
# dux=diff(u,x)
# duy=diff(u,y)
# duxy=diff(dux,y)
# duyx=diff(duy,x)

# if duxy==duyx:
#     print("Mixed partial derivatives are equal")
# else:
#     print("\"Mixed partial derivatives are not equal\"")


# from sympy import *
# from IPython.display import display
# x,y=symbols('x y')
# u=exp(x)*(x*cos(y)-y*sin(y))
# display(u)
# dux=diff(u,x)
# duy=diff(u,y)
# uxx=diff(dux,x)
# uyy=diff(duy,y)
# w=uxx+uyy
# w1=simplify(w)
# print('Ans:',float(w1))   


# from sympy import *
# from IPython.display import display
# x,y,z=symbols('x,y,z')
# u=x*y/z
# v=y*z/x
# w=z*x/y
# dux=diff(u,x)
# duy=diff(u,y)
# duz=diff(u,z)
# dvx=diff(v,x)
# dvy=diff(v,y)
# dvz=diff(v,z)
# dwx=diff(w,x)
# dwy=diff(w,y)
# dwz=diff(w,z)
# j=Matrix([[dux,duy,duz],[dvx,dvy,dvz],[dwx,dwy,dwz]])
# print("the jacobian matrix is \n")
# display(j)

# jac=det(j).doit()
# print('\n\n j=',jac)



# from sympy import *
# from IPython.display import display
# x,y,z=symbols('x,y,z')
# u=x+3*y**2-z**3
# v=4*x**2*y*z
# w=2*z*z**2-x*y
# dux=diff(u,x)
# duy=diff(u,y)
# duz=diff(u,z)
# dvx=diff(v,x)
# dvy=diff(v,y)
# dvz=diff(v,z)
# dwx=diff(w,x)
# dwy=diff(w,y)
# dwz=diff(w,z)
# j=Matrix([[dux,duy,duz],[dvx,dvy,dvz],[dwx,dwy,dwz]])
# print("the jacobian matrix is \n")
# display(j)

# jac=Determinant(j).doit()
# print('\n\n j= \n')
# display(jac)
# j1=j.subs([(x,1),(y,1),(z,0)])
# print('\n\n j at (1,-1,0):\n')
# jac1=Determinant(j1).doit()
# display(jac1)



# import sympy as sp
# from IPython.display import display
# x,y=sp.symbols('x y')
# f=sp.atan(y/x)
# a,b=1,1 #a=1,b= sp.pi/4
# Order=3
# taylor_expantion=f.series(x,a,Order).removeO()
# taylor_expantion=taylor_expantion.series(y,b,Order).removeO()
# print(f"taylor series expantion of f(x y) around ({a},{b}) up to order {Order}:")
# display(taylor_expantion)


# import sympy as sp
# from IPython.display import display
# x,y=sp.symbols('x y')
# f=sp.exp(x)*sp.sin(y)
# a,b=0,0 #
# Order=3
# taylor_expantion=f.series(x,a,Order).removeO()
# taylor_expantion=taylor_expantion.series(y,b,Order).removeO()
# print(f"taylor series expantion of f(x y) around ({a},{b}) up to order {Order}:")
# display(taylor_expantion)



# import sympy as sp
# from IPython.display import display
# x,y=sp.symbols('x y')
# f=sp.exp(x)*sp.log(1+y)
# a,b=0,0 
# Order=3
# taylor_expantion=f.series(x,a,Order).removeO()
# taylor_expantion=taylor_expantion.series(y,b,Order).removeO()
# print(f"taylor series expantion of f(x y) around ({a},{b}) up to order {Order}:")
# display(taylor_expantion)


from sympy import *

# Defining equations for Gauss-Seidel iteration
x, y, z = symbols('x y z')

f1 = lambda x0, y0, z0: (17 - y0 + 2*z0) / 20
f2 = lambda x1, y0, z0: (-18 - 3*x1 + z0) / 20
f3 = lambda x1, y1, z0: (25 - 2*x1 + 3*y1) / 20

# Define display using sympy (works like notebook display)
def display(expr):
    pprint(expr)

# Initial setup
x0 = 0
y0 = 0
z0 = 0
count = 1

# Reading tolerable error
e = float(input('Enter tolerable error: '))

# Implementation of Gauss Seidel Iteration
print('\nCount\tx\ty\tz\n')

condition = True

while condition:
    x1 = f1(x0, y0, z0)
    y1 = f2(x1, y0, z0)
    z1 = f3(x1, y1, z0)

    print('%d\t%0.4f\t%0.4f\t%0.4f\n' % (count, x1, y1, z1))

    e1 = abs(x0 - x1)
    e2 = abs(y0 - y1)
    e3 = abs(z0 - z1)

    count += 1
    x0 = x1
    y0 = y1
    z0 = z1

    condition = e1 > e and e2 > e and e3 > e

print('\nSolution: x=%0.3f, y=%0.3f and z=%0.3f\n' % (x1, y1, z1))
