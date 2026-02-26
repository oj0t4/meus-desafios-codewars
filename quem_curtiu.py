def likes(names):
    # A variável 'quantidade' recebe o tamanho da lista (a "trena" que mede os nomes)
    quantidade = len(names)
    
    # CASO 0: Se a lista estiver vazia (quantidade igual a zero)
    if quantidade == 0:
        return "no one likes this"
    
    # CASO 1: Se houver exatamente 1 nome na lista
    # names[0] pega o nome que está na primeira posição (gaveta 0)
    elif quantidade == 1:
        return names[0] + " likes this"
    
    # CASO 2: Se houver exatamente 2 nomes
    # Usamos o '+' para colar os nomes com a palavra "and" no meio
    elif quantidade == 2:
        return names[0] + " and " + names[1] + " like this"
    
    # CASO 3: Se houver exatamente 3 nomes
    # Colocamos uma vírgula entre o primeiro e o segundo, e "and" antes do terceiro
    elif quantidade == 3:
        return names[0] + ", " + names[1] + " and " + names[2] + " like this"
    
    # CASO 4 ou mais: Para qualquer quantidade acima de 3
    else:
        # Calculamos quantos nomes sobraram além dos dois primeiros que vamos mostrar
        sobra = quantidade - 2
        # str(sobra) transforma o número em texto para o Python conseguir "colar" na frase
        return names[0] + ", " + names[1] + " and " + str(sobra) + " others like this"
