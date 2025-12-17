#BT STRING
"""Đếm số ký tự: Viết chương trình để nhập vào một chuỗi và in ra độ dài của chuỗi.
python
Copier le code
# Input: "Hello, World!"
# Output: 13"""

chuoi = str(input("Nhap vao chuoi: "))
print("Do dai cua chuoi la: ", len(chuoi))

tachchuoi = chuoi.split()
print("So tu trong chuoi la: ", len(tachchuoi))

chuoi1 = chuoi.swapcase()
print("Chuoi viet hoa -> thuong la: ", chuoi1)

text = input("\nNhập chuỗi để đảo ngược: ")
print("Chuỗi đảo ngược:", text[::-1])

# Kiểm tra chuỗi có phải là palindrome hay không
def ktra(s):
    s = s.replace(" ", "").lower()
    return s == s[::-1]

chuoidx = input("\nNhập chuỗi để kiểm tra đối xứng: ")
if ktra(text):
    print("Chuỗi là palindrome")
else:
    print("Chuỗi không phải là palindrome")

chuoi3 = input("Nhập vào chuỗi để điếm kí tự: ")
max_count = 0
max_char = ""
for ch in chuoi3:
    if ch == " ":   # bỏ qua khoảng trắng 
        continue
    count = chuoi3.count(ch)  # đếm số lần xuất hiện của ký tự ch
    if count > max_count:
        max_count = count
        max_char = ch
print(f"Ký tự xuất hiện nhiều nhất là '{max_char}' ({max_count} lần)")
