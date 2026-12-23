"""Ayuda para escribir guiones: F separa un bloque de texto en frases, una por línea."""
def F(s):return [x.strip() for x in s.strip().split("\n") if x.strip()]
