import pygame
import random

pygame.init()

# ================= CONFIG =================
LARGURA = 900
ALTURA = 900
TAM = 75

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Detetive Sherlock")

fonte = pygame.font.SysFont(None, 20)

BRANCO = (255,255,255)
PRETO = (0,0,0)
AZUL = (0,0,255)
VERDE = (0,200,0)

# ================= MAPA =================
mapa = [
["sherlock","rua","rua","farmacia","rua","rua","bar","rua","rua","teatro","rua","rua"],
["rua","rua","rua","rua","rua","rua","rua","rua","rua","rua","rua","rua"],
["rua","parque","rua","rua","rua","museu","rua","rua","rua","rua","livraria","rua"],
["rua","rua","rua","rua","rua","rua","rua","rua","rua","rua","rua","rua"],
["rua","rua","chaveiro","rua","rua","rua","charutaria","rua","rua","rua","rua","rua"],
["rua","rua","rua","rua","rua","rua","rua","rua","rua","rua","rua","rua"],
["rua","barcos","rua","rua","rua","rua","rua","rua","hotel","rua","rua","rua"]
]
# ================= JOGADOR =================
player_x = 0
player_y = 0
movimentos_restantes = 0

# ================= LIVRO =================
livro_pistas = []

# ================= CASO =================
caso = {
"assassino":"gerente",
"arma":"veneno",
"local":"hotel",

"pistas":[
{"local":"farmacia","texto":"Alguém comprou veneno.","tipo":"verdadeira"},
{"local":"hotel","texto":"A vítima discutiu com o gerente.","tipo":"verdadeira"},
{"local":"livraria","texto":"Carta falando de encontro no hotel.","tipo":"verdadeira"},
{"local":"bar","texto":"A vítima parecia com medo.","tipo":"verdadeira"},
{"local":"chaveiro","texto":"Uma chave foi copiada.","tipo":"verdadeira"},
{"local":"charutaria","texto":"O gerente esteve aqui.","tipo":"verdadeira"},
{"local":"museu","texto":"O gerente foi visto perto do hotel.","tipo":"verdadeira"},

{"local":"teatro","texto":"Um homem estranho foi visto.","tipo":"falsa"},
{"local":"parque","texto":"Pegadas grandes no chão.","tipo":"falsa"},
{"local":"barcos","texto":"Alguém fugiu de barco.","tipo":"falsa"},
{"local":"livraria","texto":"Livro fala de faca.","tipo":"falsa"},
{"local":"bar","texto":"Uma mulher correndo.","tipo":"falsa"},

{"local":"parque","texto":"Crianças brincando.","tipo":"inutil"},
{"local":"museu","texto":"Museu fechado.","tipo":"inutil"},
{"local":"charutaria","texto":"Tempo estranho hoje.","tipo":"inutil"},
]
}

# ================= FUNÇÕES =================

def jogar_dado():
    return random.randint(1,6)

def obter_pista(local):
    pistas_local = []

    for p in caso["pistas"]:
        if p["local"] == local:
            pistas_local.append(p)

    if pistas_local:
        pista = random.choice(pistas_local)

        if pista["texto"] not in livro_pistas:
            livro_pistas.append(pista["texto"])

        print("\nPISTA:", pista["texto"])

def mover(dx, dy):
    global player_x, player_y, movimentos_restantes

    if movimentos_restantes <= 0:
        return

    nx = player_x + dx
    ny = player_y + dy

    if 0 <= nx < len(mapa[0]) and 0 <= ny < len(mapa):
        player_x = nx
        player_y = ny
        movimentos_restantes -= 1

        local = mapa[player_y][player_x]
        print("Local:", local)

        if local != "rua" and local != "sherlock":
            obter_pista(local)

def desenhar_mapa():
    for y in range(len(mapa)):
        for x in range(len(mapa[y])):

            rect = pygame.Rect(x*TAM,y*TAM,TAM,TAM)
            local = mapa[y][x]

            if local == "rua":
                pygame.draw.rect(tela, (50,50,50), rect)
            else:
                pygame.draw.rect(tela, (0,150,0), rect)

                texto = fonte.render(local, True, PRETO)
                tela.blit(texto,(x*TAM+5,y*TAM+5))

            pygame.draw.rect(tela, BRANCO, rect, 1)


def desenhar_player():
    pygame.draw.circle(
        tela,
        AZUL,
        (player_x*TAM+TAM//2, player_y*TAM+TAM//2),
        15
    )

def mostrar_livro():
    print("\n=== LIVRO DE PISTAS ===")
    for p in livro_pistas:
        print("-", p)

def acusar():
    print("\n=== ACUSAÇÃO ===")
    a = input("Quem matou? ")
    b = input("Arma? ")
    c = input("Local? ")

    if (a.strip().lower(), b.strip().lower(), c.strip().lower()) == (
            caso["assassino"].strip().lower(),
            caso["arma"].strip().lower(),
            caso["local"].strip().lower()
        ):
        print('Voce acertou')
    else:
        print("ERROU!")

# ================= LOOP =================

rodando = True

print("Pressione ESPAÇO para jogar o dado")
print("L = ver pistas | F = acusar")

while rodando:
    tela.fill(PRETO)

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            rodando = False

        if e.type == pygame.KEYDOWN:

            if e.key == pygame.K_SPACE:
                movimentos_restantes = jogar_dado()
                print("\nDado:", movimentos_restantes)

            if e.key == pygame.K_RIGHT:
                mover(1,0)

            if e.key == pygame.K_LEFT:
                mover(-1,0)

            if e.key == pygame.K_UP:
                mover(0,-1)

            if e.key == pygame.K_DOWN:
                mover(0,1)

            if e.key == pygame.K_l:
                mostrar_livro()

            if e.key == pygame.K_f:
                acusar()

    desenhar_mapa()
    desenhar_player()

    pygame.display.update()

pygame.quit()