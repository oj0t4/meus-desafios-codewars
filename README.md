# Desafio Codewars: Who likes it? 🐍

Este é o meu primeiro desafio de lógica resolvido em Python! 

### 📝 O que o código faz:
O objetivo é criar uma função que recebe uma lista de nomes e retorna uma frase no estilo "curtidas do Facebook".
- Se 0 pessoas curtem: "no one likes this"
- Se 1 pessoa curte: "Peter likes this"
- Se 4 ou mais: "Alex, Jacob and 2 others like this"

### 💡 O que eu aprendi:
* **`len(names)`**: Usei para medir o tamanho da lista (a "trena").
* **`if / elif / else`**: Para criar as regras de decisão.
* **Concatenação (`+`)**: Para "grudar" os nomes com os textos.
* **`str()`**: Para transformar o número da sobra em texto antes de exibir.

### 💻 Código Final:
```python
def likes(names):
    quantidade = len(names)
    
    if quantidade == 0:
        return "no one likes this"
    elif quantidade == 1:
        return names[0] + " likes this"
    elif quantidade == 2:
        return names[0] + " and " + names[1] + " like this"
    elif quantidade == 3:
        return names[0] + ", " + names[1] + " and " + names[2] + " like this"
    else:
        sobra = quantidade - 2
        return names[0] + ", " + names[1] + " and " + str(sobra) + " others like this"
