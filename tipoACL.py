valoracl= int(input("Ingrese numero de ACL"))

if (1<=valoracl<=99)or(1300<=valoracl<1999):
	print("El tipo de ACL es estandar.")
elif (100<=valoracl<=199)or(2000<=valoracl<2699):
	print("El tipo de ACL es extendida. ")
else:
	print("El valor ingresado no corresponde a una ACL")
