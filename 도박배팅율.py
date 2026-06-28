import random as r
import os
import time as t

a={
    
}

b={
    
}

sides={
    'side1':a,
    'side2':b
}

while True:
    os.system('cls')
    charge=input('how much charge?\n->')
    try:
        charge=int(charge)
    except:
        print('invalid charge')
        t.sleep(1)
        continue
    break

def get_dividend_rate(name,side):
    global charge
    try:
        side=int(side)
    except:
        return 'invalid side'
    
    if side != 1 and side != 2:
        return 'invalid side'
    
    if name not in sides[f'side{side}'].keys():
        return 'invalid name'
    
    return int((sides[f'side{side}'][name]+(sum(sides[f'side{3-side}'].values())*((100-charge)/100)*(sides[f'side{side}'][name]/sum(sides[f'side{side}'].values()))))/sides[f'side{side}'][name]*100)

def bet(name, side,money):
    try:
        side=int(side)
    except:
        return 'invalid side'
    
    if side!=2 and side!=1:
        return 'invalid side'
    
    if money <=0:
        return 'invalid money amount'
    
    sides[f'side{side}'][name]=money

def current_situation():
    print(sides['side1'])
    print(sides['side2'])

def get_info():
    name=input('what\'s your name?\n->')
    side=input('which side are you in?\n->')
    return name,side

def random_situation():
    people=['p1','p2','p3','p4','p5','p6','p7','p8','p9','p10']
    for i in people:
        bet(i,r.randint(1,2),r.randint(1000,100000))

#random_situation()

game=True

os.system('cls')
while game:
    print(f'The charge is {charge}\n')
    action=input('what do you want to do?\n->')
    print()
    if action=='bet':
        name,side=get_info()
        money=input('how much?\n->')
        try:
            money=int(money)
        except:
            print('invalid input')
        bet(name,side,money)
        t.sleep(1)
        os.system('cls')
    elif action=='current situation':
        current_situation()
        check=input('ok?')
        os.system('cls')
    elif action=='dividend rate':
        name,side=get_info()
        print(get_dividend_rate(name,side),end='')
        print('%')
    elif action=='exit':
        game=False
    else:
        pass