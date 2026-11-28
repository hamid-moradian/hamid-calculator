from tkinter import *
from math import *
#---------------------------------------------
def show(numbers):
    global operator
    operator = operator + str (numbers)
    txt_input.set (operator)

def pakon():
    global operator
    operator = ''
    txt_input . set ('')

def equ():
    global operator
    s=str(eval(operator))
    txt_input.set(s)
    operator = ' '

def faktor():
    global operator
    x=(operator)
    fak=int(x)
    for i in range(1,int(x)):
            s=fak*(i)
            fak=(s)
    txt_input.set(eval(str(fak)))

def sinos():
    global operator
    y=operator
    x=str(sin(radians(int(y))))
    txt_input.set(eval(x))
    operator=str(x)


def cosinos():
    global operator
    y=operator
    x=str(cos(radians(int(y))))
    txt_input.set(eval(x))
    operator=str(x)
   
#------------------------------------------------------------------------------------------------
win= Tk()
win.title('protect by  Hamid-m')
txt_input =StringVar()


operator = ""
ent11= Entry(win , textvariable= txt_input , font= ('arial', 20 , 'bold') ,insertwidth= 4,
                bd=20, bg = 'blue', justify= 'right') .grid(row=0 ,column=0 ,columnspan=5)

bt1 = Button(win ,  font= ('arial', 20 ,'bold') , fg= 'black', padx=5, pady=5, bd=8 ,
                  text= '1' , command= lambda :show(1)). grid(row=1 , column= 0 , sticky='news')

bt2 = Button(win ,  font= ('arial', 20 ,'bold') , fg= 'black', padx=5, pady=5, bd=8 ,
                  text= '2' , command= lambda:show(2)). grid(row=1 , column= 1 , sticky='news')
            
bt3 = Button(win ,  font= ('arial', 20 ,'bold') ,fg= 'black', padx=5, pady=5, bd=8 ,
                  text= '3' , command= lambda:show(3)). grid(row=1 , column= 2, sticky='news' )
 
bt4 = Button(win ,  font= ('arial', 20 ,'bold') ,fg= 'black', padx=5, pady=5, bd=8 ,
                  text= 'x^y' , command= lambda:show('**')). grid(row=1 , column= 3 , sticky='news')

bt5 = Button(win ,  font= ('arial', 20 ,'bold') ,fg= 'black', padx=5, pady=5, bd=8 ,
                  text= '+' , command= lambda:show('+')). grid(row=1 , column= 4 , sticky='news')
# ----------------------------------------------------------------------------------------

bt6 = Button(win ,  font= ('arial', 20 ,'bold') ,fg= 'black', padx=5, pady=5, bd=8 ,
                  text= '4' , command= lambda:show(4)). grid(row=2 , column= 0, sticky='news' )

bt7 = Button(win ,  font= ('arial', 20 ,'bold') ,fg= 'black', padx=5, pady=5, bd=8 ,
                  text= '5' , command= lambda:show(5)). grid(row=2 , column= 1, sticky='news' )
            
bt8 = Button(win ,  font= ('arial', 20 ,'bold') ,fg= 'black', padx=5, pady=5, bd=8 ,
                  text= '6' , command= lambda:show(6)). grid(row=2 , column= 2, sticky='news' )
 
bt9 = Button(win ,  font= ('arial', 20 ,'bold') ,fg= 'black', padx=5, pady=5, bd=8 ,
                  text= '(x )!' , command= faktor). grid(row=2 , column= 3 , sticky='news')

bt10 = Button(win ,  font= ('arial', 20 ,'bold') ,fg= 'black', padx=5, pady=5, bd=8 ,
                  text= '-' , command= lambda:show('-')). grid(row=2 , column= 4, sticky='news' )
# ----------------------------------------------------------------------------------------

bt11 = Button(win ,  font= ('arial', 20 ,'bold') ,fg= 'black', padx=5, pady=5, bd=8 ,
                  text= '7' , command= lambda:show(7)). grid(row=3 , column= 0, sticky='news' )

bt12 = Button(win ,  font= ('arial', 20 ,'bold') ,fg= 'black', padx=5, pady=5, bd=8 ,
                  text= '8' , command= lambda:show(8)). grid(row=3 , column= 1 , sticky='news')
            
bt13 = Button(win ,  font= ('arial', 20 ,'bold') ,fg= 'black', padx=5, pady=5, bd=8 ,
                  text= '9' , command= lambda:show(9)). grid(row=3 , column= 2 , sticky='news')
 
bt14 = Button (win ,  font= ('arial', 20 ,'bold') ,fg= 'black', padx=5, pady=5 ,
                  text= '()sin' , command= sinos). grid(row=3 , column= 3 , sticky='news')

bt15 = Button(win ,  font= ('arial', 20 ,'bold') ,fg= 'black', padx=5, pady=5, bd=8 ,
                  text= '*' , command= lambda:show('*')). grid(row=3 , column= 4 , sticky='news')

# ----------------------------------------------------------------------------------------

bt16 = Button(win ,  font= ('arial', 20 ,'bold') ,fg= 'black', padx=5, pady=5, bd=8 ,
                  text= '0' , command= lambda:show(0)). grid(row=4 , column= 0 , sticky='news')

bt17 = Button(win ,  font= ('arial', 20 ,'bold') ,fg= 'black', padx=5, pady=5, bd=8 ,
                  text= 'C' , command=pakon). grid(row=4 , column= 1 , sticky='news')
            
bt18 = Button(win ,  font= ('arial', 20 ,'bold') ,fg= 'black', padx=5, pady=5, bd=8 ,
                  text= '=' , command= equ). grid(row=4 , column= 2 , sticky='news')
 
bt19 = Button(win ,  font= ('arial', 20 ,'bold') ,fg= 'black', padx=5, pady=5, bd=8 ,
                  text= 'cos()' , command=cosinos). grid(row=4 , column= 3 , sticky='news')

bt20 = Button(win ,  font= ('arial', 20 ,'bold') ,fg= 'black', padx=5, pady=5, bd=8 ,
                  text= '/' , command= lambda:show('/')). grid(row=4 , column= 4 )
#-------------------------------------------------------------------------------------------------

win.mainloop()