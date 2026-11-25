"""Export canonical practice content for a separately checked-out UI."""
import json
import sqlite3
import sys
from pathlib import Path

def export(db_path,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    with sqlite3.connect(db_path) as db:
        db.row_factory=sqlite3.Row
        sets=[dict(r) for r in db.execute('SELECT id,level_code AS level,title,topic,cue,context_fr AS context FROM practice_sets ORDER BY rowid')]
        for pack in sets:
            pack['tasks']=[json.loads(r[0]) for r in db.execute('SELECT payload_json FROM practice_items WHERE set_id=? ORDER BY position',(pack['id'],))]
        (out/'catalog.json').write_text(json.dumps([dict(id=p['id'],level=p['level'],title=p['title'],topic=p['topic'],cue=p['cue'],count=len(p['tasks'])) for p in sets],ensure_ascii=False)+'\n')
        for level in ('A0','A1','A2','B1','B2','C1','C2'):
            (out/(level.lower()+'.json')).write_text(json.dumps({p['id']:p for p in sets if p['level']==level},ensure_ascii=False)+'\n')
    return len(sets)

if __name__=='__main__':
    print('Exported practice sets:',export(Path(__file__).with_name('french_course.sqlite'),sys.argv[1]))
