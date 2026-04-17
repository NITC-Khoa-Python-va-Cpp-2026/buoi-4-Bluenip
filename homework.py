file = open("input.txt", "r")
datas = file.read().split("\n")
#ex1
count_row = 0
for data in datas:
    count_row += 1
file.close()
print("Number of rows:", count_row)

#ex2
with open('input.txt', 'r', encoding='utf-8') as f_input:
    content = f_input.read()  # Đọc toàn bộ nội dung

with open('copy.txt', 'w', encoding='utf-8') as f_copy:
    f_copy.write(content)     # Ghi nội dung vào file mới

#ex3
file_in = open("copy.txt", "r", encoding="utf-8")
#split data into list of lines
datas = file_in.read().split("\n")
file_in.close()
five_lines = datas[:5]

#write the first 5 lines to output.txt
file_out = open("output.txt", "w", encoding="utf-8")
for line in five_lines:
    file_out.write(line + "\n")
file_out.close()

file_append = open("output.txt", "a", encoding="utf-8")
file_append.write("Luong Van Thai Tuan.")
file_append.close()

