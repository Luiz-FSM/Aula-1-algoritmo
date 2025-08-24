# Crie uma função que verifique se um número é primo.

def primo(número):
    if número <= 1:
        return False
    
    for i in range(2, número):
        if número % i == 0:
            return False
            
    return True

num = int(input("Digita um número para ver se é primo: "))

if primo(num):
    print(f"O número {num} é primo.")
else:
    print(f"O número {num} não é primo.")