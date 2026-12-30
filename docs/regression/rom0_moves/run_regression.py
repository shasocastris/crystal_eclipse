"""Resumable regression run: run_regression.py [WORKERS=1]. Passed jobs are skipped for the same ROM."""
import os,sys
HARNESS=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../harness'))
sys.path.insert(0,HARNESS)
from gb import REPO
OUT=os.path.join(os.path.dirname(REPO),'rom0_moves_run')+'/'
import importlib,time,hashlib
from multiprocessing import Pool
import runner
runner.SUITES=["suite_battle_moves","v10_battle","v10_story","suite_obedience","suite_scenes","suite_direct","suite_repro","suite_save","suite_weather","v10_overworld","suite_evolve_location"]
for m in runner.SUITES: importlib.import_module(m)
from registry import TESTS
import v10_overworld as v
import json
LOG=OUT+"regression.jsonl"
SM="v10_overworld.ow_smoke_all_maps"; orig=v._maps_table; ROM=runner.REPO+"/crystal_eclipse_debug.gbc"
def job(j):
    n,i=j
    v._maps_table=(lambda:[m for m in orig() if m[0]][i::40]) if i is not None else orig
    r=runner._run_one((n,ROM,OUT+"sh")); r["i"]=i; return r
if __name__=="__main__":
    big={"scenes.battle_tower_full_streak":125,"scenes.battle_tower_prize_with_full_pack":126,"v10_overworld.ow_smoke_changed_maps":139,"scenes.deity_story_gates":50,"v10_overworld.ow_red_rematch_after_whiteout":42,"v10_overworld.ow_fly_every_point":37}
    w=lambda n:big.get(n,60 if n.startswith("battle_moves") else 10)
    jobs=sorted([(n,None) for n in TESTS if n!=SM]+[(SM,i) for i in range(40)],key=lambda j:-w(j[0]))
    rom=hashlib.md5(open(ROM,"rb").read()).hexdigest()
    done={(d["test"],d["i"]):d for d in map(json.loads,open(LOG)) if d["rom"]==rom and d["status"]=="pass"} if os.path.exists(LOG) else {}
    jobs=[j for j in jobs if j not in done]
    t=time.time(); c={"already passed":len(done)}; maps=sum(d["maps"] for d in done.values()); print("jobs",len(jobs),flush=True)
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 1) as p:
        for r in p.imap_unordered(job,jobs,chunksize=1):
            c[r["status"]]=c.get(r["status"],0)+1
            m=r["detail"]["maps"] if r["i"] is not None and r["status"]=="pass" else 0; maps+=m
            with open(LOG,"a") as f: f.write(json.dumps({"rom":rom,"test":r["test"],"i":r["i"],"status":r["status"],"maps":m})+"\n")
            print(r["status"],r["test"],r["i"],r["seconds"],"" if r["status"]=="pass" else str(r["detail"])[-500:],flush=True)
    print("DONE",c,"smoke maps",maps,"tests",len(TESTS),round(time.time()-t),flush=True)
