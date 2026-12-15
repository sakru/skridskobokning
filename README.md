# Boka skridskor på isbanan

En kund bokar skridskor till ett datum. Samma bokning kan innehålla flera storlekar och antal par för hela sällskapet. Den 16 januari 2027 bokar Erik ett par till sig själv, Johan två par till sig själv och sitt barn och Anders tre par till sin familj. Erik har också en bokning dagen efter.

## Installera och starta

Starta lokal MySQL 8.4 och använd Python 3.12–3.14. Kör `mysql -u root -p` från projektmappen. Kör sedan de här kommandona en gång och spara lösenordet för `skridskor_app` som visas.

```text
SOURCE schema.sql;
SOURCE data.sql;
SOURCE app/permissions.sql;
exit
```

Installera drivrutinen och starta programmet från terminalen.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r app/requirements.txt
python app/main.py
```

Ange appkontots lösenord i programmet. I en ny terminal kör du `source .venv/bin/activate` och `python app/main.py`.

## Prova programmet

Välj 1 och skapa en bokning för kund 1 med storlekarna 42:1 och 32:1.
Välj 2 och sök sedan efter kundens namn.

Välj 5 för att se antal bokningar och par per datum.

Alternativ 3 ändrar bokningsdatum och alternativ 4 avbokar.
