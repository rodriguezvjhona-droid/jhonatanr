# saldo de cuentaBancaria 

saldo =float(input("digite su saldo: "))
 
op = ""
while op != "3":  
   try:
  
      opcion =input (" que quieres hacer 1=retirar -2=depositar- 3=salir ")
      if   opcion=="1":
         retirar = float(input(" cuanto desea retirar"))
         if retirar>saldo:
            print("saldo insufiente")
         else:
            saldo= saldo-retirar
            print(f"nuevo saldo es: {saldo}")
      elif opcion =="2":
           dep=float(input("cuanto desea depositar:"))
           if dep < 0:
             print("dato iunvalido")
           else:
             saldo = saldo + dep 
             print(f"nuevo saldo es: {saldo}")
      elif opcion == "3":
         print("saliendo")
   except:
        print("el dato ingresado No es valido")
    
