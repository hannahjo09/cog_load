import csv, glob, os, sys
def lev(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p=d[:]; d[0]=i
        for j,y in enumerate(b,1): d[j]=min(p[j]+1,d[j-1]+1,p[j-1]+(x!=y))
    return d[-1]
part={}
for f in glob.glob(os.path.join(sys.argv[2],"part_R*.tsv")):
    for r in csv.DictReader(open(f),delimiter="\t"): part[r["participant_id"]]=r
w=csv.writer(open(sys.argv[3],"w",newline=""))
w.writerow(["participant_id","release","task","age","sex"]+[f"b{i}_pos_acc" for i in range(1,6)]+[f"b{i}_edit_acc" for i in range(1,6)]+["mean_edit_acc","gain_edit_b5_minus_b1","eeg_s3_path"])
for f in sorted(glob.glob(os.path.join(sys.argv[1],"*_events.tsv"))):
    sub=os.path.basename(f).split("_")[0]; t="seqLearning8target" if "8target" in f else "seqLearning6target"
    pos=[];ed=[]
    for r in csv.DictReader(open(f),delimiter="\t"):
        if r.get("user_answer","n/a") not in ("n/a",""):
            ua=r["user_answer"].split("-");ca=r["correct_answer"].split("-")
            pos.append(sum(i<len(ua) and ua[i]==c for i,c in enumerate(ca))/len(ca)); ed.append(1-lev(ua,ca)/len(ca))
    if len(ed)!=5: continue
    p=part.get(sub,{}); rel=p.get("release_number","")
    w.writerow([sub,rel,t,p.get("age"),p.get("sex")]+[round(x,3) for x in pos]+[round(x,3) for x in ed]+[round(sum(ed)/5,3),round(ed[4]-ed[0],3),f"s3://nmdatasets/NeurIPS25/{rel}_L100_bdf/{sub}/eeg/{sub}_task-{t}_eeg.bdf"])
