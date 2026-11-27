# Secure Password Log

Et lille kommandolinjeværktøj i Python til at generere sikre adgangskoder med `secrets` og logge dem med tidsstempel og brugssted.

## Funktioner
- Vælg sprog ved start: dansk (`da`) eller engelsk (`en`)
- Valgfri længde (standard er 12 tegn ved Enter)
- Gemmer som standard i `secure_password_log.txt` i OneDrive (eller på en valgfri sti) og åbner filen bagefter

## Kørsel
Kræver kun Python 3 (bruger udelukkende standardbiblioteker):

```bash
python secure_password_log02.py
