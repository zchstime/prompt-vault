import argparse, difflib, sqlite3
from datetime import datetime, timezone
from pathlib import Path

SCHEMA="""CREATE TABLE IF NOT EXISTS prompts(id INTEGER PRIMARY KEY,name TEXT NOT NULL,body TEXT NOT NULL,tags TEXT NOT NULL,created TEXT NOT NULL); CREATE VIRTUAL TABLE IF NOT EXISTS prompts_fts USING fts5(name,body,tags,content='prompts',content_rowid='id'); CREATE TRIGGER IF NOT EXISTS prompts_ai AFTER INSERT ON prompts BEGIN INSERT INTO prompts_fts(rowid,name,body,tags) VALUES(new.id,new.name,new.body,new.tags); END;"""
def connect(path):
    db=sqlite3.connect(path); db.row_factory=sqlite3.Row; db.executescript(SCHEMA); return db
def save(db,name,body,tags=""):
    cur=db.execute("INSERT INTO prompts(name,body,tags,created) VALUES(?,?,?,?)",(name,body,tags,datetime.now(timezone.utc).isoformat())); db.commit(); return cur.lastrowid
def versions(db,name): return list(db.execute("SELECT * FROM prompts WHERE name=? ORDER BY id",(name,)))
def diff(db,name,a,b):
    rows={r["id"]:r for r in versions(db,name)}
    return "".join(difflib.unified_diff(rows[a]["body"].splitlines(True),rows[b]["body"].splitlines(True),fromfile=f"v{a}",tofile=f"v{b}"))
def search(db,query): return list(db.execute("SELECT p.* FROM prompts_fts f JOIN prompts p ON p.id=f.rowid WHERE prompts_fts MATCH ? ORDER BY bm25(prompts_fts)",(query,)))
def main(argv=None):
    p=argparse.ArgumentParser(description="Version and search prompts in local SQLite"); p.add_argument("--db",default="prompts.db"); sub=p.add_subparsers(dest="cmd",required=True)
    s=sub.add_parser("save"); s.add_argument("name"); s.add_argument("--file",required=True); s.add_argument("--tags",default="")
    l=sub.add_parser("list"); l.add_argument("name"); d=sub.add_parser("diff"); d.add_argument("name"); d.add_argument("a",type=int); d.add_argument("b",type=int)
    q=sub.add_parser("search"); q.add_argument("query")
    a=p.parse_args(argv); db=connect(a.db)
    if a.cmd=="save": print(save(db,a.name,Path(a.file).read_text(),a.tags))
    elif a.cmd=="list": print("\n".join(f"v{r['id']} {r['created']} [{r['tags']}]" for r in versions(db,a.name)))
    elif a.cmd=="diff": print(diff(db,a.name,a.a,a.b))
    else: print("\n".join(f"v{r['id']} {r['name']} [{r['tags']}]" for r in search(db,a.query)))

if __name__ == "__main__": main()
