import random


class Monster:
    def __init__(self, nome, tipo, atk, defe, hp):
        self.nome = nome
        self.tipo = tipo
        self.atk = atk
        self.defe = defe
        self.hp = hp

    def status(self):
        print("=== Status da Criatura ===")
        print(f"Nome: {self.nome}")
        print(f"Tipo: {self.tipo}")
        print(f"Ataque: {self.atk} / Defesa: {self.defe} / Vida: {self.hp}")

    def esta_vivo(self):
        return self.hp > 0

    def ataque(self, alvo):
        dano_base = self.atk - alvo.defe
        vantagem = 0
        if self.tipo == "Void" and alvo.tipo == "Estrela":
            vantagem = 2
        elif self.tipo == "Estrela" and alvo.tipo == "Temporal":
            vantagem = 2
        elif self.tipo == "Temporal" and alvo.tipo == "Void":
            vantagem = 2
        else:
            vantagem = 0
        variacao = random.randint(-2, 3)
        dano = max(1, dano_base + variacao * vantagem)

        alvo.hp -= dano
        if alvo.hp < 0:
            alvo.hp = 0

        print(f"{self.nome} atacou {alvo.nome} e causou {dano} pontos de dano!")


monstros = [
    Monster("Sparker", "Estrela", 15, 20, 90),
    Monster("Nekros", "Void", 22, 14, 85),
    Monster("Suremus", "Temporal", 17, 16, 98)
]
