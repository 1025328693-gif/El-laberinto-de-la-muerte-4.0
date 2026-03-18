import time
import random

rooms = {
    'Comienzo': {'habitaciones': ['1'], 'items': []},

    '1': {'habitaciones': ['Comienzo', '2'], 'items': []},
    '2': {'habitaciones': ['1','3','5'], 'items': []},
    '3': {'habitaciones': ['2','4'], 'items': ['trampa']},
    '4': {'habitaciones': ['3','6'], 'items': []},
    '5': {'habitaciones': ['2','7'], 'items': []},
    '6': {'habitaciones': ['4','8'], 'items': ['monstruo']},
    '7': {'habitaciones': ['5','9'], 'items': []},
    '8': {'habitaciones': ['6','10'], 'items': ['pocion']},
    '9': {'habitaciones': ['7','11'], 'items': []},
    '10': {'habitaciones': ['8','12'], 'items': []},
    '11': {'habitaciones': ['9','13'], 'items': ['trampa']},
    '12': {'habitaciones': ['10','14'], 'items': []},
    '13': {'habitaciones': ['11','15'], 'items': ['monstruo']},
    '14': {'habitaciones': ['12','16'], 'items': []},
    '15': {'habitaciones': ['13','17'], 'items': ['pocion']},
    '16': {'habitaciones': ['14','18'], 'items': []},
    '17': {'habitaciones': ['15','19'], 'items': []},
    '18': {'habitaciones': ['16','20'], 'items': ['llave']},
    '19': {'habitaciones': ['17','20'], 'items': ['monstruo']},
    '20': {'habitaciones': ['18','19','Salida'], 'items': ['jefe']},

    'Salida': {'habitaciones': [], 'items': []},
}

nombre = input("🧍 Escribe tu nombre, guerrero: ")
vida = 5
ataque = 2
inventario = []
movimientos = 0
jefe_derrotado = False

print("\n🏰 Bienvenido al Laberinto")
print(f"{nombre}, tu destino comienza ahora.")
print("Encuentra la llave. Sobrevive. Escapa.")
time.sleep(2)

room = 'Comienzo'

while True:
    print("\n============================")
    print(f"📍 {nombre}, estás en:", room)
    print("❤️ Vida:", vida, "| 🗡️ Ataque:", ataque)
    print("🎒 Inventario:", inventario)
    print("📊 Movimientos:", movimientos)

    if vida <= 0:
        print("💀 Has caído... el laberinto gana.")
        break

    for i in rooms[room]['habitaciones']:
        print("➡ Puedes ir a", i)

    new_room = input("¿A dónde vas? ")

    if new_room not in rooms[room]['habitaciones']:
        print("❌ No puedes ir ahí.")
        continue

    if new_room == 'Salida':
        if 'llave' not in inventario:
            print("🚪 Sin llave, no hay salida.")
            continue
        if not jefe_derrotado:
            print("👑 El Guardián del Abismo bloquea el final.")
            continue
        print(f"🏆 {nombre}, escapaste. Eres leyenda.")
        break

    room = new_room
    movimientos += 1

    # EVENTOS

    if 'llave' in rooms[room]['items']:
        print("🔑 Encontraste la llave.")
        inventario.append('llave')
        rooms[room]['items'].remove('llave')

    if 'pocion' in rooms[room]['items']:
        print("🧪 Encontraste una poción.")
        inventario.append('pocion')
        rooms[room]['items'].remove('pocion')

    if 'trampa' in rooms[room]['items']:
        print("🪤 Trampa. -1 vida.")
        vida -= 1
        rooms[room]['items'].remove('trampa')

    if 'monstruo' in rooms[room]['items']:
        print("👾 Monstruo.")
        if random.choice([True, False]):
            print("⚔️ Lo venciste.")
        else:
            print("💥 Te hirió. -1 vida.")
            vida -= 1
        rooms[room]['items'].remove('monstruo')

    # JEFE FINAL
    if 'jefe' in rooms[room]['items'] and not jefe_derrotado:
        jefe_vida = 7
        print("\n👑 EL GUARDIÁN DEL ABISMO DESPIERTA")

        while jefe_vida > 0 and vida > 0:
            print(f"\n❤️ Tu vida: {vida} | ❤️ Jefe: {jefe_vida}")
            accion = input("⚔️ (A) Atacar | 🧪 (P) Poción: ").lower()

            if accion == 'a':
                daño = random.randint(1, ataque)
                jefe_vida -= daño
                print(f"⚔️ Haces {daño} daño.")

            elif accion == 'p' and 'pocion' in inventario:
                print("🧪 +2 vida.")
                vida += 2
                inventario.remove('pocion')
            else:
                print("❌ Acción inválida.")

            if jefe_vida > 0:
                daño_jefe = random.randint(1, 3)
                vida -= daño_jefe
                print(f"💥 El jefe golpea: {daño_jefe}")

        if vida > 0:
            print("🏆 Derrotaste al Guardián del Abismo.")
            jefe_derrotado = True
        else:
            print("💀 Has sido derrotado...")

    time.sleep(1)
