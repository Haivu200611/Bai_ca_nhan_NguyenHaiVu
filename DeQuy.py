# 1: Tính dãy số bằng đệ quy
def recursive_a(n):
    if n == 0:
        return 2
    return 3 * recursive_a(n - 1) - 4

# 2: Tính dãy số bằng công thức tổng quát
# Dãy có công thức: a_n = 4 * 3^n - 2
def closed_form_a(n):
    return 4 * (3 ** n) - 2

#3: Nhập n và hiển thị kết quả
def main():
    try:
        n = int(input("Nhập giá trị n: "))
        
        result_recursive = recursive_a(n)
        result_closed = closed_form_a(n)
        
        print(f"\nKết quả với n = {n}")
        print(f"Đệ quy: a_{n} = {result_recursive}")
        print(f"Công thức tổng quát: a_{n} = {result_closed}")
        
        # So sánh kết quả
        if result_recursive == result_closed:
            print("Hai cách tính cho kết quả giống nhau.")
        else:
            print("Hai cách tính cho kết quả khác nhau.")

    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ.")


if __name__ == "__main__":
    main()
