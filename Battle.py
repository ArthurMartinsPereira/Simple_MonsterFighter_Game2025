def batalha(monstro1, monstro2):
    print("=== Iniciar Batalha ===")
    monstro1.status()
    monstro2.status()

    turno = 1
    while monstro1.esta_vivo() and monstro2.esta_vivo():
        print(f"--- Turno: {turno} ---")

        monstro1.ataque(monstro2)
        if not monstro2.esta_vivo():
            print(f"{monstro1.nome} venceu a batalha!")
            break

        monstro2.ataque(monstro1)
        if not monstro1.esta_vivo():
            print(f"{monstro2.nome} venceu a batalha!")
            break

        turno += 1
