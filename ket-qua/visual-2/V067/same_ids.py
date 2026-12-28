from pathlib import Path
import hashlib,json,glob,os
root=Path('/kaggle/input/datasets/b20dccn616nguynhutun/sketchy/Sketchy')
sha=lambda rows:hashlib.sha256('\n'.join(rows).encode()).hexdigest()
spec=[[['airplane', 'bell', 'butterfly', 'camel', 'chicken', 'cup', 'deer', 'harp', 'horse', 'parrot', 'pineapple', 'ray', 'rifle', 'scissors', 'snail', 'squirrel', 'swan', 'tank', 'teddy_bear', 'tree', 'umbrella', 'volcano', 'wheelchair', 'windmill', 'wine_bottle'], ['29a43dcf5f73b526c875d793e8d761fe9177a87569c4e56ba862c08c39825b7e', '2ceb483d56e3367320ce7c4df566fa72fc73595c260dd4e963d4ef4f7b175b12']], [['bat', 'cabin', 'cow', 'dolphin', 'door', 'giraffe', 'helicopter', 'mouse', 'pear', 'raccoon', 'rhinoceros', 'saw', 'scissors', 'seagull', 'skyscraper', 'songbird', 'sword', 'tree', 'wheelchair', 'windmill', 'window'], ['4121b063536b15de769a78833bcfda71c7c42f2cd0438125c8a0ed2cffac457e', 'c3efb0634fb6a0072690a01ba06952c855873a941a74c6299193ccb69f4822c6']]]
shared=sorted(set(spec[0][0])&set(spec[1][0]))
records=[]
for mode,idx in [('photo',0),('sketch',1)]:
 all_rows=[]
 for names,hashes in spec:
  paths=sorted(Path(f) for c in names for f in glob.glob(str(root/mode/c/'*')) if os.path.isfile(f))
  rows=[p.relative_to(root).as_posix() for p in paths]
  assert len(set(rows))==len(rows) and sha(rows)==hashes[idx]
  all_rows.append(rows)
 for c in shared:
  parts=[[j for j,k in enumerate(ls) if k.startswith(mode+'/'+c+'/')] for ls in all_rows]
  sub=[[ls[j] for j in ix] for ix,ls in zip(parts,all_rows)]
  assert sub[0]==sub[1] and all(l==list(range(l[0],l[0]+len(l))) for l in parts)
  records.append([mode,c,len(sub[0]),parts[0][0],parts[1][0],sha(sub[0])])
print(json.dumps(records))
