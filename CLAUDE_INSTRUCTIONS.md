# Instrucțiuni pentru Claude Code - VTT Translator

## 🎯 Scopul Proiectului

Acest proiect este un **translator automat de fișiere VTT** (subtitluri video) care traduce **orice limbă → limba română** folosind **Claude API**.

## 🔄 Workflow Automat

Când utilizatorul furnizează un fișier VTT, Claude Code trebuie să execute următorii pași:

### Pasul 1: Verificare Configurare
```bash
# Verifică dacă .env există și conține API key
if [ -f .env ]; then
    echo "✅ Fișier .env găsit"
else
    echo "⚠️  Creează fișierul .env din .env.example"
    echo "⚠️  Adaugă ANTHROPIC_API_KEY în .env"
fi
```

### Pasul 2: Instalare Dependențe (dacă este prima rulare)
```bash
pip install -r requirements.txt
```

### Pasul 3: Rulare Traducere
```bash
python vtt_translator.py <fisier_furnizat.vtt>
```

### Pasul 4: Verificare Rezultat
- Verifică că fișierul `<fisier_furnizat>_ro.vtt` a fost creat
- Afișează primele linii din fișierul tradus pentru confirmare
- Raportează succesul sau erorile

## 📋 Comenzi Uzuale

### Traducere simplă
```bash
python vtt_translator.py input.vtt
# Output: input_ro.vtt
```

### Traducere cu nume custom
```bash
python vtt_translator.py input.vtt output_custom.vtt
# Output: output_custom.vtt
```

### Testare cu exemplul inclus
```bash
python vtt_translator.py example.vtt
# Output: example_ro.vtt
```

## 🛠️ Depanare Automată

### Problemă: Missing API Key
**Simptom**: `❌ Eroare: ANTHROPIC_API_KEY nu este setat!`

**Soluție**:
1. Verifică existența `.env`
2. Verifică format: `ANTHROPIC_API_KEY=sk-ant-...`
3. Sugerează utilizatorului să obțină key de la https://console.anthropic.com/

### Problemă: Fișier VTT invalid
**Simptom**: `❌ Eroare la parsarea fișierului VTT`

**Soluție**:
1. Verifică că fișierul începe cu `WEBVTT`
2. Verifică formatarea timestamp-urilor: `00:00:00.000 --> 00:00:03.500`
3. Sugerează validare cu: https://quuz.org/webvtt/

### Problemă: Dependențe lipsă
**Simptom**: `ModuleNotFoundError: No module named 'anthropic'`

**Soluție**:
```bash
pip install -r requirements.txt
```

## 🤖 Comportament Automat Claude Code

Când utilizatorul spune:

### "Traduce acest fișier VTT"
→ Claude execută automat:
1. Verifică configurarea
2. Rulează scriptul cu fișierul furnizat
3. Raportează rezultatul

### "Testează translatorul"
→ Claude execută:
```bash
python vtt_translator.py example.vtt
cat example_ro.vtt
```

### "Am o eroare la traducere"
→ Claude:
1. Citește ultimele erori din terminal
2. Aplică depanarea automată din secțiunea de mai sus
3. Propune soluții concrete

### "Modifică batch size la X"
→ Claude editează `vtt_translator.py` linia 96:
```python
translate_vtt_file(input_file, output_file, batch_size=X)
```

## 📁 Structura Proiectului

```
katacoda-scenarios/
├── vtt_translator.py       # Script principal
├── requirements.txt        # Dependențe Python
├── .env.example           # Template pentru configurare
├── .env                   # Configurare (ignorat de Git)
├── example.vtt            # Fișier exemplu pentru testare
├── README.md              # Documentație pentru utilizatori
├── CLAUDE_INSTRUCTIONS.md # Acest fișier (pentru Claude Code)
└── .gitignore            # Fișiere de ignorat
```

## 🔍 Verificări Pre-commit

Înainte de commit, Claude Code verifică:
- [ ] Codul Python este valid (syntax check)
- [ ] Nu există `.env` în staging area (securitate)
- [ ] `requirements.txt` este actualizat
- [ ] README.md este sincronizat cu funcționalitățile

## 💡 Optimizări Viitoare (sugestii)

Când utilizatorul întreabă "Ce îmbunătățiri poți face?":

1. **Suport limbi multiple țintă**: Nu doar română, ci și alte limbi
2. **GUI simplu**: Interface grafică pentru utilizatori non-tehnici
3. **Batch processing**: Procesare multiple fișiere simultan
4. **Preview traducere**: Compară original vs tradus side-by-side
5. **Cache traduceri**: Salvează traduceri pentru reutilizare
6. **API rate limiting**: Handling inteligent pentru limitele API
7. **Progress bar**: Indicator vizual pentru traduceri lungi

## 🚀 Exemplu de Utilizare Completă

```bash
# 1. Setup inițial (doar prima dată)
cp .env.example .env
# Editează .env și adaugă API key
nano .env

# 2. Instalare dependențe
pip install -r requirements.txt

# 3. Test cu exemplul inclus
python vtt_translator.py example.vtt

# 4. Verificare rezultat
cat example_ro.vtt

# 5. Traducere fișier propriu
python vtt_translator.py my_video_subtitles.vtt

# 6. Rezultat: my_video_subtitles_ro.vtt
```

## 📞 Răspunsuri Rapide

| Întrebare | Răspuns |
|-----------|---------|
| "Cum instalez?" | `pip install -r requirements.txt` |
| "Cum obțin API key?" | https://console.anthropic.com/ → API Keys |
| "Cum traduc un fișier?" | `python vtt_translator.py fisier.vtt` |
| "Unde e fișierul tradus?" | În același director, cu sufix `_ro` |
| "Cât costă?" | Depinde de lungimea textului, vezi pricing Anthropic |
| "Ce limbi suportă?" | Orice limbă → română (Claude suportă majoritatea limbilor) |

## 🎬 Demo Rapid

Pentru demo, Claude Code rulează:
```bash
# Arată conținutul original
echo "=== ORIGINAL (Engleză) ==="
head -n 10 example.vtt

# Traduce
python vtt_translator.py example.vtt

# Arată traducerea
echo "=== TRADUS (Română) ==="
head -n 10 example_ro.vtt
```

---

**Notă pentru Claude Code**: Folosește acest fișier ca referință automată pentru a executa task-uri comune fără a mai aștepta instrucțiuni detaliate de la utilizator.
