num_of_invoices = int(input('Nhập số lượng hóa đơn trong ca: '))

for i in range(1, num_of_invoices + 1):
    invoice_amount = int(input(f'Nhập giá trị hóa đơn thứ {i}: '))

    if i == 1:
        max_amount = invoice_amount
        min_amount = invoice_amount
    elif invoice_amount > max_amount:
        max_amount = invoice_amount
    elif invoice_amount < min_amount:
        min_amount = invoice_amount

print('--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---')
print(f'Hóa đơn có giá trị cao nhất: {max_amount} VND')
print(f'Hóa đơn có giá trị thấp nhất: {min_amount} VND')