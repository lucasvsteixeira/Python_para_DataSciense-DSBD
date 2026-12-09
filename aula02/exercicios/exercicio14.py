'''14) Solicite o valor de uma compra e informe se o cliente é VIP. O cliente receberá 10% 
de desconto quando a compra for superior a R$ 500 ou ele for VIP.
'''
while True: 
    valor = float(input("Informe o valor da compra do cliente (R$): "))
    vip = input("O cliente é Vip? (s/n): ") 
    

    if valor > 500 or vip == "s": 
        print("Desconto a ser aplicado de 10%!") 
        break 

    print("O cliente não é elegível para desconto!") 