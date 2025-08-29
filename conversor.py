from decimal import Decimal, ROUND_HALF_UP

# Cotação fixa
COTACAO_DOLAR = Decimal('5.43')  # 1 USD = 5,43 BRL

def formatar(valor):
    """Mostra valor no formato brasileiro (vírgula como separador decimal)"""
    return f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def real_para_dolar(valor_em_reais):
    """Converte Reais para Dólares com arredondamento correto"""
    valor = Decimal(str(valor_em_reais))
    convertido = valor / COTACAO_DOLAR
    # Arredonda para 2 casas decimais usando ROUND_HALF_UP
    convertido = convertido.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    return convertido

def dolar_para_real(valor_em_dolares):
    """Converte Dólares para Reais (mantida intacta)"""
    return float(valor_em_dolares) * float(COTACAO_DOLAR)

def main():
    print("=== Conversor Real <-> Dólar ===")
    print(f"Cotação usada: 1 USD = R$ {formatar(COTACAO_DOLAR)}")
    print("Escolha uma opção:")
    print("1 - Converter de Real para Dólar")
    print("2 - Converter de Dólar para Real")

    opcao = input("Opção: ")

    if opcao == "1":
        valor = float(input("Digite o valor em reais (R$): ").replace(",", "."))
        convertido = real_para_dolar(valor)
        print(f"R$ {formatar(valor)} equivalem a US$ {formatar(convertido)}")

    elif opcao == "2":
        valor = float(input("Digite o valor em dólares (US$): ").replace(",", "."))
        convertido = dolar_para_real(valor)
        print(f"US$ {formatar(valor)} equivalem a R$ {formatar(convertido)}")

    else:
        print("Opção inválida!")

if __name__ == "__main__":
    main()
