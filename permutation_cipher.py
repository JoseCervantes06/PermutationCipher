import random
import os

def generatekey(n):
    key = list(range(1, n+1)) 

    for i in range(n):
        j = random.randint(0, n-1)

        temp = key[i]
        key[i] = key[j]
        key[j] = temp

    return key

def invertKey(key):
    n = len(key)
    inverse = [0] * n
    for i in range(n):
        value = key[i]
        inverse[value - 1] = i + 1
    return inverse

def encipher(m, key):
    n = len(key)
    padding_needed = (n - (len(m) % n)) % n
    m += 'X' * padding_needed
    
    ciphertext = ""
    for i in range(0, len(m), n):
        block = m[i:i+n]
        new_block = [""] * n
        for j in range(n):
            pos_destino = key[j] - 1
            new_block[pos_destino] = block[j]
        ciphertext += "".join(new_block)
    
    print(f"\nCiphertext generado: {ciphertext}")
    return ciphertext

def decipher(c, inv_key):
    n = len(inv_key)
    plaintext = ""
    for i in range(0, len(c), n):
        block = c[i:i+n]
        new_block = [""] * n
        for j in range(n):
            pos_original = inv_key[j] - 1
            new_block[pos_original] = block[j]
        plaintext += "".join(new_block)
    return plaintext

import random
import os

def main():
    print("PERMUTATION CIPHER - ESCOM")
    
    # Validación de n > 3
    while True:
        try:
            n = int(input("Introduce el tamaño del bloque (n > 3): "))
            if n > 3:
                break
            else:
                print("Error: El tamaño del bloque debe ser mayor a 3 para ser aceptable.")
        except ValueError:
            print("Error: Por favor, ingresa un número entero válido.")

    mode = input("(G)enerar llave, (C)ifrar, (D)ecifrar: ").upper()

    if mode == 'G':
        # Tu función de Fisher-Yates (sin sesgo)
        key = generatekey(n)
        inv_key = invertKey(key)
        print(f"\n--- NUEVA LLAVE GENERADA (n={n}) ---")
        print(f"Llave K (Permutación): {key}")
        print(f"Llave K^-1 (Inversa): {inv_key}")
        print(f"Valores para usar: {' '.join(map(str, key))}")

    elif mode in ['C', 'D']:
        file_in = input("Introduce el nombre del archivo de ENTRADA: ")
        file_out = input("Introduce el nombre del archivo de SALIDA: ")

        try:
            k_input = input(f"Introduce los {n} valores de la llave separados por espacio: ").split()
            if len(k_input) != n:
                print(f"Error: Se requieren exactamente {n} números para un bloque de tamaño {n}.")
                return
            
            K = [int(x) for x in k_input]

            if not os.path.exists(file_in):
                print(f"Error: El archivo '{file_in}' no existe.")
                return

            with open(file_in, 'r', encoding='utf-8') as f:
                content = f.read()

            if mode == 'C':
                # Función que implementa el Padding si es necesario
                result_text = encipher(content, K)
                print(f"\nProceso terminado. Archivo cifrado guardado como: {file_out}")
            
            else: # Modo Descifrar
                K_inv = invertKey(K)
                result_text = decipher(content, K_inv)
                print(f"\nProceso terminado. Archivo recuperado guardado como: {file_out}")

            with open(file_out, 'w', encoding='utf-8') as f:
                f.write(result_text)

        except ValueError:
            print("Error: Ingresa únicamente números enteros para la llave.")
        except Exception as e:
            print(f"Error inesperado: {e}")

if __name__ == "__main__":
    main()