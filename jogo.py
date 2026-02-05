from tkinter import *
import os
import sys

--------------------------------------------------------------------------------------------
# Caminho base para acessar as imagens, considerando o uso com PyInstaller
if hasattr(sys, '_MEIPASS'):
    caminho_base = sys._MEIPASS
else:
    caminho_base = os.path.dirname(__file__)
--------------------------------------------------------------------------------------------

# CRIAÇÃO DA INTERFACE E ALGUMAS CONFIGURAÇÕES

app = Tk()
app.title("Tick Tack Chess") # definição do título da janela
app.geometry("400x310")  # definição do tamanho da janela
app.configure(background="gray") # definição da cor de fundo
app.iconbitmap(os.path.join(caminho_base, 'imagens', 'icone.ico'))

# Criando as imagens -------------------------------------------------------------------------  

bispo_preto = PhotoImage(file=os.path.join(caminho_base, 'imagens', 'preto_bispo.png'))
cavalo_preto = PhotoImage(file=os.path.join(caminho_base, 'imagens', 'preto_cavalo.png'))
peao_preto = PhotoImage(file=os.path.join(caminho_base, 'imagens', 'preto_peao.png'))
torre_preto = PhotoImage(file=os.path.join(caminho_base, 'imagens', 'preto_torre.png'))

bispo_branco = PhotoImage(file=os.path.join(caminho_base, 'imagens', 'branco_bispo.png'))
cavalo_branco = PhotoImage(file=os.path.join(caminho_base, 'imagens', 'branco_cavalo.png'))
peao_branco = PhotoImage(file=os.path.join(caminho_base, 'imagens', 'branco_peao.png'))
torre_branco = PhotoImage(file=os.path.join(caminho_base, 'imagens', 'branco_torre.png'))

fundo_branco = PhotoImage(file=os.path.join(caminho_base, 'imagens', 'fundo_branco.png'))
fundo_preto = PhotoImage(file=os.path.join(caminho_base, 'imagens', 'fundo_preto.png'))
fundo_cinza = PhotoImage(file=os.path.join(caminho_base, 'imagens', 'fundo_cinza.png'))


# CRIANDO TODAS AS VARIAVEIS GLOBAIS---------------------------------------------------------------

matriz_botoes = []
movimento = []
pecas = []
bot = []
inverte_preto = 1
inverte_branco = 1
marcador = 1
ganhador = None

mostrador = Label(app, text='Vez do jogador das peças PRETAS')
mostrador['font'] = ('30')
mostrador.grid(row=4, columnspan= 6)

# CRIANDO A FUNÇAO DE EXIBIR O VENCEDOR------------------------------------------------------------

def mostrar_vencedor(vencedor):

    janela3 = Toplevel()
    janela3.title('FIM DE JOGO')
    janela3.geometry('510x120')
    janela3.iconbitmap(os.path.join(caminho_base, 'imagens', 'icone.ico'))
    texto = Label(janela3, text=f'O jogador das peças {vencedor} venceu o jogo')
    texto['font']=('Verdana', '15', 'bold')
    texto.pack(pady=5)
    reiniciar = Button(janela3, text='Retornar',command=janela3.destroy)
    fechar = Button(janela3, text='Sair do Jogo',command=app.quit)
    reiniciar.pack(pady=5)
    fechar.pack(pady=5)

# LIMPAR MOVIMENTOS
def limpar_mov():
        movimento.clear()
        pecas.clear()
        bot[0].config(relief="sunken")
        bot.clear()

# CRIAÇÃO DO TABULEIRO----------------------------------------------------------------------------
def criar_tabuleiro():
    
    global matriz_botoes, movimento, pecas, inverte_preto, inverte_branco, marcador, ganhador, bot
    matriz_botoes = []
    movimento = []
    pecas = []
    bot = []
    inverte_preto = 1
    inverte_branco = 1
    marcador = 1
    ganhador = None
    mostrador.config(text='Vez do jogador das peças PRETAS')

    for linha in range(4):
        
        linha_de_botoes = []
        
        for coluna in range(6):
            
            if coluna == 0:
                imagens_p = [bispo_preto, cavalo_preto, peao_preto, torre_preto]  # Lista das imagens pretas
                button = Button(app, image=imagens_p[linha], relief="sunken", borderwidth=2, command=lambda l=linha, c=coluna: botao(l, c))
                
            elif coluna == 5:
                imagens_b = [bispo_branco, cavalo_branco, peao_branco, torre_branco]  # Lista das imagens brancas
                button = Button(app, image=imagens_b[linha], relief="sunken", borderwidth=2, command=lambda l=linha, c=coluna: botao(l, c))
            
            elif (linha+coluna)%2==0:
                #fundo preto
                button = Button(app, image=fundo_preto, relief="sunken", borderwidth=2, command=lambda l=linha, c=coluna: botao(l, c))
            
            else:
                #fundo branco
                button = Button(app, image=fundo_branco, relief="sunken", borderwidth=2, command=lambda l=linha, c=coluna: botao(l, c))
                
            button.grid(row=linha, column=coluna)  # Posiciona o botão na grid
            linha_de_botoes.append(button)  # Adiciona o botão no fim da lista da linha
        matriz_botoes.append(linha_de_botoes)  # Adiciona a linha de botões no fim da matriz


# CRIAÇÃO DAS REGRAS PARA SEREM MOSTRADAS NO MENU------------------------------------------------

def mostrar_regras():
    janela2 = Toplevel()
    janela2.title('Regras do jogo')
    janela2.geometry('1100x550')
    janela2.iconbitmap(os.path.join(caminho_base, 'imagens', 'icone.ico'))
    regras1 = Label(janela2, text='Regras do Tic tac Chess')
    regras1['font']=('Verdana', '20', 'bold')
    regras2 = Label(janela2,text='* O objetivo do jogo é alinhar suas 4 peças no tabuleiro, seja na horizontal, vertical ou diagonal; \n\n* O jogador de peças PRETAS inicia jogando; \n\n* O primeiro movimento de cada peça é livre;\n\n* Não é permitido comer uma peça do adversário no primeiro movimento; \n\n* As peças se movem da mesma forma do xadrez tradicional, com algumas excessões; \n\n* Quando uma peça é comida por um dos jogadores, ela retorna para o jogador dono e pode ser recolocada\n no tabuleiro em jogadas posteriores;\n\n* Quando o peão chega no lado oposto do tabuleiro, ele passa a se movimentar para o lado oposto.', justify=LEFT)
    regras2['font']=('Verdana', '15')
    fechar = Button(janela2, text='Ir para o jogo',command=janela2.destroy)
    regras1.pack(pady=10)
    regras2.pack(pady=5)
    fechar.pack(pady=5)


# LOGICA DA SELEÇÃO DAS PEÇAS, ACIONAMENTO DOS BOTÕES --------------------------------------------

        
def botao(l, c):

    # se houver um ganhador os botões param de funcionar
    if ganhador != None:
        return

    global inverte_branco, inverte_preto, bot
    #global inverte_preto

    pecas.append(matriz_botoes[l][c].cget('image'))
    bot.append(matriz_botoes[l][c])
    movimento.append(l)
    movimento.append(c)
    #se não for a vez do jogador, interromper
    if vez() == 'invalido':
        limpar_mov()
        return
    
    # verificar se o primeiro botão é uma peça
    if pecas[0] in ('pyimage9', 'pyimage10', 'pyimage11'):
        limpar_mov()
    else:
        bot[0].config(relief="solid")
    
    #quando forem acionados 2 botoes na vaiável pecas, devemos verificar a validade do movimento, mover a peça e reposicionar as 
    # outras peças
    #zerar as variáveis pecas e movimento

    if len(movimento)==4:
        
#verificar a validade do primeiro movimento em todas as peças
        if movimento[1] in (0,5) and vez() == 'valido':
            #print('a peça selecionada está na coluna 0 ou 5')
            if pecas[1] in ('pyimage9', 'pyimage10'):
                mover_peca(movimento[0],movimento[1],movimento[2],movimento[3])

            # se o movimento for do peão para o lado oposto do tabuleiro é necessário corrigir sua direção
                if pecas[0] == 'pyimage3' and movimento[3] == 4:
                    inverte_preto = inverte_preto*-1
                if pecas[0] == 'pyimage7' and movimento[3] == 1:
                    inverte_branco = inverte_branco*-1

                limpar_mov()
                return
            else: 
                print('movimento inválido, selecione um espaço vazio no tabuleiro')
                limpar_mov()
                return

        #  movimento do BISPO --------------------------------------------------------------------

        if pecas[0] == 'pyimage1' or pecas[0] == 'pyimage5':
            if vez() == 'valido' and captura() == 'valido' and mover_bispo(movimento[0],movimento[1],movimento[2],movimento[3]) == 'valido':
                mover_peca(movimento[0],movimento[1],movimento[2],movimento[3])
                
        
        #  movimento do CAVALO --------------------------------------------------------------------

        elif pecas[0] == 'pyimage2' or pecas[0] == 'pyimage6':
            if vez() == 'valido' and captura() == 'valido' and mover_cavalo(movimento[0],movimento[1],movimento[2],movimento[3]) == 'valido':
                mover_peca(movimento[0],movimento[1],movimento[2],movimento[3])
                
              
        #  movimento do PEAO --------------------------------------------------------------------
        
        elif pecas[0] == 'pyimage3' or pecas[0] == 'pyimage7':
            if vez() == 'valido' and captura() == 'valido' and mover_peao(movimento[0],movimento[1],movimento[2],movimento[3]) == 'valido':
                mover_peca(movimento[0],movimento[1],movimento[2],movimento[3])
                
   
        #  movimento da TORRE --------------------------------------------------------------------

        elif pecas[0] == 'pyimage4' or pecas[0] == 'pyimage8':
            if vez() == 'valido' and captura() == 'valido' and mover_torre(movimento[0],movimento[1],movimento[2],movimento[3]) == 'valido':
                mover_peca(movimento[0],movimento[1],movimento[2],movimento[3])


        #zerar a lista
        limpar_mov()
          
#--------------------------------------------------------------------------------------------------

# MOVER AS PEÇAS NO TABULEIRO

def mover_peca(l1, c1, l2, c2):

    # Obter a imagem da peça na posição inicial
    imagem_inicial = matriz_botoes[l1][c1].cget('image')
    #print(imagem_inicial)
    imagem_final = matriz_botoes[l2][c2].cget('image')
    #print(imagem_final)

#retornar a imagem para peça para seu lugar de origem no tabuleiro

# retornando as peças pretas
    if imagem_final == 'pyimage1':
        matriz_botoes[0][0].config(image = imagem_final)
    if imagem_final == 'pyimage2':
        matriz_botoes[1][0].config(image = imagem_final)        
    if imagem_final == 'pyimage3':
        matriz_botoes[2][0].config(image = imagem_final)
    if imagem_final == 'pyimage4':
        matriz_botoes[3][0].config(image = imagem_final)

#retornando as peças brancas
    if imagem_final == 'pyimage5':
        matriz_botoes[0][5].config(image = imagem_final)
    if imagem_final == 'pyimage6':
        matriz_botoes[1][5].config(image = imagem_final)
    if imagem_final == 'pyimage7':
        matriz_botoes[2][5].config(image = imagem_final)
    if imagem_final == 'pyimage8':
        matriz_botoes[3][5].config(image = imagem_final)
    
# Colocar a imagem da peça na nova posição
    matriz_botoes[l2][c2].config(image=imagem_inicial)
    

# pintando novamente as casas após a remoção de uma peça de cima
    if c1 == 0 or c1 == 5:
        matriz_botoes[l1][c1].config(image=fundo_cinza)
    elif (l1+c1)%2==0:
        matriz_botoes[l1][c1].config(image=fundo_preto)
    else:
        matriz_botoes[l1][c1].config(image=fundo_branco)

# alterando o marcador da vez dos jogadores e indicando de quem é a vez de jogar

    global marcador, mostrador
    marcador = marcador*-1

    if marcador == 1:      
        mostrador.config(text='Vez do jogador das peças PRETAS')
    else:
        mostrador.config(text='Vez do jogador das peças BRANCAS')

#apagando a borda que marcava a peça
    bot[0].config(relief="sunken")

# checar o vencedor após cada jogada
    checar_ganhador()

#----------------------------------------------------------------------------------------------------    

# MOVIMENTAÇÃO DOS BISPOS

def mover_bispo(l1, c1, l2, c2):

    linha_atual = l1
    coluna_atual = c1
    linha_final = l2
    coluna_final = c2

# se a coluna final estiver fora do tabuleiro o movimento é inválido
    if coluna_final in (0, 5):
        print('movimento inválido para fora do tabuleiro')
        return 'invalido'

# O bispo se move na diagonal, então a diferença entre linha e coluna deve ser igual
    if abs(linha_final - linha_atual) == abs(coluna_final - coluna_atual):
        
        
# Verifica se há algum obstáculo no caminho (se o tabuleiro tiver essa lógica)
        
        if linha_final>linha_atual:
            direcao_linha = 1
        else:
            direcao_linha = -1

        if coluna_final>coluna_atual:
            direcao_coluna = 1
        else:
            direcao_coluna = -1
        
# Verifica o caminho do bispo
        linha = linha_atual + direcao_linha
        coluna = coluna_atual + direcao_coluna
        
        while linha != linha_final and coluna != coluna_final:
            
            if matriz_botoes[linha][coluna].cget('image') != 'pyimage9' and matriz_botoes[linha][coluna].cget('image') != 'pyimage10':  # Se houver peça no caminho
                print('movimento inválido')
                return 'invalido'
            linha += direcao_linha
            coluna += direcao_coluna
            
        
# Se não há obstáculos, o movimento é válido
        return 'valido'
    else: print('movimento inválido')

#----------------------------------------------------------------------------------------------------  

# MOVIMENTAÇÃO DAS TORRES

def mover_torre(l1,c1,l2,c2):
    
    linha_atual = l1
    coluna_atual = c1
    linha_final = l2
    coluna_final = c2
    final = (l2,c2)
 
    movimentos_possiveis = []
    
# Movimentos na vertical
    for i in range(4):  # 0 a 3 (linhas)
        if i != linha_atual:  # Ignorar a posição atual
            movimentos_possiveis.append((i, coluna_atual))
            #print(movimentos_possiveis)

# Movimentos na horizontal
    for j in range(1,5):  # 1 a 4 (colunas)
        if j != coluna_atual:  # Ignorar a posição atual
            movimentos_possiveis.append((linha_atual, j))
            #print(movimentos_possiveis)
  
#verificar a validade e retornar
    if final in movimentos_possiveis:

# Verifica a direção da linha, caso permaneça a mesma linha a direção é zero para não interferir no while

        if linha_final > linha_atual:
            direcao_linha = 1
        elif linha_final == linha_atual:
            direcao_linha = 0
        else:
            direcao_linha = -1

# Verifica a direção da coluna, caso permaneça a mesma coluna a direção é zero para não interferir no while
        
        if coluna_final > coluna_atual:
            direcao_coluna = 1
        elif coluna_final == coluna_atual:
            direcao_coluna = 0
        else:
            direcao_coluna = -1

#loop para verificar se existe obstaculo no caminho   
    
        linha = linha_atual + direcao_linha
        coluna = coluna_atual + direcao_coluna

        while linha != linha_final or coluna != coluna_final:
               
            if matriz_botoes[linha][coluna].cget('image') != 'pyimage9' and matriz_botoes[linha][coluna].cget('image') != 'pyimage10':  # Se houver peça no caminho
                print('movimento inválido pois existe peça no caminho')
                return 'invalido'
            linha += direcao_linha
            coluna += direcao_coluna
            
        return 'valido'
    else: print('movimento inválido')

#----------------------------------------------------------------------------------------------------

# MOVIMENTAÇÃO DOS PEÕES

# inverte_preto = 1
# inverte_branco = 1

def mover_peao(l1, c1, l2, c2):

    global inverte_branco
    global inverte_preto


    if matriz_botoes[l1][c1].cget('image') == 'pyimage3':
        direcao = 1

# movimento de andar uma casa   
        if l2 == l1 and c2 == c1 + direcao*inverte_preto:

        # verificamos se a casa da frente é preta ou branca
            if matriz_botoes[l2][c2].cget('image') in ('pyimage9', 'pyimage10'):
                
            # se a coluna final for 1 ou 4, invertemos o valor de inverte_preto 
                if c2 in (1, 4):
                    inverte_preto = inverte_preto*-1
                    return 'valido'
                return 'valido'

        
# Captura na diagonal
        if c2 == c1 + direcao*inverte_preto and abs(l2 - l1) == 1:
      
        # Checa se há uma peça do oponente na casa de destino
            if matriz_botoes[l2][c2].cget('image') not in ('pyimage9', 'pyimage10'):

            #verifica se a casa selecionada pertence ao tabuleiro
                if c2 not in (0, 5):
                # se a coluna final for 1 ou 4, invertemos o valor de inverte_preto 
                    if c2 in (1, 4):
                        inverte_preto = inverte_preto*-1
                        return 'valido'
                    return 'valido'
                

# implementando os movimentos com o peão branco e a variável global que inverte a direção dele
    else:
        direcao = -1

# movimento de andar uma casa
        if l2 == l1 and c2 == c1 + direcao*inverte_branco:
           
    # verifica se a casa da frente é preta ou branca
            if matriz_botoes[l2][c2].cget('image') in ('pyimage9', 'pyimage10'):
                
        # se a coluna final for 1 ou 4, invertemos o valor de inverte_branco                
                if c2 in (1, 4):
                    inverte_branco = inverte_branco*-1
                    return 'valido'
                return 'valido'
         
# Captura na diagonal
        if c2 == c1 + direcao*inverte_branco and abs(l2 - l1) == 1:
            
        # Checa se há uma peça do oponente na casa de destino
            if matriz_botoes[l2][c2].cget('image') not in ('pyimage9', 'pyimage10'):
            #verifica se a casa selecionada pertence ao tabuleiro
                if c2 not in (0, 5):
                # se a coluna final for 1 ou 4, invertemos o valor de inverte_branco                     
                    if c2 in (1, 4):
                        inverte_branco = inverte_branco*-1
                        return 'valido'
                    return 'valido'    
        
# Se nenhuma das condições foi atendida, o movimento é inválido
    print('movimento inválido')
    return 'invalido'

#----------------------------------------------------------------------------------------------------

# MOVIMENTAÇÃO DOS CAVALOS

def mover_cavalo(l1, c1, l2, c2):
  
    final = (l2,c2)
    movimentos_possiveis = []

# Definindo as possíveis direções do cavalo e armazenando no vetor movimentos_possiveis
    
    direcoes = [(2, 1), (2, -1), (-2, 1), (-2, -1),(1, 2), (1, -2), (-1, 2), (-1, -2)]
    
    for direcao in direcoes:
        nova_linha = l1 + direcao[0]
        nova_coluna = c1 + direcao[1]
        
        if 0 <= nova_linha <= 3 and 1 <= nova_coluna <= 4:
            movimentos_possiveis.append((nova_linha, nova_coluna))

# Verificando se a nova posição está dentro do tabuleiro    
    if final in movimentos_possiveis:
        #print('movimento valido')
        return 'valido'
   
    print('movimento inválido, tente novamente')
    return 'invalido'

#----------------------------------------------------------------------------------------------------

# IMPEDINDO AS PEÇAS DA MESMA COR DE SE MATAREM

#checamos se as duas peças selecionadas pertancem a mesma cor, se forem o movimento é inválido

def captura():

    if pecas[0] in ('pyimage1','pyimage2','pyimage3','pyimage4') and pecas[1] in ('pyimage1','pyimage2','pyimage3','pyimage4'):
        print('as peças selecionadas pertencem ao mesmo jogador')
        return 'invalido'
    if pecas[0] in ('pyimage5','pyimage6','pyimage7','pyimage8') and pecas[1] in ('pyimage5','pyimage6','pyimage7','pyimage8'):
        print('as peças selecionadas pertencem ao mesmo jogador')
        return 'invalido'
    return 'valido'    

#----------------------------------------------------------------------------------------------------

# DEFININDO A VEZ DOS JOGADORES

# o jogo começa com o jogador de peças pretas
# a variável marcador começa como 1, e cada vez que uma jogada for execultada ela será invertida
# marcador = 1

def vez():
    if pecas[0] in ('pyimage1','pyimage2','pyimage3','pyimage4') and marcador == 1:
        return 'valido'
    if pecas[0] in ('pyimage5','pyimage6','pyimage7','pyimage8') and marcador == -1:
        return 'valido'
    return 'invalido'


# CHECAR VENCEDOR (LINHAS, COLUNAS E DIAGONAIS)--------------------------------------------------------

# ganhador = None 

def checar_ganhador():

    global ganhador
    cont_linha = 0
    cont_linha2 = 0
    cont_coluna = 0
    cont_coluna2 = 0
    cont_diagonal = 0
    cont_diagonal1 = 0

# checagem das linhas-------------------------------------------------------------------------------    
    for l in range (4):
        for c in range (1,5):

        # contagem das peças pretas na linha
            if matriz_botoes[l][c].cget('image') in ('pyimage1','pyimage2','pyimage3','pyimage4'):
                cont_linha += 1
                if cont_linha == 4:
                    ganhador = 'preto'
                    mostrar_vencedor('PRETAS')
                    print('O jogador das peças pretas venceu o jogo')
                    return

        # contagem das peças brancas na linha
            if matriz_botoes[l][c].cget('image') in ('pyimage5','pyimage6','pyimage7','pyimage8'):
                cont_linha2 += 1
                if cont_linha2 == 4:
                    ganhador = 'branco'
                    mostrar_vencedor('BRANCAS')
                    print('O jogador das peças brancas venceu o jogo')  
                    return      
        cont_linha = 0
        cont_linha2 = 0

# checagem das colunas-------------------------------------------------------------------------------    

    for c in range (1, 5):
        for l in range (4):
        
        # contagem das peças pretas na coluna
            if matriz_botoes[l][c].cget('image') in ('pyimage1','pyimage2','pyimage3','pyimage4'):
                cont_coluna += 1
                if cont_coluna == 4:
                    ganhador = 'preto'
                    mostrar_vencedor('PRETAS')
                    print('O jogador das peças pretas venceu o jogo')
                    return

        # contagem das peças brancas na coluna
            if matriz_botoes[l][c].cget('image') in ('pyimage5','pyimage6','pyimage7','pyimage8'):
                cont_coluna2 += 1
                if cont_coluna2 == 4:
                    ganhador = 'branco'
                    mostrar_vencedor('BRANCAS')
                    print('O jogador das peças brancas venceu o jogo') 
                    return       
        cont_coluna = 0
        cont_coluna2 = 0           

# checagem das diagonais------------------------------------------------------------------------------

# DIAGONAL 1
    
    c = 1
    for l in range (4):

    # contagem de peças pretas na diagonal 1
        if matriz_botoes[l][c].cget('image') in ('pyimage1','pyimage2','pyimage3','pyimage4'):
            cont_diagonal +=1
            if cont_diagonal == 4:
                ganhador = 'preto'
                mostrar_vencedor('PRETAS')
                print('O jogador das peças pretas venceu o jogo')
                return
    # contagem de peças brancas na diagonal 1
        if matriz_botoes[l][c].cget('image') in ('pyimage5','pyimage6','pyimage7','pyimage8'):
            cont_diagonal1 +=1
            if cont_diagonal1 == 4:
                ganhador = 'branco'
                mostrar_vencedor('BRANCAS')
                print('O jogador das peças brancas venceu o jogo')
                return
        c+=1

    cont_diagonal = 0
    cont_diagonal1 = 0


# DIAGONAL 2

    c = 4
    for l in range (4):

    # contagem de peças pretas na diagonal 2
        if matriz_botoes[l][c].cget('image') in ('pyimage1','pyimage2','pyimage3','pyimage4'):
            cont_diagonal +=1
            if cont_diagonal == 4:
                ganhador = 'preto'
                mostrar_vencedor('PRETAS')
                print('O jogador das peças pretas venceu o jogo')
                return
    # contagem de peças brancas na diagonal 2
        if matriz_botoes[l][c].cget('image') in ('pyimage5','pyimage6','pyimage7','pyimage8'):
            cont_diagonal1 +=1
            if cont_diagonal1 == 4:
                ganhador = 'branco'
                mostrar_vencedor('BRANCAS')
                print('O jogador das peças brancas venceu o jogo')
                return
        c+=-1

    cont_diagonal = 0
    cont_diagonal1 = 0


# CRIANDO A BARRA DE MENUS ---------------------------------------------------------------------------

barraDeMenus = Menu(app)

# adicionando comandos ao menu
barraDeMenus.add_command(label="Regras do jogo ", command=mostrar_regras)
barraDeMenus.add_command(label=" Reniciar ", command=criar_tabuleiro)
barraDeMenus.add_command(label=" Fechar", command=app.quit)

#adicionando a configuração do menu no App
app.config(menu=barraDeMenus)

# INICIAR O JOGO----------------------------------------------------------------------------------------

criar_tabuleiro()



app.mainloop()

