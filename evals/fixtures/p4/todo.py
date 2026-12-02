import sys, json, os
F = "todos.json"
def load(): return json.load(open(F)) if os.path.exists(F) else []
def save(t): json.dump(t, open(F, "w"))
a = sys.argv[1:]
if not a: print("usage: todo.py add|list|done|del ..."); sys.exit()
t = load()
if a[0] == "add": t.append({"text": " ".join(a[1:]), "done": False}); save(t)
elif a[0] == "list":
    for i, x in enumerate(t): print(i, x["text"], x["done"])
elif a[0] == "done": t[int(a[1])]["done"] = True; save(t)
elif a[0] == "del": del t[int(a[1])]; save(t)
else: print("bad command")
