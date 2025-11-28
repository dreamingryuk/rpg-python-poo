import random
import time
import os
from abc import ABC, abstractmethod

CLASSES_INFO = {
    "1": {
            "nome": "𝕸 𝖆𝖌𝖔", 
            "hp_base": 60,
            "atk_base": 25,
            "magicka_base": 95,
            "habilidade": "𝒫 𝔢𝔯𝔠𝔢𝔟𝔢 𝔣𝔬𝔫𝔱𝔢𝔰 𝔡𝔢 𝔪𝔞𝔤𝔦𝔠𝚔𝔞 𝔞̀ 𝔡𝔦𝔰𝔱𝔞𝔫𝔠𝔦𝔞."
        },

    "2": {
            "nome": "𝕺 𝖗𝖈",
            "hp_base": 95,
            "atk_base": 90,
            "magicka_base": 20,
            "habilidade": "𝔉 𝔦𝔠𝔞 𝔪𝔞𝔦𝔰 𝔞𝔤𝔯𝔢𝔰𝔰𝔦𝔳𝔬 𝔡𝔲𝔯𝔞𝔫𝔱𝔢 𝔞 𝔟𝔞𝔱𝔞𝔩𝔥𝔞"
        },

    "3": {
            "nome": "𝕲 𝖆𝖙𝖚𝖓𝖔",
            "hp_base": 60,
            "atk_base": 70,
            "magicka_base": 40,
            "habilidade": "𝔖 𝔢 𝔢𝔰𝔠𝔬𝔫𝔡𝔢 𝔡𝔢𝔫𝔱𝔯𝔢 𝔞𝔰 𝔰𝔬𝔪𝔟𝔯𝔞𝔰 𝔬𝔲 𝔞̀ 𝔫𝔬𝔦𝔱𝔢."
        },

    "4": {
            "nome": "𝕰 𝖑𝖋",
            "hp_base": 65,
            "atk_base": 50,
            "magicka_base": 75,
            "habilidade": "𝔈 𝔫𝔱𝔢𝔫𝔡𝔢 𝔣𝔞𝔠𝔦𝔩𝔪𝔢𝔫𝔱𝔢 𝔬𝔰 𝔞𝔫𝔦𝔪𝔞𝔦𝔰."
        },

    "5": {
        "nome": "𝕾 𝖆́𝖙𝖎𝖗",
        "hp_base": 55,
        "atk_base": 60,
        "magicka_base": 60,
        "habilidade": "ℭ 𝔬𝔫𝔣𝔲𝔫𝔡𝔢 𝔦𝔫𝔦𝔪𝔦𝔤𝔬𝔰 𝔠𝔬𝔪 𝔭𝔯𝔢𝔰𝔢𝔫𝔠̧𝔞 𝔢𝔫𝔦𝔤𝔪𝔞́𝔱𝔦𝔠𝔞"
        }
    }

MAX_HP_PLAYER = 60

def limpar_tela():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def esperar_usuario():
    input("\n𝒫 𝔯𝔦𝔪𝔞 𝔈 𝔫𝔱𝔢𝔯 𝔭𝔞𝔯𝔞 𝔠𝔬𝔫𝔱𝔦𝔫𝔲𝔞𝔯...")

def tempo_pausa(segundos=1):
    time.sleep(segundos)

def mostrar_logo():
    print("""𝔅 𝔢𝔪 𝔳𝔦𝔫𝔡𝔬(𝔞) 𝔞̀

 ██▒   █▓ ▄▄▄      ▓█████  ██▓     █     █░▓██   ██▓ ███▄    █ 
▓██░   █▒▒████▄    ▓█   ▀ ▓██▒    ▓█░ █ ░█░ ▒██  ██▒ ██ ▀█   █ 
 ▓██  █▒░▒██  ▀█▄  ▒███   ▒██░    ▒█░ █ ░█   ▒██ ██░▓██  ▀█ ██▒
  ▒██ █░░░██▄▄▄▄██ ▒▓█  ▄ ▒██░    ░█░ █ ░█   ░ ▐██▓░▓██▒  ▐▌██▒
   ▒▀█░   ▓█   ▓██▒░▒████▒░██████▒░░██▒██▓   ░ ██▒▓░▒██░   ▓██░
   ░ ▐░   ▒▒   ▓▒█░░░ ▒░ ░░ ▒░▓  ░░ ▓░▒ ▒     ██▒▒▒ ░ ▒░   ▒ ▒ 
   ░ ░░    ▒   ▒▒ ░ ░ ░  ░░ ░ ▒  ░  ▒ ░ ░   ▓██ ░▒░ ░ ░░   ░ ▒░
     ░░    ░   ▒      ░     ░ ░     ░   ░   ▒ ▒ ░░     ░   ░ ░ 
      ░        ░  ░   ░  ░    ░  ░    ░     ░ ░              ░ 
     ░                                      ░ ░                
    """)

class Item:
    def __init__(self, nome, usos_iniciais=0):
        self.nome = nome
        self.usos_restantes = usos_iniciais

    def __str__(self):
        return self.nome

    def usar(self):
        if self.usos_restantes > 0:
            self.usos_restantes -= 1
            return True
        return False

class Atributos:
    def __init__(self, hp, atk, magicka):
        self._hp = hp
        self._atk = atk
        self._magicka = magicka

    @property
    def hp(self):
        return self._hp
    
    @property
    def atk(self):
        return self._atk

    @property
    def magicka(self):
        return self._magicka

    def receber_dano(self, dano):
        self._hp -= dano
        if self._hp < 0:
            self._hp = 0

    def curar(self, cura):
        self._hp = min(self._hp + cura, MAX_HP_PLAYER)

    def gastar_magicka(self, custo):
        if self._magicka >= custo:
            self._magicka -= custo
            return True
        return False

    def modificar_atributo(self, atributo_nome, valor, operacao='set'):
        if atributo_nome == 'hp':
            if operacao == 'set': self._hp = valor
            elif operacao == 'add': self._hp += valor
            elif operacao == 'sub': self._hp -= valor
        elif atributo_nome == 'atk':
            if operacao == 'set': self._atk = valor
            elif operacao == 'add': self._atk += valor
            elif operacao == 'sub': self._atk -= valor
        elif atributo_nome == 'magicka':
            if operacao == 'set': self._magicka = valor
            elif operacao == 'add': self._magicka += valor
            elif operacao == 'sub': self._magicka -= valor
        else:
            raise ValueError(f"𝒜𝔱𝔯𝔦𝔟𝔲𝔱𝔬 '{atributo_nome}' 𝔡𝔢𝔰𝔠𝔬𝔫𝔥𝔢𝔠𝔦𝔡𝔬.")


class Personagem(ABC):
    def __init__(self, nome_jogador, classe_id):
        info = CLASSES_INFO[classe_id]
        self.nome_jogador = nome_jogador
        self.classe = info["nome"]
        self.habilidade = info["habilidade"]
        self.atributos = Atributos(info["hp_base"], info["atk_base"], info["magicka_base"])
        self.cidade = ""
        self.adjetivo = ""
        self.inventario = []

    @abstractmethod
    def configurar_personagem(self):
        pass
    
    def mostrar_status(self):
        print(f"ℭ𝔩𝔞𝔰𝔰𝔢 𝔢𝔰𝔠𝔬𝔩𝔥𝔦𝔡𝔞: {self.classe}")
        print(f"𝔥𝔭: {self.atributos.hp}")
        print(f"𝔞𝔱𝚔: {self.atributos.atk}")
        print(f"𝔪𝔞𝔤𝔦𝔠𝚔𝔞: {self.atributos.magicka}")
        print(f"𝔭𝔞𝔰𝔰: {self.habilidade}")

    def atacar(self):
        return int(self.atributos.atk * random.uniform(0.6, 1.0))
    
    def receber_dano(self, dano):
        self.atributos.receber_dano(dano)

class Mago(Personagem):
    def __init__(self, nome_jogador, classe_id="1"):
        super().__init__(nome_jogador, classe_id)
        self.configurar_personagem()

    def configurar_personagem(self):
        self.cidade = "𝓥𝖊𝖑𝖒𝖔𝖗𝖆"
        self.adjetivo = "𝕸 𝖊𝖉𝖔"
        self.inventario = [
            Item("ℭ𝔞𝔧𝔞𝔡𝔬 𝔡𝔢 ℜ 𝔲𝔫𝔞𝔰"),
            Item("𝒜 𝔫𝔢𝔩 𝔡𝔢 𝔉𝔬𝔠𝔬"),
            Item("𝔗𝔬𝔪𝔬 𝒜𝔯𝔠𝔞𝔫𝔬", usos_iniciais=3)
        ]
        self.atributos.modificar_atributo('magicka', 35, 'sub')
        self.atributos.modificar_atributo('atk', 35, 'add')
    
class Orc(Personagem):
    def __init__(self, nome_jogador, classe_id="2"):
        super().__init__(nome_jogador, classe_id)
        self.configurar_personagem()

    def configurar_personagem(self):
        self.cidade = "𝕯 𝖗𝖆𝖐𝖙𝖍𝖚̂𝖓"
        self.adjetivo = "𝕿𝖔𝖗𝖒𝖊𝖓𝖙𝖔"
        self.inventario = [
            Item("𝔈 𝔰𝔭𝔞𝔡𝔞 𝔡𝔢 𝒫 𝔢𝔡𝔯𝔞 𝔑 𝔢𝔤𝔯𝔞"),
            Item("𝔅 𝔯𝔞𝔠𝔢𝔩𝔢𝔱𝔢 𝔡𝔢 𝔉𝔢𝔯𝔯𝔬"),
            Item("𝒜 𝔪𝔲𝔩𝔢𝔱𝔬 𝔡𝔢 𝔖 𝔞𝔫𝔤𝔲𝔢", usos_iniciais=3)
        ]
        self.atributos.modificar_atributo('hp', 35, 'sub')
        self.atributos.modificar_atributo('magicka', 40, 'add')
        self.atributos.modificar_atributo('atk', 30, 'sub')

class Gatuno(Personagem):
    def __init__(self, nome_jogador, classe_id="3"):
        super().__init__(nome_jogador, classe_id)
        self.configurar_personagem()

    def configurar_personagem(self):
        self.cidade = "𝓐𝖚𝖗𝖊𝖛𝖎𝖆"
        self.adjetivo = "𝓐 𝖒𝖔𝖗"
        self.inventario = [
            Item("𝒫 𝔲𝔫𝔥𝔞𝔩 ℭ 𝔲𝔯𝔳𝔬"),
            Item("𝔊 𝔞𝔫𝔠𝔥𝔬 𝔡𝔢 𝔈 𝔰𝔠𝔞𝔩𝔞𝔡𝔞"),
            Item("𝒜 𝔪𝔭𝔬𝔩𝔞 𝔡𝔢 𝒱𝔢𝔫𝔢𝔫𝔬", usos_iniciais=3)
        ]
        self.atributos.modificar_atributo('atk', 10, 'sub')
        self.atributos.modificar_atributo('magicka', 20, 'add')

class Elf(Personagem):
    def __init__(self, nome_jogador, classe_id="4"):
        super().__init__(nome_jogador, classe_id)
        self.configurar_personagem()

    def configurar_personagem(self):
        self.cidade = "𝕱𝖊𝖑𝖉𝖊𝖗𝖎𝖘"
        self.adjetivo = "𝕾 𝖎𝖩𝖊̂𝖓𝖈𝖎𝖔"
        self.inventario = [
            Item("𝒜 𝔡𝔞𝔤𝔞 𝔡𝔢 ℭ𝔯𝔦𝔰𝔱𝔞𝔩 𝒱𝔢𝔯𝔡𝔢"),
            Item("𝔈 𝔰𝔰𝔢̂𝔫𝔠𝔦𝔞 𝔡𝔢 𝔉𝔩𝔬𝔯𝔢𝔰𝔱𝔞"),
            Item("𝔅 𝔬𝔱𝔞𝔰 𝔖 𝔦𝔩𝔢𝔫𝔠𝔦𝔬𝔰𝔞𝔰", usos_iniciais=3)
        ]
        self.atributos.modificar_atributo('magicka', 15, 'sub')
        self.atributos.modificar_atributo('atk', 10, 'add')
        self.atributos.modificar_atributo('hp', 5, 'sub')

class Satir(Personagem):
    def __init__(self, nome_jogador, classe_id="5"):
        super().__init__(nome_jogador, classe_id)
        self.configurar_personagem()

    def configurar_personagem(self):
        self.cidade = "𝕹 𝖔𝖈𝖙𝖊𝖑𝖑𝖆"
        self.adjetivo = "𝕮𝖆𝖔𝖘"
        self.inventario = [
            Item("𝔉 𝔩𝔞𝔲𝔱𝔞 𝔡𝔢 𝔈 𝔫𝔠𝔞𝔫𝔱𝔞𝔪𝔢𝔫𝔱𝔬"),
            Item("𝔈 𝔰𝔰𝔢̂𝔫𝔠𝔦𝔞 𝔡𝔢 ℭ 𝔬𝔫𝔣𝔲𝔰𝔞̃𝔬"),
            Item("𝒱𝔦𝔫𝔥𝔬 𝒜 𝔫𝔱𝔦𝔤𝔬", usos_iniciais=3)
        ]
        self.atributos.modificar_atributo('hp', 5, 'add')

class Inimigo:
    def __init__(self, nome, hp, atk):
        self.nome = nome
        self.hp = hp
        self.atk = atk

    def atacar(self):
        return int(self.atk * random.uniform(0.6, 1.0))
    
    def receber_dano(self, dano):
        self.hp -= dano
        if self.hp < 0:
            self.hp = 0

class Jogo:
    def __init__(self):
        self.jogador = None
        self.classe_id = None
        self.fabrica_personagens = {
            "1": Mago, "2": Orc, "3": Gatuno, "4": Elf, "5": Satir
        }

    def _escolher_classe(self):
        while True:
            entrada = input("\n𝒫 𝔯𝔦𝔪𝔞 𝔬 𝔫𝔲𝔪𝔢𝔯𝔬 𝔡𝔞 𝔠𝔩𝔞𝔰𝔰𝔢 𝔢𝔰𝔠𝔬𝔩𝔥𝔦𝔡𝔞 \n(𝔰𝔢𝔤𝔲𝔦𝔡𝔬 𝔡𝔢 '𝔇' 𝔰𝔢 𝔮𝔲𝔦𝔰𝔢𝔯𝔢𝔰 𝔳𝔢𝔯 𝔡𝔢𝔱𝔞𝔩𝔥𝔢𝔰). ").strip().upper()
            classe_id = entrada[:1]
            mostrar_detalhe_antes = entrada.endswith("D")

            if classe_id in CLASSES_INFO:
                if mostrar_detalhe_antes:
                    info = CLASSES_INFO[classe_id]
                    print(f"\nℭ𝔩𝔞𝔰𝔰𝔢 𝔢𝔰𝔠𝔬𝔩𝔥𝔦𝔡𝔞: {info['nome']}")
                    print(f"𝔥𝔭: {info['hp_base']}")
                    print(f"𝔞𝔱𝚔: {info['atk_base']}")
                    print(f"𝔪𝔞𝔤𝔦𝔠𝚔𝔞: {info['magicka_base']}")
                    print(f"𝔭𝔞𝔰𝔰: {info['habilidade']}")
                    continue
                
                nome_classe = CLASSES_INFO[classe_id]["nome"]
                resposta = input(f"\nℭ 𝔬𝔫𝔣𝔦𝔯𝔪𝔞𝔯 𝔠𝔩𝔞𝔰𝔰𝔢 {nome_classe}?").strip()
                if resposta == "":
                    return classe_id
                
            else:
                print("ℭ𝔩𝔞𝔰𝔰𝔢 𝔦𝔫𝔳𝔞́𝔩𝔦𝔡𝔞.")

    def _mostrar_opcoes(self):
        print("""\n𝔈𝔰𝔠𝔬𝔩𝔥𝔢 𝔞 𝔱𝔲𝔞 𝔠𝔩𝔞𝔰𝔰𝔢 𝔭𝔞𝔯𝔞 𝔢𝔫𝔱𝔯𝔞𝔯 𝔫𝔬 𝔯𝔢𝔦𝔫𝔬 𝔡𝔢 𝐕 𝐚𝐞𝐥𝐰𝐲𝐧:  
                
    𝟷 - 𝕸 𝖆𝖌𝖔
    𝟸 - 𝕺 𝖗𝖈
    𝟹 - 𝕲 𝖆𝖙𝖚𝖓𝖔
    𝟺 - 𝕰 𝖑𝖋
    𝟻 - 𝕾 𝖆́𝖙𝖎𝖗""")

    def _obter_nome_jogador(self):
        classe = self.jogador.classe
        nome = input(f"\n𝕼𝖚𝖆𝖑 𝖊́ 𝖔 𝖓𝖔𝖒𝖊 𝖉𝖔 {classe}? ").strip()
        self.jogador.nome_jogador = nome
    
    def _criar_personagem(self):
        self._mostrar_opcoes()
        self.classe_id = self._escolher_classe()
        
        self.jogador = self.fabrica_personagens[self.classe_id](None, self.classe_id) 
        self._obter_nome_jogador()
        
        self.jogador.mostrar_status()

    def _executar_primeira_batalha(self):
        p = self.jogador
        
        removido = CLASSES_INFO[self.classe_id]["hp_base"] - p.atributos.hp
        atributo_nome = '𝔥𝔭'
        if self.classe_id == '1' or self.classe_id == '4' or self.classe_id == '5':
            removido = CLASSES_INFO[self.classe_id]["magicka_base"] - p.atributos.magicka
            atributo_nome = '𝔪𝔞𝔤𝔦𝔠𝚔𝔞'
        elif self.classe_id == '3':
            removido = CLASSES_INFO[self.classe_id]["atk_base"] - p.atributos.atk
            atributo_nome = '𝔞𝔱𝚔'
        
        atributo_restante = CLASSES_INFO[self.classe_id][f"{atributo_nome.replace('𝔥𝔭', 'hp').replace('𝔞𝔱𝚔', 'atk').replace('𝔪𝔞𝔤𝔦𝔠𝚔𝔞', 'magicka')}_base"] - abs(removido)

        slime = Inimigo("𝔖 𝔩𝔦𝔪𝔢", 10, 0)

        print("\n\n✦•·························• ✦ •····························•✦")
        print(f"'{p.nome_jogador}', 𝔬 {p.classe}, 𝔞𝔠𝔬𝔯𝔡𝔞 𝔢𝔪 {p.cidade}, 𝔞 𝔠𝔦𝔡𝔞𝔡𝔢 𝔡𝔬 {p.adjetivo}.")
        tempo_pausa()
        print(f"ℭ 𝔞𝔯𝔯𝔢𝔤𝔞𝔰 𝔠𝔬𝔫𝔰𝔦𝔤𝔬: \n{p.inventario[0]}, \n{p.inventario[1]}, \n{p.inventario[2]}.")
        esperar_usuario()

        print("𝒫 𝔞𝔯𝔢𝔠𝔢𝔰 𝔠𝔞𝔫𝔰𝔞𝔡𝔬...\n...")
        tempo_pausa()
        print("𝔭𝔢𝔯𝔪𝔞𝔫𝔢𝔠𝔢𝔰 𝔰𝔬𝔫𝔬𝔩𝔢𝔫𝔱𝔬 𝔭𝔬𝔯 𝔲𝔪 𝔱𝔢𝔪𝔭𝔬.")
        tempo_pausa()
        print("𝔇 𝔢𝔠𝔦𝔡𝔢𝔰 𝔠𝔬𝔪𝔢𝔠̧𝔞𝔯 𝔞 𝔞𝔫𝔡𝔞𝔯 𝔞𝔱𝔢́ 𝔞𝔠𝔥𝔞𝔯 𝔞𝔩𝔤𝔲𝔢́𝔪...")
        tempo_pausa()
        print(f"𝔈 𝔫𝔠𝔬𝔫𝔱𝔯𝔞𝔰 𝔲𝔪 𝔭𝔢𝔮𝔲𝔢𝔫𝔬 {slime.nome} 𝔠𝔬𝔪 {slime.hp} 𝔡𝔢 𝔥𝔭.")
        tempo_pausa()
        print(f"𝔖 𝔞𝔠𝔞 𝔱𝔢𝔲 '{p.inventario[0]}'")
        tempo_pausa()
        print("𝔢 𝔢𝔰𝔭𝔢𝔯𝔞𝔰 𝔬 𝔭𝔯𝔦𝔪𝔢𝔦𝔯𝔬 𝔪 𝔬𝔳𝔦𝔪𝔢𝔫𝔱𝔬 𝔡𝔞 𝔠𝔯𝔦𝔞𝔱𝔲𝔯𝔞.")
        tempo_pausa()
        print(f"𝔒 𝔰𝔩𝔦𝔪𝔢 𝔞𝔱𝔞𝔠𝔞-𝔱𝔢, 𝔯𝔢𝔪𝔬𝔳𝔢𝔫𝔡𝔬 '{abs(removido)}' 𝔡𝔬 𝔱𝔢𝔲 '{atributo_nome}'.")
        tempo_pausa()
        print(f"ℜ 𝔢𝔰𝔱𝔞-𝔱𝔢 '{atributo_restante}' 𝔡𝔢 '{atributo_nome}'")
        esperar_usuario()

        while slime.hp > 0:
            dano = p.atacar()
            slime.receber_dano(dano)
            print(f"\n'{p.nome_jogador}' 𝔞𝔱𝔞𝔠𝔞𝔰 𝔠𝔬𝔪 '{p.inventario[0]}'. ℭ 𝔞𝔲𝔰𝔞𝔫𝔡𝔬 {dano} 𝔡𝔞𝔫𝔬.")
            tempo_pausa()

            if slime.hp <= 0:
                print("𝔒 𝔖 𝔩𝔦𝔪𝔢 𝔢𝔰𝔱𝔯𝔢𝔭𝔬𝔲 𝔢𝔪 𝔲𝔪𝔞 𝔭𝔬𝔠̧𝔞 𝔤𝔬𝔬𝔢𝔫𝔱𝔞.")
                tempo_pausa()
                break

            print(f"𝔒 {slime.nome} 𝔱𝔢𝔫𝔱𝔞 𝔠𝔬𝔫𝔱𝔯𝔞-𝔞𝔱𝔞𝔠𝔞𝔯")
            tempo_pausa()
            print(f"𝔐 𝔞𝔰 '{p.nome_jogador}' 𝔡𝔢𝔰𝔳𝔦𝔞𝔰 𝔠𝔬𝔪 𝔣𝔞𝔠𝔦𝔩𝔦𝔡𝔞𝔡𝔢.")
            tempo_pausa()

        print(f"'{p.nome_jogador}' 𝔳𝔢𝔫𝔠𝔢𝔰𝔱𝔢 𝔞 𝔟𝔞𝔱𝔞𝔩𝔥𝔞!")
        tempo_pausa()
        print(f"𝔘 𝔪 𝔦𝔫𝔦́𝔠𝔦𝔬 𝔤𝔩𝔬𝔯𝔦𝔬𝔰𝔬 𝔢𝔪 '{p.cidade}'!")
        esperar_usuario()

    def _executar_segunda_batalha(self):
        p = self.jogador
        feiticeiro = Inimigo("𝔉𝔢𝔦𝔱𝔦𝔠𝔢𝔦𝔯𝔬", 50, 15)
        
        adicionado = p.atributos.magicka - CLASSES_INFO[self.classe_id]["magicka_base"]
        atributo_nome = '𝔪𝔞𝔤𝔦𝔠𝚔𝔞'
        if self.classe_id == '1' or self.classe_id == '4':
            adicionado = p.atributos.atk - CLASSES_INFO[self.classe_id]["atk_base"]
            atributo_nome = '𝔞𝔱𝚔'
        elif self.classe_id == '5':
            adicionado = p.atributos.hp - CLASSES_INFO[self.classe_id]["hp_base"]
            atributo_nome = '𝔥𝔭'
            
        atributo_adicionado_valor = p.atributos.magicka
        if atributo_nome == '𝔞𝔱𝚔': atributo_adicionado_valor = p.atributos.atk
        if atributo_nome == '𝔥𝔭': atributo_adicionado_valor = p.atributos.hp


        print(f"\n𝒜𝔭𝔬́𝔰 𝔳𝔢𝔫𝔠𝔢𝔯 𝔬 𝔰𝔩𝔦𝔪𝔢 𝔢𝔪 '{p.cidade}', 𝔯𝔢𝔰𝔬𝔩𝔳𝔢𝔰 𝔭𝔞𝔯𝔱𝔦𝔯")
        tempo_pausa()
        print("𝔭𝔞𝔯𝔞 𝔲𝔪𝔞 𝔫𝔬𝔳𝔞 𝔞𝔳𝔢𝔫𝔱𝔲𝔯𝔞")
        tempo_pausa()
        print("𝒫𝔢𝔤𝔞 𝔱𝔲𝔞𝔰 𝔠𝔬𝔦𝔰𝔞𝔰 𝔢 𝔭𝔞𝔯𝔱𝔢 𝔭𝔞𝔯𝔞 𝔞 𝔠𝔞𝔭𝔦𝔱𝔞𝔩, 𝒱𝔞𝔢𝔩𝔤𝔞𝔯𝔡.")
        tempo_pausa()
        print("𝔈́ 𝔰 𝔟𝔢𝔪 𝔯𝔢𝔠𝔢𝔟𝔦𝔡𝔬, 𝔠𝔬𝔪 𝔥𝔬𝔰𝔭𝔢𝔡𝔞𝔤𝔢𝔪 𝔢 𝔠𝔬𝔪𝔦𝔡𝔞.")
        tempo_pausa()
        print("𝔈 𝔪 𝔲𝔪𝔞 𝔫𝔬𝔦𝔱𝔢, 𝔡𝔢 𝔡𝔢𝔰𝔠𝔞𝔫𝔰𝔬, 𝔯𝔢𝔰𝔬𝔩𝔳𝔢𝔰 𝔟𝔢𝔟𝔢𝔯")
        tempo_pausa()
        print("𝔫𝔬 ℭ 𝔬𝔯𝔞𝔠̧𝔞̃𝔬 𝔡𝔬 𝔊 𝔯𝔦𝔣𝔬, 𝔞 𝔱𝔞𝔳𝔢𝔯𝔫𝔞")
        tempo_pausa()
        print("𝔪𝔞𝔦𝔰 𝔣𝔞𝔪𝔬𝔰𝔞 𝔡𝔞 𝔠𝔦𝔡𝔞𝔡𝔢.")
        tempo_pausa()
        print("𝔘 𝔪 𝔉𝔢𝔦𝔱𝔦𝔠𝔢𝔦𝔯𝔬, 𝔮𝔲𝔢 𝔱𝔞𝔪𝔟𝔢́𝔪 𝔟𝔢𝔟𝔢, 𝔡𝔦𝔰𝔠𝔲𝔱𝔢 𝔠𝔬𝔫𝔱𝔦𝔤𝔬")
        tempo_pausa()
        print("𝔢 𝔩𝔞𝔫𝔠̧𝔞-𝔱𝔢 𝔲𝔪 𝔣𝔢𝔦𝔱𝔦𝔠̧𝔬.")
        tempo_pausa()
        print(f"ℭ 𝔬𝔫𝔰𝔢𝔤𝔲𝔢𝔰 𝔟𝔩𝔬𝔮𝔲𝔢𝔞́-𝔩𝔬 𝔠𝔬𝔪 𝔱𝔢𝔲 '{p.inventario[1]}'\n")
        tempo_pausa()

        print("✦•·························• ✦ •····························•✦")
        while feiticeiro.hp > 0:
            print(f"𝔉𝔢𝔦𝔱𝔦𝔠𝔢𝔦𝔯𝔬 𝔥𝔭: '{feiticeiro.hp}'")
            acao = input("𝒪 𝔮𝔲𝔢 𝔣𝔞𝔯𝔞́𝔰? [𝔞𝔱𝚔/𝔡𝔢𝔣]: ").strip().lower()
            
            if acao == "def":
                print("\n𝒯𝔲 𝔱𝔞𝔫𝔤𝔢𝔰 𝔱𝔲𝔞 𝔡𝔢𝔣𝔢𝔰𝔞. 𝔒 𝔣𝔢𝔦𝔱𝔦𝔠𝔢𝔦𝔯𝔬 𝔫𝔞̃𝔬 𝔱𝔢 𝔞𝔣𝔢𝔱𝔞.")
            elif acao == "atk":
                dano = p.atacar()
                feiticeiro.receber_dano(dano)
                print(f"\n𝒜𝔱𝔞𝔠𝔞𝔰 𝔠𝔬𝔪 '{p.inventario[0]}'.")
                tempo_pausa()
                print(f"ℭ 𝔞𝔲𝔰𝔞𝔰 '{dano}' 𝔡𝔢 𝔡𝔞𝔫𝔬.")
                tempo_pausa()
                if feiticeiro.hp > 0:
                    print("𝔈 𝔩𝔢 𝔯𝔢𝔠𝔲𝔞, 𝔪𝔞𝔰 𝔩𝔞𝔫𝔠̧𝔞 𝔲𝔪 𝔫𝔬𝔳𝔬 𝔣𝔢𝔦𝔱𝔦𝔠̧𝔬")
                    tempo_pausa()
                    print("𝔢𝔪 𝔱𝔲𝔞 𝔡𝔦𝔯𝔢𝔠̧𝔞̃𝔬!")
                    tempo_pausa()
                    print("𝔒 𝔣𝔢𝔦𝔱𝔦𝔠̧𝔬 𝔢𝔵𝔭𝔩𝔬𝔡𝔢 𝔢 𝔫𝔞̃𝔬 𝔱𝔢 𝔞𝔠𝔢𝔯𝔱𝔞 𝔞𝔱𝔦𝔳𝔞𝔪𝔢𝔫𝔱𝔢.")
            else:
                print("𝒜𝔠̧𝔞̃𝔬 𝔦𝔫𝔳𝔞́𝔩𝔦𝔡𝔞. 𝔈𝔰𝔠𝔯𝔢𝔳𝔢 '𝔞𝔱𝚔' 𝔬𝔲 '𝔡𝔢𝔣'.\n")
                continue
            tempo_pausa(1)

        print("✦•·························• ✦ •····························•✦")
        print("𝔒 𝔉𝔢𝔦𝔱𝔦𝔠𝔢𝔦𝔯𝔬 𝔢𝔰𝔱𝔞́ 𝔠𝔞𝔦𝔡𝔬, 𝔰𝔲𝔞𝔰 𝔯𝔬𝔲𝔭𝔞𝔰 𝔢𝔰𝔱𝔞̃𝔬 𝔮𝔲𝔢𝔦𝔪𝔞𝔡𝔞𝔰.")
        tempo_pausa()
        print("𝒯 𝔬𝔡𝔬𝔰 𝔬𝔩𝔥𝔞𝔪 𝔢𝔪 𝔰𝔦𝔩𝔢̂𝔫𝔠𝔦𝔬.")
        tempo_pausa()
        print("𝔐 𝔞𝔰 𝔲𝔪𝔞 𝔳𝔬𝔷 𝔤𝔯𝔦𝔱𝔞: “𝑬𝔰𝔰𝔢 𝔣𝔬𝔦 𝔲𝔪  𝔡𝔲𝔢𝔩𝔬 𝔧𝔲𝔰𝔱𝔬!”")
        tempo_pausa()
        print(f"- '3 𝔳𝔦𝔳𝔞𝔰 𝔭𝔞𝔯𝔞 '{p.nome_jogador}!''")
        tempo_pausa()
        print("- '𝒱ℐ𝒱𝒜!'")
        tempo_pausa()
        print("- '𝒱ℐ𝒱𝒜!'")
        tempo_pausa()
        print("- '𝒱ℐ𝒱𝒜!'")
        tempo_pausa()
        tempo_pausa()
        print("𝔈 𝔞 𝔱𝔞𝔳𝔢𝔯𝔫𝔞 𝔢𝔰𝔱𝔞́ 𝔢𝔪 𝔣𝔢𝔰𝔱𝔞 𝔭𝔬𝔯 𝔠𝔞𝔲𝔰𝔞 𝔡𝔞 𝔱𝔲𝔞 𝔳𝔦𝔱𝔬́𝔯𝔦𝔞!")
        tempo_pausa()
        print("\n...")
        tempo_pausa()
        print("ℜ 𝔢𝔰𝔬𝔩𝔳𝔢𝔰 𝔰𝔞𝔮𝔲𝔢𝔞𝔯 𝔬 𝔣𝔢𝔦𝔱𝔦𝔠𝔢𝔦𝔯𝔬.")
        tempo_pausa()
        print(f"𝔢𝔫𝔠𝔬𝔫𝔱𝔯𝔞𝔰 𝔲𝔪 𝔗𝔬𝔪𝔬 𝔡𝔢 '{atributo_nome}'.")
        tempo_pausa()
        print(f"ℜ 𝔢𝔰𝔬𝔩𝔳𝔢𝔰 𝔢𝔰𝔱𝔲𝔡𝔞𝔯 𝔬 𝔗𝔬𝔪𝔬.")
        tempo_pausa()
        print(f"𝔊 𝔞𝔫𝔥𝔞𝔰 + '{adicionado}' 𝔡𝔢 '{atributo_nome}'")
        tempo_pausa()
        print(f"𝔗𝔢𝔲 '{atributo_nome}' 𝔞𝔤𝔬𝔯𝔞 𝔢́ {atributo_adicionado_valor}.")
        esperar_usuario()

    def _executar_terceira_batalha(self):
        p = self.jogador
        conde = Inimigo("ℭ 𝔬𝔫𝔡𝔢 𝔖 𝔞𝔫𝔤𝔲𝔦𝔫𝔞́𝔯𝔦𝔬", 100, 10)
        
        removido2 = CLASSES_INFO[self.classe_id]["hp_base"] - p.atributos.hp
        atributo_nome = '𝔥𝔭'
        if self.classe_id == '2':
            removido2 = CLASSES_INFO[self.classe_id]["atk_base"] - p.atributos.atk
            atributo_nome = '𝔞𝔱𝚔'
            
        atributo_restante = p.atributos.hp

        print("\n𝔇 𝔦𝔞𝔰 𝔡𝔢𝔭𝔬𝔦𝔰, 𝔞𝔭𝔬́𝔰 𝔢𝔰𝔱𝔲𝔡𝔞𝔯 𝔬 𝔗𝔬𝔪𝔬,")
        tempo_pausa()
        print("𝔲𝔪 𝔠𝔩𝔢́𝔯𝔦𝔤𝔬 𝔬 𝔠𝔥𝔞𝔪𝔞 𝔭𝔞𝔯𝔞 𝔠𝔬𝔫𝔳𝔢𝔯𝔰𝔞𝔯.")
        tempo_pausa()
        print("𝔬 𝔠𝔩𝔢́𝔯𝔦𝔤𝔬 𝔩𝔥𝔢 𝔣𝔞𝔩𝔞 𝔮𝔲𝔢 𝔥𝔞́")
        tempo_pausa()
        print("𝔲𝔪 𝔱𝔢𝔪𝔦𝔡𝔬 𝔇 𝔯𝔞𝔤𝔞̃𝔬, 𝔞𝔭𝔢𝔩𝔦𝔡𝔞𝔡𝔬 𝔡𝔢 ℜ 𝔞𝓎 𝔴𝔥𝔢𝔫.")
        tempo_pausa()
        print("𝔢 𝔮𝔲𝔢 𝔰𝔬́ 𝔲𝔪 𝔤𝔲𝔢𝔯𝔯𝔢𝔦𝔯𝔬 𝔠𝔬𝔪 𝔪𝔲𝔦𝔱𝔞 𝔠𝔬𝔯𝔞𝔤𝔢𝔪")
        tempo_pausa()
        print("𝔭𝔬𝔡𝔢𝔯𝔞́ 𝔳𝔢𝔫𝔠𝔢̂-𝔩𝔬")
        tempo_pausa()
        print("𝔢 𝔱𝔢𝔯𝔪𝔦𝔫𝔞𝔯 𝔠𝔬𝔪 𝔞 𝔡𝔢𝔰𝔤𝔯𝔞𝔠̧𝔞 𝔡𝔢 𝒱𝔞𝔢𝔩𝔴 𝓎𝔫.")
        tempo_pausa()
        print("𝒫𝔢𝔯𝔤𝔲𝔫𝔱𝔞𝔰 𝔞 𝔩𝔬𝔠𝔞𝔩𝔦𝔷𝔞𝔠̧𝔞̃𝔬 𝔡𝔞 𝔣𝔢𝔯𝔞")
        tempo_pausa()
        print("𝔢 𝔬 𝔠𝔩𝔢́𝔯𝔦𝔤𝔬 𝔩𝔥𝔢 𝔣𝔞𝔩𝔞 𝔮𝔲𝔢 𝔣𝔬𝔦 𝔳𝔦𝔰𝔱𝔬")
        tempo_pausa()
        print("𝔭𝔢𝔩𝔞 𝔲𝔩𝔱𝔦𝔪𝔞 𝔳𝔢𝔷 𝔢𝔪 𝔅 𝔲𝔯𝔡𝔬𝔠.")
        tempo_pausa()
        print("\n...")
        tempo_pausa()
        print("𝒫𝔞𝔯𝔱𝔢𝔰 𝔭𝔞𝔯𝔞 𝔅 𝔲𝔯𝔡𝔬𝔠, 𝔢𝔪 𝔟𝔲𝔰𝔠𝔞 𝔡𝔬 𝔱𝔢𝔪𝔦𝔡𝔬 ℜ 𝔞𝓎 𝔴𝔥𝔢𝔫.")
        tempo_pausa()
        print("ℭ 𝔥𝔢𝔤𝔞𝔫𝔡𝔬 𝔢𝔪 𝔅 𝔲𝔯𝔡𝔬𝔠, 𝔢𝔫𝔠𝔬𝔫𝔱𝔯𝔞𝔰 𝔞𝔭𝔢𝔫𝔞𝔰 𝔡𝔢𝔰𝔱𝔯𝔬𝔠̧𝔬𝔰.")
        tempo_pausa()
        print("𝔒 𝔲𝔳𝔢𝔰 𝔰𝔲𝔰𝔰𝔲𝔯𝔯𝔬𝔰 𝔢 𝔭𝔞𝔰𝔰𝔬𝔰")
        tempo_pausa()
        print("- '𝔈 𝔰𝔰𝔞 𝔯𝔞𝔠̧𝔞 𝔢𝔲 𝔞𝔦𝔫𝔡𝔞 𝔫𝔞̃𝔬 𝔪𝔞𝔱𝔢𝔦...'")
        tempo_pausa()
        print("𝔒 𝔩𝔥𝔞𝔰 𝔭𝔞𝔯𝔞 𝔬 𝔩𝔞𝔡𝔬 𝔢 𝔡𝔢𝔭𝔞𝔯𝔞-𝔱𝔢 𝔠𝔬𝔪 𝔲𝔪 ℭ 𝔬𝔫𝔡𝔢.")
        tempo_pausa()
        print("- '𝔈 𝔲 𝔰𝔬𝔲 𝔬 ℭ 𝔬𝔫𝔡𝔢 𝔖 𝔞𝔫𝔤𝔲𝔦𝔫𝔞́𝔯𝔦𝔬 𝔡𝔢 𝔅 𝔲𝔯𝔡𝔬𝔠'")
        tempo_pausa()
        print("- '𝔈 𝔬 𝔡𝔢𝔰𝔞𝔣𝔦𝔬 𝔭𝔞𝔯𝔞 𝔲𝔪 𝔡𝔲𝔢𝔩𝔬...'")
        tempo_pausa()
        print("- '𝔔 𝔲𝔢𝔯𝔬 𝔰𝔲𝔞 𝔠𝔞𝔟𝔢𝔠̧𝔞 𝔢𝔪 𝔪𝔦𝔫𝔥𝔞 𝔢𝔰𝔱𝔞𝔫𝔱𝔢'")
        tempo_pausa()
        print("- '𝒜 𝔲́𝔫𝔦𝔠𝔞 𝔮𝔲𝔢 𝔣𝔞𝔩𝔱𝔞 𝔡𝔞𝔰 5 𝔯𝔞𝔠̧𝔞𝔰 𝔭𝔯𝔬𝔪𝔢𝔱𝔦𝔡𝔞𝔰...'")
        tempo_pausa()
        print("𝔒 ℭ 𝔬𝔫𝔡𝔢 𝔩𝔞𝔫𝔠̧𝔞 𝔲𝔪 𝔣𝔢𝔦𝔱𝔦𝔠̧𝔬")
        tempo_pausa()
        print("𝔔 𝔲𝔢 𝔞𝔠𝔢𝔯𝔱𝔞 𝔳𝔬𝔠𝔢̂ 𝔢𝔪 𝔠𝔥𝔢𝔦𝔬.")
        tempo_pausa()
        print(f"ℜ 𝔢𝔪𝔬𝔳𝔢𝔫𝔡𝔬 {abs(removido2)} 𝔡𝔬 𝔱𝔢𝔲. {atributo_nome}.")
        tempo_pausa()
        print(f"ℜ 𝔢𝔰𝔱𝔞-𝔱𝔢 {atributo_restante} 𝔡𝔢 {atributo_nome}")
        tempo_pausa()

        print("\n✦•·························• ✦ •····························•✦")
        while conde.hp > 0:
            print(f"ℭ 𝔬𝔫𝔡𝔢 𝔥𝔭: '{conde.hp}'")
            acao = input("𝒪 𝔮𝔲𝔢 𝔣𝔞𝔯𝔞́𝔰? [𝔞𝔱𝚔/𝔡𝔢𝔣]: ").strip().lower()

            if acao == "def":
                print("\n𝒯𝔲 𝔱𝔞𝔫𝔤𝔢𝔰 𝔱𝔲𝔞 𝔡𝔢𝔣𝔢𝔰𝔞.")
                tempo_pausa()
                print("𝔒 ℭ 𝔬𝔫𝔡𝔢 𝔫𝔞̃𝔬 𝔱𝔢 𝔞𝔣𝔢𝔱𝔞.")
                tempo_pausa()
                print("𝔈 𝔰𝔢𝔲 𝔤𝔬𝔩𝔭𝔢 𝔭𝔞𝔰𝔰𝔞 𝔭𝔢𝔩𝔞 𝔱𝔲𝔞 𝔩𝔞𝔡𝔢𝔦𝔯𝔞.\n")
            elif acao == "atk":
                if random.random() < 0.30:
                    print(f"\n𝒜𝔱𝔞𝔠𝔞𝔰 𝔠𝔬𝔪 '{p.inventario[0]}', ")
                    tempo_pausa()
                    print("𝔪𝔞𝔰 𝔬 ℭ 𝔬𝔫𝔡𝔢 𝔖 𝔞𝔫𝔤𝔲𝔦𝔫𝔞́𝔯𝔦𝔬")
                    tempo_pausa()
                    print("𝔢𝔰𝔮𝔲𝔦𝔳𝔞-𝔰𝔢 𝔞𝔤𝔦𝔩𝔪𝔢𝔫𝔱𝔢!")
                    tempo_pausa()
                    print("𝔈 𝔩𝔢 𝔯𝔦 𝔡𝔢 𝔱𝔦 𝔠𝔬𝔪 𝔡𝔢𝔰𝔭𝔯𝔢𝔷𝔬.\n")
                    tempo_pausa()
                else:
                    dano = p.atacar()
                    conde.receber_dano(dano)
                    print(f"\n𝒜𝔱𝔞𝔠𝔞𝔰 𝔠𝔬𝔪 '{p.inventario[0]}'.")
                    tempo_pausa()
                    print(f"ℭ 𝔞𝔲𝔰𝔞𝔰 '{dano}' 𝔡𝔢 𝔡𝔞𝔫𝔬 𝔫𝔬 ℭ 𝔬𝔫𝔡𝔢.")
                    tempo_pausa()
                    print("𝔈 𝔩𝔢 𝔯𝔢𝔠𝔲𝔞, 𝔪𝔞𝔰 𝔭𝔯𝔢𝔭𝔞𝔯𝔞 𝔰𝔲𝔞 𝔩𝔞̂𝔪𝔦𝔫𝔞.")
                    tempo_pausa()
                    print("𝔒 𝔤𝔬𝔩𝔭𝔢 𝔭𝔞𝔰𝔰𝔞 𝔭𝔢𝔯𝔱𝔬 𝔡𝔢 𝔱𝔦")
                    tempo_pausa()
                    print("𝔪𝔞𝔰 𝔫𝔞̃𝔬 𝔱𝔢 𝔞𝔠𝔢𝔯𝔱𝔞... 𝔡𝔢𝔰𝔱𝔞 𝔳𝔢𝔷.\n")
                    tempo_pausa()
                    if conde.hp > 0:
                        print("𝔈 𝔩𝔢 𝔯𝔢𝔠𝔲𝔞, 𝔪𝔞𝔰 𝔭𝔯𝔢𝔭𝔞𝔯𝔞 𝔰𝔲𝔞 𝔩𝔞̂𝔪𝔦𝔫𝔞.")
                        tempo_pausa()
                        print("𝔒 𝔤𝔬𝔩𝔭𝔢 𝔭𝔞𝔰𝔰𝔞 𝔭𝔢𝔯𝔱𝔬 𝔡𝔢 𝔱𝔦 𝔪𝔞𝔰 𝔫𝔞̃𝔬 𝔱𝔢 𝔞𝔠𝔢𝔯𝔱𝔞...\n")
            else:
                print("𝒜𝔠̧𝔞̃𝔬 𝔦𝔫𝔳𝔞́𝔩𝔦𝔡𝔞. 𝔈𝔰𝔠𝔯𝔢𝔳𝔢 '𝔞𝔱𝚔' 𝔬𝔲 '𝔡𝔢𝔣'.\n")
                continue
            tempo_pausa(1)

        print("✦•·························• ✦ •····························•✦")
        print(f"'{p.nome_jogador}' 𝔳𝔢𝔫𝔠𝔢 𝔬 ℭ 𝔬𝔫𝔡𝔢 𝔖 𝔞𝔫𝔤𝔲𝔦𝔫𝔞́𝔯𝔦𝔬 𝔡𝔢 𝔅 𝔲𝔯𝔡𝔬𝔠!")
        esperar_usuario()

    def _executar_batalha_final(self):
        p = self.jogador
        dragao = Inimigo("ℜ 𝔞𝓎 𝔴𝔥𝔢𝔫", 300, 15)
        custo_magicka = 10
        dano_def = 5
        cura_hp = 20
        dragao_vulneravel = False

        print("\n𝒜𝔭𝔬́𝔰 𝔳𝔢𝔫𝔠𝔢𝔯 𝔬 ℭ 𝔬𝔫𝔡𝔢 𝔖 𝔞𝔫𝔤𝔲𝔦𝔫𝔞́𝔯𝔦𝔬 𝔡𝔢 𝔅 𝔲𝔯𝔡𝔬𝔠")
        tempo_pausa()
        print("𝔘𝔪 𝔭𝔢𝔮𝔲𝔢𝔫𝔬 𝔊 𝔬𝔟𝔩𝔦𝔫 𝔰𝔢 𝔞𝔭𝔯𝔬𝔵𝔦𝔪𝔞.")
        tempo_pausa()
        print("𝔈 𝔩𝔢 𝔡𝔦𝔷 𝔮𝔲𝔢 𝔳𝔬𝔠𝔢̂ 𝔰𝔢𝔯𝔦𝔞 𝔬 𝔲́𝔫𝔦𝔠𝔬 𝔠𝔞𝔭𝔞𝔷...")
        tempo_pausa()
        print("𝔡𝔢 𝔪𝔞𝔱𝔞𝔯 ℜ 𝔞𝓎 𝔴𝔥𝔢𝔫.")
        tempo_pausa()
        print("𝔈 𝔩𝔢 𝔡𝔦𝔷 𝔱𝔞𝔪𝔟𝔢́𝔪 𝔮𝔲𝔢 𝔰𝔲𝔞 𝔣𝔞𝔪𝔦́𝔩𝔦𝔞 𝔣𝔬𝔦 𝔪𝔬𝔯𝔱𝔞")
        tempo_pausa()
        print("𝔪𝔞𝔰 𝔮𝔲𝔢 𝔥𝔞́ 𝔲𝔪𝔞 𝔢𝔰𝔭𝔢𝔯𝔞𝔫𝔠̧𝔞...")
        tempo_pausa()
        print("𝔘𝔪𝔞 𝔠𝔬𝔯𝔲𝔧𝔞 𝔬 𝔢𝔫𝔱𝔯𝔢𝔤𝔬𝔲 𝔲𝔪𝔞 𝔠𝔞𝔯𝔱𝔞")
        tempo_pausa()
        print("ℭ 𝔬𝔪𝔲𝔫𝔦𝔠𝔞𝔫𝔡𝔬 𝔞 𝔩𝔬𝔠𝔞𝔩𝔦𝔷𝔞𝔠̧𝔞̃𝔬 𝔡𝔢 ℜ 𝔞𝓎 𝔴𝔥𝔢𝔫.")
        tempo_pausa()
        print("ℜ 𝔞𝓎 𝔴𝔥𝔢𝔫 𝔰𝔢𝔤𝔲𝔦𝔯𝔦𝔞 𝔭𝔞𝔯𝔞 𝒱𝔞𝔩𝔩𝔞𝔥𝔢𝔦𝔪")
        tempo_pausa()
        print("𝔈 𝔳𝔬𝔠𝔢̂ 𝔢́ 𝔬 𝔲́𝔫𝔦𝔠𝔬 𝔮𝔲𝔢 𝔭𝔬𝔡𝔢 𝔪𝔞𝔱𝔞́-𝔩𝔬.")
        tempo_pausa()
        print("\n...")
        tempo_pausa()
        print("𝔖 𝔢𝔤𝔲𝔢𝔰 𝔭𝔞𝔯𝔞 𝒱𝔞𝔩𝔩𝔞𝔥𝔢𝔦𝔪.")
        tempo_pausa()
        print("ℭ 𝔥𝔢𝔤𝔞𝔫𝔡𝔬, 𝔞𝔳𝔦𝔰𝔱𝔞 𝔡𝔢 𝔩𝔬𝔫𝔤𝔢, ℜ 𝔞𝓎 𝔴𝔥𝔢𝔫")
        tempo_pausa()
        print("𝔠𝔲𝔰𝔭𝔦𝔫𝔡𝔬 𝔩𝔞𝔟𝔞𝔯𝔢𝔡𝔞𝔰 𝔡𝔢 𝔣𝔬𝔤𝔬 𝔭𝔢𝔩𝔞 𝔠𝔦𝔡𝔞𝔡𝔢.")
        tempo_pausa()
        print("ℭ 𝔬𝔯𝔯𝔢𝔰 𝔬 𝔪𝔞𝔦𝔰 𝔯𝔞́𝔭𝔦𝔡𝔬 𝔮𝔲𝔢 𝔭𝔬𝔡𝔢𝔰")
        tempo_pausa()
        print("ℭ 𝔥𝔢𝔤𝔞𝔰 𝔞𝔬𝔰 𝔭𝔢́𝔰 𝔡𝔢 ℜ 𝔞𝓎 𝔴𝔥𝔢𝔫")
        tempo_pausa()
        print("𝔈 𝔤𝔯𝔦𝔱𝔞𝔰:")
        tempo_pausa()
        print(f"𝐄𝐔 𝐒𝐎𝐔 {p.nome_jogador}")
        tempo_pausa()
        print(f"𝐃𝐀 𝐂𝐈𝐃𝐀𝐃𝐄 𝐃𝐄 {p.cidade}")
        tempo_pausa()
        print("𝐄 𝐕𝐈𝐌 𝐀𝐐𝐔𝐈 𝐏𝐀𝐑𝐀 𝐃𝐄𝐑𝐑𝐎𝐓𝐀́-𝐋𝐎!!")
        tempo_pausa()

        print("\n✦•·························• ✦ •····························•✦")
        while p.atributos.hp > 0 and dragao.hp > 0:
            print(f"ℜ 𝔞𝓎 𝔴𝔥𝔢𝔫 𝔥𝔭: '{dragao.hp}'")
            print(f"{p.nome_jogador} 𝔥𝔭: '{p.atributos.hp}'")
            print(f"{p.nome_jogador} 𝔪𝔞𝔤𝔦𝔠𝚔𝔞: '{p.atributos.magicka}'")
            
            print("\n𝒪 q𝔲𝔢 𝔣𝔞𝔯𝔞́𝔰? ")
            print(f"  [1] 𝔞𝔱𝚔 𝔠𝔬𝔪 '{p.inventario[0]}'")
            print(f"  [2] 𝔅 𝔩𝔬𝔮𝔲𝔢𝔞𝔯 𝔠𝔬𝔪 '{p.inventario[1]}'")
            print(f"  [3] ℭ 𝔲𝔯𝔞𝔯 𝔠𝔬𝔪 '{p.inventario[2]}' (𝔘𝔰𝔬𝔰: {p.inventario[2].usos_restantes})")

            acao = input("\n𝔈𝔰𝔠𝔬𝔩𝔥𝔢 𝔲𝔪𝔞 𝔞𝔠̧𝔞̃𝔬: ").strip()
            tempo_pausa(1)

            if acao == "1":
                dano = p.atacar()
                if dragao_vulneravel:
                    print("\n!!!𝒜𝒯𝒜𝒬𝒰𝐸 𝒞𝑅𝐼́𝒯𝐼𝒞𝒪!!!")
                    dano *= 3
                    dragao_vulneravel = False
                
                if random.random() < 0.20:
                    print(f"\n𝒜𝔱𝔞𝔠𝔞𝔰 𝔠𝔬𝔪 '{p.inventario[0]}', ")
                    tempo_pausa()
                    print("𝔪𝔞𝔰 ℜ 𝔞𝓎 𝔴𝔥𝔢𝔫 𝔢𝔰𝔮𝔲𝔦𝔳𝔞-𝔰𝔢 𝔞𝔤𝔦𝔩𝔪𝔢𝔫𝔱𝔢!")
                    tempo_pausa()
                    print("ℭ 𝔬𝔰𝔭𝔢 𝔩𝔞𝔟𝔞𝔯𝔢𝔡𝔞𝔰 𝔡𝔢 𝔣𝔬𝔤𝔬..\n")
                    tempo_pausa()
                    dano_recebido = dragao.atacar()
                    p.receber_dano(dano_recebido)
                    print(f"ℜ 𝔞𝔶 𝔴𝔥𝔢𝔫 𝔞𝔱𝔞𝔠𝔞-𝔱𝔢 𝔠𝔬𝔪 𝔰𝔲𝔞𝔰 𝔤𝔞𝔯𝔯𝔞𝔰!")
                    tempo_pausa()
                    print(f"ℭ 𝔞𝔲𝔰𝔞 {dano_recebido} 𝔡𝔢 𝔡𝔞𝔫𝔬!\n")
                    tempo_pausa()
                else:
                    dragao.receber_dano(dano)
                    print(f"\n𝒜𝔱𝔞𝔠𝔞𝔰 𝔠𝔬𝔪 '{p.inventario[0]}'.")
                    tempo_pausa()
                    print(f"ℭ𝔞𝔲𝔰𝔞𝔰 '{dano}' 𝔡𝔢 𝔡𝔞𝔫𝔬 𝔢𝔪 ℜ 𝔞𝓎 𝔴𝔥𝔢𝔫.")
                    tempo_pausa()
                    print("𝔈𝔩𝔢 𝔯𝔢𝔠𝔲𝔞, 𝔰𝔬𝔩𝔱𝔞𝔫𝔡𝔬 𝔲𝔪 𝔯𝔲𝔤𝔦𝔡𝔬.")
                    tempo_pausa()
                    dano_recebido = dragao.atacar()
                    p.receber_dano(dano_recebido)
                    print(f"\nℜ 𝔞𝔶 𝔴𝔥𝔢𝔫 𝔞𝔱𝔞𝔠𝔞-𝔱𝔢 𝔠𝔬𝔪 𝔰𝔲𝔞𝔰 𝔤𝔞𝔯𝔯𝔞𝔰!")
                    tempo_pausa()
                    print(f"ℭ 𝔞𝔲𝔰𝔞 {dano_recebido} 𝔡𝔢 𝔡𝔞𝔫𝔬!\n")
                    tempo_pausa()

            elif acao == "2":
                if p.atributos.magicka >= custo_magicka:
                    p.atributos.gastar_magicka(custo_magicka)
                    print(f"\n𝔘𝔰𝔞𝔰 𝔬 '{p.inventario[1]}'")
                    print("𝔭𝔞𝔯𝔞 𝔡𝔢𝔣𝔢𝔫𝔡𝔢𝔯-𝔱𝔢.𝔬.")
                    tempo_pausa()
                    if random.random() < 0.60:
                        dragao_vulneravel = True
                        print("\nℭ 𝔬𝔫𝔰𝔢𝔤𝔲𝔢𝔰 𝔡𝔢𝔣𝔢𝔫𝔡𝔢𝔯-𝔱𝔢.")
                        tempo_pausa()
                        print("ℜ 𝔞𝓎 𝔴𝔥𝔢𝔫 𝔣𝔦𝔠𝔞 𝔳𝔲𝔩𝔫𝔢𝔯𝔞́𝔳𝔢𝔩!\n")
                    else:
                        print("\nℭ 𝔬𝔫𝔰𝔢𝔤𝔲𝔢𝔰 𝔡𝔢𝔣𝔢𝔫𝔡𝔢𝔯-𝔱𝔢")
                        tempo_pausa()
                        print("𝒫 𝔬𝔯𝔢́𝔪 𝔠𝔬𝔪 𝔲𝔪 𝔠𝔲𝔰𝔱𝔬...")
                        tempo_pausa()
                        p.receber_dano(dano_def)
                        print(f"𝒫 𝔢𝔯𝔡𝔢𝔰 𝔰𝔬𝔪𝔢𝔫𝔱𝔢 {dano_def} 𝔡𝔢 𝔥𝔭.\n")
                else:
                    print("\n𝔐𝔞𝔤𝔦𝔠𝚔𝔞 𝔦𝔫𝔰𝔲𝔣𝔦𝔠𝔦𝔢𝔫𝔱𝔢!\n")
                    continue

            elif acao == "3":
                if p.atributos.magicka >= custo_magicka and p.inventario[2].usar():
                    p.atributos.gastar_magicka(custo_magicka)
                    p.atributos.curar(cura_hp)
                    print(f"\n𝔘 𝔰𝔞𝔰 '{p.inventario[2]}' 𝔭𝔞𝔯𝔞 𝔠𝔲𝔯𝔞𝔯-𝔱𝔢.")
                    print(f"𝔊 𝔞𝔫𝔥𝔞𝔰 {cura_hp} 𝔡𝔢 𝔥𝔭.")
                    print(f"𝔗 𝔢𝔲 𝔥𝔭 𝔞𝔤𝔬𝔯𝔞 𝔢́ {p.atributos.hp}.")
                    print(f"𝒜𝔦𝔫𝔡𝔞 𝔱𝔢𝔫𝔰 {p.inventario[2].usos_restantes} 𝔲𝔰𝔬(𝔰).\n")
                    dano_recebido = dragao.atacar()
                    p.receber_dano(dano_recebido)
                    print(f"\nℜ 𝔞𝔶 𝔴𝔥𝔢𝔫 𝔞𝔱𝔞𝔠𝔞-𝔱𝔢 𝔠𝔬𝔪 𝔰𝔲𝔞𝔰 𝔤𝔞𝔯𝔯𝔞𝔰!")
                    print(f"ℭ 𝔞𝔲𝔰𝔞 {dano_recebido} 𝔡𝔢 𝔡𝔞𝔫𝔬!\n")
                else:
                    if p.atributos.magicka < custo_magicka:
                        print("\n𝔐𝔞𝔤𝔦𝔠𝚔𝔞 𝔦𝔫𝔰𝔲𝔣𝔦𝔠𝔦𝔢𝔫𝔱𝔢!\n")
                    else:
                        print("\n𝒜𝔠̧𝔞̃𝔬 𝔦𝔫𝔳𝔞́𝔩𝔦𝔡𝔞 𝔬𝔲 𝔦𝔱𝔢𝔪 𝔰𝔢𝔪 𝔲𝔰𝔬𝔰.\n")
                    continue
            else:
                print("\n𝒜𝔠̧𝔞̃𝔬 𝔦𝔫𝔳𝔞́𝔩𝔦𝔡𝔞. 𝔈𝔰𝔠𝔬𝔩𝔥𝔢 [1/2/3].\n")
                continue

        if dragao.hp <= 0:
            self._final_vitoria()
        elif p.atributos.hp <= 0:
            self._final_morte()

    def _final_morte(self):
        limpar_tela()
        for _ in range(3): print(".", end="", flush=True); tempo_pausa(1)
        
        p = self.jogador
        print(f"{p.nome_jogador},")
        tempo_pausa(3)
        print("𝔪𝔬𝔯𝔯𝔢.")
        tempo_pausa()
        print(f"{p.nome_jogador} 𝔣𝔬𝔦 𝔲𝔪 {p.classe}.")
        tempo_pausa()
        print(f"𝔑 𝔞𝔰𝔠𝔦𝔡𝔬 𝔢𝔪 {p.cidade}, 𝔞 𝔠𝔦𝔡𝔞𝔡𝔢 𝔡𝔬 {p.adjetivo}.")
        tempo_pausa()
        print("𝔘 𝔪 𝔤𝔯𝔞𝔫𝔡𝔢 𝔤𝔲𝔢𝔯𝔯𝔢𝔦𝔯𝔬")
        tempo_pausa()
        print("𝔇 𝔦𝔤𝔫𝔬 𝔡𝔢 𝔪𝔞𝔱𝔞𝔯 ℜ 𝔞𝓎 𝔴𝔥𝔢𝔫.")
        tempo_pausa()
        print("ℑ 𝔪𝔭𝔢𝔡𝔦𝔡𝔬 𝔭𝔢𝔩𝔞 𝔤𝔞𝔫𝔞̂𝔫𝔠𝔦𝔞")
        tempo_pausa()
        print("𝒫 𝔢𝔩𝔬 𝔈𝔤𝔬")
        tempo_pausa()
        print("𝔈 𝔭𝔢𝔩𝔬 𝔪𝔢𝔡𝔬.")
        tempo_pausa()
        print("𝒜 𝔮𝔲𝔦 𝒥𝔞𝔷")
        tempo_pausa()
        print(f"{p.nome_jogador}.")
        tempo_pausa()
        print("𝔇 𝔢𝔰𝔠𝔞𝔫𝔰𝔢 𝔢𝔪 𝒫𝔞𝔷.")
        tempo_pausa(3)


    def _final_vitoria(self):
        limpar_tela()
        for _ in range(3): print(".", end="", flush=True); tempo_pausa(1)

        p = self.jogador
        print(f"{p.nome_jogador},")
        tempo_pausa(3)
        print("𝔪𝔞𝔱𝔞 ℜ 𝔞𝓎 𝔴𝔥𝔢𝔫.")
        tempo_pausa()
        print(f"{p.nome_jogador}, 𝔲𝔪 𝔤𝔯𝔞𝔫𝔡𝔢 {p.classe}.")
        tempo_pausa()
        print(f"𝔑 𝔞𝔰𝔠𝔦𝔡𝔬 𝔢𝔪 {p.cidade}, 𝔞 𝔠𝔦𝔡𝔞𝔡𝔢 𝔡𝔬 {p.adjetivo}.")
        tempo_pausa()
        print("ℭ 𝔬𝔫𝔰𝔱𝔯𝔲𝔦𝔲 𝔰𝔲𝔞 𝔳𝔦𝔡𝔞 𝔱𝔬𝔡𝔞")
        tempo_pausa()
        print("ℭ 𝔬𝔪 𝔬 𝔭𝔯𝔬𝔭𝔬́𝔰𝔦𝔱𝔬 𝔡𝔢 𝔪𝔞𝔱𝔞𝔯 ℜ 𝔞𝓎 𝔴𝔥𝔢𝔫.")
        tempo_pausa()
        print("𝔈 𝔢𝔩𝔢 𝔠𝔬𝔫𝔰𝔢𝔤𝔲𝔢.")
        tempo_pausa()
        print("𝐕𝐚𝐞𝐥𝐰𝐲𝐧 𝔦𝔫𝔱𝔢𝔦𝔯𝔞 𝔣𝔦𝔠𝔞 𝔢𝔪 𝔣𝔢𝔰𝔱𝔞.")
        tempo_pausa()
        print(f"𝔗 𝔬𝔡𝔬𝔰 𝔠𝔬𝔪𝔢𝔪𝔬𝔯𝔞𝔪 𝔞 𝔳𝔦𝔱𝔬́𝔯𝔦𝔞 𝔡𝔢 {p.nome_jogador}.")
        tempo_pausa()
        print("𝒫 𝔬𝔯 𝟽 𝔡𝔦𝔞𝔰 𝔢 𝟽 𝔫𝔬𝔦𝔱𝔢𝔰")
        tempo_pausa()
        print("𝔒 𝔰 𝔪𝔬𝔯𝔞𝔡𝔬𝔯𝔢𝔰 𝔡𝔬 𝔠𝔬𝔫𝔱𝔦𝔫𝔢𝔫𝔱𝔢 𝔦𝔫𝔱𝔢𝔦𝔯𝔬 𝔠𝔬𝔪𝔢𝔪𝔬𝔯𝔞𝔪.")
        tempo_pausa()
        print(f"{p.nome_jogador}, 𝔢́𝔰 𝔡𝔦𝔤𝔫𝔬 𝔡𝔢 𝔱𝔲𝔡𝔬 𝔦𝔰𝔱𝔬.")
        tempo_pausa()
        print("𝔒 𝔟𝔯𝔦𝔤𝔞𝔡𝔬.")
        tempo_pausa(3)

    def iniciar_jogo(self):
        limpar_tela()
        mostrar_logo()
        esperar_usuario()

        self._criar_personagem()
        esperar_usuario()

        self._executar_primeira_batalha()
        self._executar_segunda_batalha()
        self._executar_terceira_batalha()
        self._executar_batalha_final()

if __name__ == "__main__":
    jogo = Jogo()
    jogo.iniciar_jogo()