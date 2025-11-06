#!/usr/bin/env python3
"""
VTT Translator - Traduce fișiere VTT în română folosind Claude API
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import anthropic
import webvtt

# Încarcă variabilele de mediu din .env
load_dotenv()


def translate_text_with_claude(text: str, api_key: str) -> str:
    """
    Traduce text în română folosind Claude API.

    Args:
        text: Textul de tradus
        api_key: Cheia API Anthropic

    Returns:
        Textul tradus în română
    """
    client = anthropic.Anthropic(api_key=api_key)

    prompt = f"""Traduce următorul text în limba română.
Răspunde DOAR cu traducerea, fără explicații sau text suplimentar.
Păstrează formatarea și structura textului original (linii noi, punctuație, etc).

Text de tradus:
{text}"""

    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return message.content[0].text.strip()


def translate_vtt_file(input_file: str, output_file: str = None, batch_size: int = 5):
    """
    Traduce un fișier VTT în română.

    Args:
        input_file: Calea către fișierul VTT de intrare
        output_file: Calea către fișierul VTT de ieșire (opțional)
        batch_size: Numărul de subtitle-uri de procesat o dată (optimizare costuri API)
    """
    # Verifică dacă fișierul există
    if not os.path.exists(input_file):
        print(f"❌ Eroare: Fișierul {input_file} nu există!")
        sys.exit(1)

    # Obține API key
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        print("❌ Eroare: ANTHROPIC_API_KEY nu este setat!")
        print("Creează un fișier .env și adaugă cheia ta API.")
        print("Vezi .env.example pentru detalii.")
        sys.exit(1)

    # Determină numele fișierului de ieșire
    if output_file is None:
        input_path = Path(input_file)
        output_file = str(input_path.parent / f"{input_path.stem}_ro{input_path.suffix}")

    print(f"📖 Citesc fișierul: {input_file}")

    # Parsează fișierul VTT
    try:
        vtt = webvtt.read(input_file)
    except Exception as e:
        print(f"❌ Eroare la parsarea fișierului VTT: {e}")
        sys.exit(1)

    print(f"📝 Găsite {len(vtt)} subtitle-uri")
    print(f"🌍 Încep traducerea în română folosind Claude API...")

    # Traduce subtitle-urile în batch-uri
    translated_count = 0

    for i in range(0, len(vtt), batch_size):
        batch = vtt.captions[i:i + batch_size]

        # Combină textele din batch
        texts_to_translate = []
        for caption in batch:
            texts_to_translate.append(caption.text)

        # Traduce batch-ul
        combined_text = "\n---SEPARATOR---\n".join(texts_to_translate)

        try:
            translated_combined = translate_text_with_claude(combined_text, api_key)
            translated_texts = translated_combined.split("---SEPARATOR---")

            # Actualizează subtitle-urile cu textul tradus
            for j, caption in enumerate(batch):
                if j < len(translated_texts):
                    caption.text = translated_texts[j].strip()
                    translated_count += 1
                    print(f"  ✓ Tradus {translated_count}/{len(vtt)}: {caption.text[:50]}...")

        except Exception as e:
            print(f"⚠️  Eroare la traducerea batch-ului {i//batch_size + 1}: {e}")
            print(f"   Continui cu următorul batch...")
            continue

    # Salvează fișierul VTT tradus
    print(f"💾 Salvez fișierul tradus: {output_file}")
    try:
        vtt.save(output_file)
        print(f"✅ Traducere completă! Fișierul salvat: {output_file}")
    except Exception as e:
        print(f"❌ Eroare la salvarea fișierului: {e}")
        sys.exit(1)


def main():
    """Funcția principală."""
    if len(sys.argv) < 2:
        print("📝 Utilizare: python vtt_translator.py <fisier.vtt> [fisier_iesire.vtt]")
        print("\nExemplu:")
        print("  python vtt_translator.py subtitles.vtt")
        print("  python vtt_translator.py subtitles.vtt subtitles_romana.vtt")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    translate_vtt_file(input_file, output_file)


if __name__ == "__main__":
    main()
