# VTT Translator 🌍

Traduceți automat fișiere VTT (subtitluri video) **în limba română** folosind Claude API de la Anthropic.

## 📋 Caracteristici

- ✅ Traduce fișiere VTT în română din **orice limbă**
- ✅ Păstrează timing-ul original al subtitle-urilor
- ✅ Folosește **Claude API** (fără librării terțe de traducere)
- ✅ Procesare batch pentru optimizarea costurilor API
- ✅ Simplu și rapid de folosit

## 🚀 Instalare

### 1. Clonează repository-ul

```bash
git clone <url-repository>
cd katacoda-scenarios
```

### 2. Instalează dependențele

```bash
pip install -r requirements.txt
```

### 3. Configurează API Key-ul Anthropic

Creează un fișier `.env` în directorul proiectului:

```bash
cp .env.example .env
```

Editează fișierul `.env` și adaugă cheia ta API Anthropic:

```
ANTHROPIC_API_KEY=sk-ant-your-actual-api-key-here
```

**Cum obții o cheie API:**
1. Vizitează [https://console.anthropic.com/](https://console.anthropic.com/)
2. Creează un cont sau autentifică-te
3. Navighează la secțiunea API Keys
4. Generează o cheie nouă

## 💻 Utilizare

### Comandă de bază

```bash
python vtt_translator.py <fisier_intrare.vtt>
```

Aceasta va crea un fișier tradus cu sufixul `_ro`: `fisier_intrare_ro.vtt`

### Specificare fișier de ieșire

```bash
python vtt_translator.py input.vtt output_custom.vtt
```

### Exemplu concret

```bash
# Traduce fișierul exemplu inclus
python vtt_translator.py example.vtt

# Rezultat: example_ro.vtt (tradus în română)
```

## 📝 Exemplu

**Fișier original (example.vtt):**
```
WEBVTT

00:00:00.000 --> 00:00:03.500
Hello! Welcome to this video tutorial.

00:00:03.500 --> 00:00:07.000
Today we will learn about Python programming.
```

**După traducere (example_ro.vtt):**
```
WEBVTT

00:00:00.000 --> 00:00:03.500
Bună! Bine ați venit la acest tutorial video.

00:00:03.500 --> 00:00:07.000
Astăzi vom învăța despre programare Python.
```

## 🔧 Cum funcționează

1. **Parsare**: Scriptul citește fișierul VTT și extrage toate subtitle-urile
2. **Procesare batch**: Grupează subtitle-urile în batch-uri (implicit 5) pentru eficiență
3. **Traducere**: Trimite fiecare batch la Claude API pentru traducere în română
4. **Salvare**: Creează un nou fișier VTT cu textul tradus, păstrând timing-ul original

## ⚙️ Parametri avansați

Poți modifica dimensiunea batch-ului în cod (linia 96 din `vtt_translator.py`):

```python
translate_vtt_file(input_file, output_file, batch_size=10)  # implicit: 5
```

Batch-uri mai mari = mai puține apeluri API (mai ieftin), dar traduceri mai lungi per request.

## 📦 Dependențe

- `anthropic` - SDK oficial pentru Claude API
- `webvtt-py` - Parser și editor pentru fișiere VTT
- `python-dotenv` - Gestionare variabile de mediu

## 🛡️ Securitate

- **Nu face commit la fișierul `.env`** - acesta este ignorat de Git
- Păstrează-ți cheia API în siguranță
- Nu partaja cheia API publically

## 💡 Sfaturi

- **Costuri API**: Fiecare apel la Claude API are un cost. Batch-urile mai mari reduc numărul de apeluri.
- **Calitate traducere**: Claude oferă traduceri de înaltă calitate, contextuale.
- **Limbi suportate**: Claude suportă traducerea din/în majoritatea limbilor majore.

## 🐛 Depanare

### Eroare: "ANTHROPIC_API_KEY nu este setat"
- Verifică că ai creat fișierul `.env`
- Verifică că ai adăugat cheia API în format corect
- Verifică că rulezi scriptul din același director cu `.env`

### Eroare la parsarea VTT
- Verifică că fișierul este în format VTT valid
- Verifică encoding-ul fișierului (ar trebui UTF-8)

### Traduceri incomplete
- Verifică conexiunea la internet
- Verifică că API key-ul este valid și are credit
- Verifică log-urile pentru erori specifice

## 📄 Licență

Acest proiect este open source și disponibil pentru uz personal și comercial.

## 🤝 Contribuții

Contribuțiile sunt binevenite! Simte-te liber să:
- Raportezi bug-uri
- Sugerezi funcționalități noi
- Trimiți pull requests

## 📧 Contact

Pentru întrebări sau sugestii, deschide un issue pe GitHub.

---

**Made with ❤️ using Claude AI**
