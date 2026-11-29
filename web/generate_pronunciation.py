#!/usr/bin/env python3
"""Generate a reproducible French neural audio bank for static hosting."""
import os
import hashlib
import json
import sqlite3
import subprocess
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL = 'hexgrad/Kokoro-82M'
REVISION = 'f3ff3571791e39611d31c381e3a41a3af07b4987'
VOICE = 'ff_siwis'


def normalize(text):
    return ' '.join(unicodedata.normalize('NFC', text).replace('’', "'").replace('ʼ', "'").split())


def targets(db):
    queries = (
        'SELECT example_fr FROM pronunciation_items ORDER BY lesson_id,position',
        'SELECT example_fr FROM lessons WHERE example_fr IS NOT NULL ORDER BY day_number',
        'SELECT front FROM flashcards WHERE direction=\'fr_en\' ORDER BY id',
        'SELECT french FROM conversation_words ORDER BY rank',
        'SELECT french FROM lexemes',
        'SELECT infinitive FROM verbs',
        'SELECT lemma FROM pronominal_verbs',
        'SELECT form FROM lexical_inflections',
        'SELECT example_fr FROM conversation_words',
        'SELECT example_fr FROM sentence_patterns',
        'SELECT utterance_fr FROM dialogue_turns',
        'SELECT form FROM conjugations',
        'SELECT form FROM conjugation_variants',
        'SELECT form FROM verb_participles',
        'SELECT form FROM pronominal_conjugations',
        'SELECT value FROM pronominal_conjugations, json_each(pronominal_conjugations.variants_json)',

    )
    texts={normalize(text) for query in queries for (text,) in db.execute(query) if text.strip() and '/' not in text}
    # Include every published reference-panel playback string, including original
    # examples assembled by export_reference.py rather than stored in SQLite.
    for path in (HERE/'data/reference').glob('*-*.json'):
        for record in json.loads(path.read_text()).values():
            values=[record.get('word','')]
            values += [x['fr'] for x in record.get('examples',[])]
            values += [x['example_fr'] for x in record.get('patterns',[])]
            for field in ('forms','variants','participles','inflections'):
                for value in record.get(field,[]):
                    if isinstance(value,list): values.append(value[3])
                    else:
                        values.append(value.get('form',''))
                        values.extend(value.get('variants',[]))
            texts.update(normalize(v) for v in values if v.strip() and '/' not in v)
    return sorted(texts)


def main():
    with sqlite3.connect(HERE.parent/'french_course/french_course.sqlite') as db:
        phrases = targets(db)
    shards=int(os.environ.get('AUDIO_SHARDS','1'))
    shard=int(os.environ.get('AUDIO_SHARD','0'))
    assert 0 <= shard < shards
    phrases=[t for t in phrases if int(hashlib.sha256(t.encode()).hexdigest(),16)%shards==shard]
    out = HERE/'audio'
    out.mkdir(exist_ok=True)
    cached={text:hashlib.sha256(f'{REVISION}\n{VOICE}\n{text}'.encode()).hexdigest()[:24]+'.mp3' for text in phrases}
    if all((out/name).is_file() and (out/name).stat().st_size>100 for name in cached.values()):
        (out/'index.json').write_text(json.dumps({'locale':'fr-FR','model':MODEL,'revision':REVISION,'voice':VOICE,'clips':cached},ensure_ascii=False)+'\n',encoding='utf-8')
        print(f'Validated {len(cached)} cached clips; no model execution required')
        return
    if os.environ.get('AUDIO_VERIFY_CACHE')=='1':
        raise SystemExit(1)
    import numpy as np
    import torch
    from huggingface_hub import hf_hub_download
    from imageio_ffmpeg import get_ffmpeg_exe
    from kokoro import KModel, KPipeline

    torch.set_num_threads(2)
    def download(filename):
        return hf_hub_download(MODEL, filename, revision=REVISION)

    clips = {}
    model = KModel(repo_id=MODEL, config=download('config.json'), model=download('kokoro-v1_0.pth')).eval()
    voice = torch.load(download(f'voices/{VOICE}.pt'), map_location='cpu', weights_only=True)
    pipeline = KPipeline(lang_code='f', repo_id=MODEL, model=model, device='cpu')
    ffmpeg = get_ffmpeg_exe()
    for i, text in enumerate(phrases, 1):
        if i % 250 == 0:
            print(f'Preparing clip {i}/{len(phrases)}', flush=True)
        filename = hashlib.sha256(f'{REVISION}\n{VOICE}\n{text}'.encode()).hexdigest()[:24]+'.mp3'
        file = out/filename
        if not file.is_file():
            with torch.inference_mode():
                chunks = [r.audio.detach().cpu().numpy() for r in pipeline(text, voice=voice) if r.audio is not None]
            if not chunks:
                raise ValueError(f'No speech generated for {text!r}')
            audio = np.concatenate(chunks).astype('<f4')
            if len(audio) < 2400 or not np.isfinite(audio).all() or float(np.abs(audio).max()) < 0.001:
                raise ValueError(f'Invalid speech generated for {text!r}')
            tmp = file.with_suffix('.tmp')
            subprocess.run([ffmpeg,'-v','error','-y','-f','f32le','-ar','24000','-ac','1','-i','pipe:0','-codec:a','libmp3lame','-b:a','48k','-f','mp3',str(tmp)],input=audio.tobytes(),check=True,timeout=30)
            tmp.replace(file)
        clips[text] = filename
    (out/'index.json').write_text(json.dumps({'locale':'fr-FR','model':MODEL,'revision':REVISION,'voice':VOICE,'clips':clips},ensure_ascii=False)+'\n',encoding='utf-8')
    print(f'Generated index for {len(clips)} French neural clips')


if __name__=='__main__':
    main()
