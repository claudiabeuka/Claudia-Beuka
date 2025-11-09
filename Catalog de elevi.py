elevi = ["Ana", "Bogdan", "Carmen", "Darius", "Elena"]
note  = [9,       7,        10,       4,        8]

elev_nou        = "Felix"
nota_elev_nou   = 6
elev_de_sters   = "Darius"

interogari_nume = ["Ana", "Mara", "Elena", "stop"]

absente = [1, 0, 2, 3, 0]
#A1. Listează elevii cu notele lor
for i in range(len(elevi)):
    print(elevi[i], "are nota", note[i])

#A2. Nota maximă și minimă
nota_max = max(note)
nota_min = min(note)
for i in range(len(note)):
    if note[i] == nota_max:
        print(elevi[i], "are nota maxima:", nota_max)
    if note[i] == nota_min:
        print(elevi[i], "are nota minima:", nota_min)

#A3. Media clasei
suma_note = sum(note)
numar_note = len(note)
media_clasei = suma_note / numar_note
print(f"Media clasei este {media_clasei:.2f}")

#A4. Promovați
print("Elevii care promoveaza sunt:")
for i in range(len(elevi)):
    if note[i] >= 5:
        print(elevi[i])

#B5. +1 punct fiecărei note (max 10)
for i in range(len(note)):
    note[i] = note[i] + 1
    if note[i] > 10:
       note[i] = 10
print("Note +1 punct:", note)

#B6. Adaugă elevul predefinit
elevi.append(elev_nou)
note.append(nota_elev_nou)
print("Lista elevi actualizata:", elevi)
print("Lista note actualizata:", note)

#B7. Șterge elevul predefinit
if elev_de_sters in elevi:
    index = elevi.index(elev_de_sters)
    elevi.pop(index)
    note.pop(index)

#B8. Afișează din nou lista
print("Lista elevi+nota actualizata:")
for i in range(len(elevi)):
    print(elevi[i], "-", note[i])

#C9. Căutări de nume cu while
i = 0
while i < len(interogari_nume):
    nume = interogari_nume[i]

    if nume == "stop":
        break

    if nume in elevi:
        index = elevi.index(nume)
        print(nume, "are", note[index])
    else:
        print(nume, "nu exista")
    i += 1

#C10. Număr promovați / respinși
promovati = 0
respinsi = 0
for nota in note:
    if nota >= 5:
        promovati += 1
    else:
        respinsi += 1
print("Numar promovati/respinsi:", promovati, "/", respinsi)

#C11. Media promovaților
note_promovati = []
for nota in note:
    if nota >= 5:
        note_promovati.append(nota)
if len(note_promovati) > 0:
    media = sum(note_promovati) / len(note_promovati)
    print("Media promovatilor:", media)

