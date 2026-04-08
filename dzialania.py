import math

#1
a = 453/5
b = 453//5
c = 453%5
print(f"dzielenie: {a}")
print(f"dzielenie całkowite: {b}")
print(f"reszta z dzielenia: {c}")

#2
a1 = 35
a2 = 82
dodawanie = a1 + a2
odejmowanie = a1 - a2
print(f"dodawanie: {dodawanie}")
print(f"odejmowanie: {odejmowanie}")
print(f"równe: {a1==a2}")
print(f"różne: {a1!=a2}")
print(f"większe: {a1>a2}")
print(f"mniejsze: {a1<a2}")

print(f"obie wieksze: {a1 > 50 and a2 > 50}")
print(f"tylko jedna wieksza: {(a1 > 50) ^ (a2 > 50)}")

#3
tekst = 'Fotogrametria'
print(f"o w tekscie: {'o' in tekst}")
print(f"z w tekscie: {'z' in tekst}")

#4
a = 6.3
P = (a*math.sqrt(3))/4
print(f"pole trójkąta: {P}")