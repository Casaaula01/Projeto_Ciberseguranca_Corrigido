usuarios = ["aluno01", "aluno02", "aluno03"]

senha_teste = "SenhaTeste2026!"

contas = {
 
	"aluno01": "OutraSenha2026!",
	"aluno02": "SenhaTeste2026!",
	"aluno03": "SenhaDiferente2026!"
}

print("SIMULACAO DE PASSWORD SPRAYING")
print("-------------------------------")

for usuario in usuarios:
	if contas[usuario] == senha_teste:
		resultado = "SENHA CORRETA"

	else:
		resultado ="SENHA INCORRETA"

	print(f"Usuario: {usuario} | Resultado: {resultado}")

