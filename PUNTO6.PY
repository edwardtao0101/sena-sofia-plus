#salario

salario = int(input("por favor querido usuario intruduzca su salario "))

if salario <= 1000000 :
    porcentaje = (salario * 2) / 100
    print(f"su salario con una retencion de 2% es de:", porcentaje)
elif salario <= 1500000 and salario > 1000000:
    porcentaje = (salario * 4) / 100
    print(f"su salario con una retencion de 4% es de: ", porcentaje)
elif salario <= 2000000 and salario > 1500000:
    porcentaje = (salario * 5) / 100
    print(f"su salario con una retencion de 5% es de: ", porcentaje)
elif salario <= 2500000 and salario > 2000000:
    porcentaje = (salario * 6) / 100
    print(f"su salario con una retencion de 6% es de: ", porcentaje)
else:
    porcentaje = (salario * 8) / 100
    print(f"su salario con una retencion de 8% es de: ", porcentaje)








