import random

VANTAGENS = {
    "Void": "Estrela",
    "Estrela": "Temporal",
    "Temporal": "Void"
}


class Monster:
    def __init__(self, nome, tipo, atk, defe, hp):
        self.nome = nome
        self.tipo = tipo
        self.atk = atk
        self.defe = defe
        self.hp_max = hp
        self.hp = hp

    def status(self):
        print(f"{self.nome} [{self.tipo}]")
        print(f"ATK: {self.atk} | DEF: {self.defe} | HP: {self.hp}/{self.hp_max}")
        print("-------------------------")

    def esta_vivo(self):
        return self.hp > 0

    def ataque(self, alvo):
        dano_base = self.atk - alvo.defe // 2
        dano_base = max(1, dano_base)

        # Vantagem de tipo
        if VANTAGENS.get(self.tipo) == alvo.tipo:
            mult = 1.5
            print(">> É super efetivo!")
        else:
            mult = 1

        # Crítico
        critico = random.random() < 0.1
        if critico:
            mult *= 2
            print(">> ACERTO CRÍTICO!")

        variacao = random.randint(-2, 4)
        dano = int((dano_base + variacao) * mult)

        dano = max(1, dano)
        alvo.hp = max(0, alvo.hp - dano)

        print(f"{self.nome} causou {dano} de dano em {alvo.nome}!")


def batalha(m1, m2):
    print("\n=== BATALHA INICIADA ===\n")
    m1.status()
    m2.status()

    turno = 1
    while m1.esta_vivo() and m2.esta_vivo():
        print(f"\n--- TURNO {turno} ---")

        atacante, defensor = (m1, m2) if random.random() < 0.5 else (m2, m1)

        print(f"{atacante.nome} ataca!")
        atacante.ataque(defensor)

        print(f"{defensor.nome}: {defensor.hp}/{defensor.hp_max} HP")

        turno += 1

    vencedor = m1 if m1.esta_vivo() else m2
    print(f"\n🏆 {vencedor.nome} venceu a batalha!")


monstros = [
    Monster("Sparker", "Estrela", 15, 20, 90),
    Monster("Nekros", "Void", 22, 14, 85),
    Monster("Suremus", "Temporal", 17, 16, 98)
]

batalha(monstros[0], monstros[1])
