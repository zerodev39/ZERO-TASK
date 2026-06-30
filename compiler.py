# ZERO TASK Compiler v0.0.2

variables = {}

def run_code(lines):
    i = 0

    while i < len(lines):
        line = lines[i].strip()

        if line == "":
            i += 1
            continue

        # variable = input
        if "= input" in line:
            var = line.split("=")[0].strip()

            print(">>>")
            value = input()

            variables[var] = value
            i += 1
            continue


        # variable = input()
        if "= input()" in line:
            var = line.split("=")[0].strip()

            print(">>>")
            value = input()

            try:
                value = int(value)
            except:
                pass

            variables[var] = value
            i += 1
            continue


        # variable = value
        if "=" in line and not line.startswith("if"):
            var, value = line.split("=")

            var = var.strip()
            value = value.strip()

            try:
                value = int(value)
            except:
                value = value.replace('"', '')

            variables[var] = value
            i += 1
            continue


        # say()
        if line.startswith("say"):
            text = line[4:-1]

            if text in variables:
                print(variables[text])
            else:
                print(text.replace('"',''))

            i += 1
            continue


        # IF
        if line.startswith("if"):

            condition = line[2:].replace("{","").strip()

            left, op, right = condition.split()

            if left in variables:
                left = variables[left]

            right = int(right)

            result = False


            if op == ">":
                result = left > right

            elif op == "<":
                result = left < right

            elif op == "==":
                result = left == right


            i += 1

            block = []

            while i < len(lines) and "}" not in lines[i]:
                block.append(lines[i])
                i += 1


            if result:
                run_code(block)


            i += 1
            continue


        i += 1



with open("main.zt","r",encoding="utf-8") as file:
    code = file.readlines()


run_code(code)