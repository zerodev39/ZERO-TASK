# خواندن فایل ZERO TASK
with open("main.zt", "r", encoding="utf-8") as file:
    code = file.read()

# تبدیل say به print
code = code.replace("say(", "print(")

# ذخیره خروجی پایتون
with open("output.py", "w", encoding="utf-8") as file:
    file.write(code)

# اجرای خروجی
exec(code)