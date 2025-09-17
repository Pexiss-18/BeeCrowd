codigo, quantidade = map(int, input().split())
produtos = {1 : 4.00, 2: 4.50, 3: 5.00, 4: 2.00, 5: 1.50}
valor_total_compra = produtos[codigo] * quantidade
print(f"Total: R$ {valor_total_compra:.2f}")