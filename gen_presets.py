# Génère Source/Presets.h : 50 presets d'origine + 105 presets (21 catégories x 5)
O = [
# name, cat, depth,detail,atk,rel,hard,stereo,tilt,scale,lowf,highf,f1,l1,f2,l2,focus
("Smooth Vocal","Classic Vocals",6,5,5,3,0,1,0,.5,200,9000,600,.35,3500,.85,0),
("Airy Vocal Smooth","Classic Vocals",4.5,4,6,4,0,1,.2,.4,250,16000,900,.3,5500,.7,0),
("Harsh Vocal Tamer","Classic Vocals",7,6,3.5,3,0,1,0,.55,700,9000,1200,.3,3200,.95,1),
("Sibilance De-Piercer","Classic Vocals",7.5,7,2,2.5,1,1,0,.5,800,14000,1300,.3,7500,.95,4),
("Proximity Fix","Classic Vocals",6,4,5,4,0,1,-.3,.5,60,3000,150,.8,900,.3,3),
("Warm Vocal Cleanup","Classic Vocals",5,4,5,5,0,1,-.2,.45,100,6000,300,.7,1500,.5,2),
("Rap Vocal Control","Classic Vocals",7,6,2,2,1,.8,.1,.6,150,12000,500,.45,3500,.85,0),
("Pop Vocal Gloss","Classic Vocals",5,5,4,3,0,1,.3,.45,200,16000,700,.3,4500,.9,1),
("Soft Whisper Vocal","Classic Vocals",4,3,6,5,0,1,.2,.4,300,14000,1000,.35,6000,.75,0),
("Backing Vocals Blend","Classic Vocals",5.5,3.5,6,5,0,1,0,.5,150,10000,500,.5,2500,.6,2),
("Live Vocal Rescue","Classic Vocals",8,6,3,2.5,1,1,0,.7,100,12000,400,.6,3000,.85,2),
("Nasal Vocal Cut","Classic Vocals",6.5,7,4,3,0,1,0,.5,300,6000,700,.5,1300,.9,0),
("Drum Bus Smoother","Classic Drums",5,4,5,4,0,1,0,.5,100,14000,500,.4,4000,.8,0),
("Overhead Harsh Tamer","Classic Drums",6.5,5,4,3,0,1,.1,.55,600,12000,1200,.3,3500,.95,1),
("Snare Ring Killer","Classic Drums",7.5,8,2.5,2,1,1,0,.6,200,6000,500,.9,1500,.4,2),
("Kick Boxiness Cut","Classic Drums",6,6,4,3,0,1,-.2,.5,40,2000,250,.9,800,.4,2),
("Tom Resonance Control","Classic Drums",7,8,3,3.5,1,1,0,.6,60,3000,200,.8,900,.6,2),
("Hi-Hat Bite Smoother","Classic Drums",6,5,3,2.5,0,1,.3,.5,1000,18000,2000,.3,8000,.95,4),
("Acoustic Guitar Smooth","Guitars",5,5,5,4,0,1,0,.5,150,12000,500,.4,3500,.8,0),
("Electric Fizz Tamer","Guitars",6.5,5,4,3,0,1,.2,.55,600,10000,1500,.3,5000,.95,1),
("Distortion Tamer","Guitars",7,6,3,3,1,1,.1,.6,300,9000,900,.4,3500,.9,1),
("Clean Guitar Sparkle","Guitars",4,4,6,4,0,1,.3,.4,200,16000,800,.3,6000,.8,0),
("Acoustic Boom Fix","Guitars",6,5,5,4,0,1,-.3,.5,60,3000,150,.85,900,.35,3),
("Pluck Harshness Tamer","Guitars",6,6,3,3,0,1,.1,.5,400,11000,1000,.35,4000,.9,1),
("Bass Mud Cleaner","Bass Classic",6,5,5,4,0,1,-.2,.5,30,3000,120,.8,700,.4,3),
("Bass Guitar Tight","Bass Classic",5.5,6,4,3,0,1,0,.5,40,4000,150,.7,900,.5,2),
("Sub Resonance Control","Bass Classic",7,8,5,5,1,1,-.3,.6,20,2000,100,.9,600,.3,2),
("Slap Bass Smooth","Bass Classic",5,5,3,3,0,1,.2,.5,60,8000,300,.4,2500,.85,1),
("Piano Smooth","Keys",5,5,5,4,0,1,0,.5,100,12000,400,.4,3000,.8,0),
("Synth Harshness Tamer","Keys",7,5,3,3,0,1,.1,.55,300,16000,1000,.35,5000,.95,1),
("Electric Piano Mellow","Keys",5,4,5,4,0,1,-.1,.45,120,9000,400,.5,2500,.7,0),
("Pad Clarity","Keys",5,3,7,6,0,1,0,.45,150,14000,500,.6,3000,.5,2),
("Violin Screech Tamer","Strings & Brass",7,6,3,3,0,1,.1,.6,600,14000,1500,.3,4500,.95,1),
("Cello Warmth","Strings & Brass",5,4,5,4,0,1,-.2,.5,80,6000,250,.6,1500,.7,0),
("Brass Bite Control","Strings & Brass",6.5,5,3,3,0,1,0,.55,400,10000,900,.3,3500,.9,1),
("Orchestral Strings Smooth","Strings & Brass",4.5,3.5,6,5,0,1,0,.45,150,14000,600,.4,4000,.7,0),
("Podcast Voice Clean","Speech",6,5,4,3,0,1,0,.5,100,10000,300,.7,3000,.8,2),
("Voiceover Broadcast","Speech",5.5,4,5,4,0,1,-.1,.5,80,12000,250,.6,3500,.85,0),
("Dialogue Room Resonance","Speech",8,8,3,3,1,1,0,.7,150,8000,500,.8,2000,.7,2),
("Interview Smooth","Speech",6.5,5,4,3,0,1,0,.55,120,9000,400,.6,3000,.85,0),
("Phone Call Rescue","Speech",7.5,6,3,2.5,1,1,0,.65,200,6000,700,.5,2500,.9,1),
("Mix Bus Gentle","Mix Classic",3,3,6,5,0,1,0,.35,100,16000,500,.4,4000,.7,0),
("Mix Harshness Control","Mix Classic",5,4,5,4,0,1,.1,.5,800,14000,1500,.3,3500,.9,1),
("Mix Mud Reducer","Mix Classic",5,4,5,4,0,1,-.3,.5,60,3000,150,.8,900,.4,3),
("Bright Mix Tamer","Mix Classic",4.5,4,5,4,0,1,.3,.45,1000,18000,1800,.3,7000,.9,4),
("Stereo Mix Resonance Hunter","Mix Classic",6,7,4,3,0,.7,0,.55,100,16000,400,.7,3000,.8,2),
("Extreme Resonance Hunter","Creative",10,9,2,2,1,1,0,1.0,50,18000,300,.9,4000,.95,2),
("Spectral Flatten","Creative",8,2,5,4,0,1,0,.8,40,20000,300,.8,3000,.8,0),
("Low-End Focus Tilt","Creative",6,5,5,4,0,1,-.8,.5,100,14000,400,.5,3500,.8,0),
("Treble Focus Tilt","Creative",6,5,5,4,0,1,.8,.5,100,14000,400,.5,3500,.8,0),
]
O = O[:49] + O[49:]  # 50 au total (voir liste)

# base: depth,detail,atk,rel,hard,stereo,tilt,scale,lowf,highf,f1,l1,f2,l2,focus
C = [
("Drum",(5,5,4,3,0,1,0,.5,100,14000,500,.4,4000,.8,0),1,["Drum Glue Smooth","Drum Bus Balanced","Drum Punch Tight","Drum Bright Tamer","Drum Heavy Control"]),
("Mélodies",(5,4,5,4,0,1,0,.45,150,14000,600,.4,3500,.8,0),2,["Melody Soft Blend","Melody Balanced","Melody Clear Tight","Melody Presence Tamer","Melody Heavy Clean"]),
("Vocals",(6,5,5,3,0,1,0,.5,200,9000,600,.35,3500,.85,0),1,["Vocal Silk","Vocal Natural","Vocal Tight Control","Vocal Harsh Tamer","Vocal Heavy Rescue"]),
("Kick",(6,6,4,3,0,1,-.2,.5,40,2500,150,.8,800,.4,2),3,["Kick Soft Round","Kick Balanced","Kick Tight Punch","Kick Sub Control","Kick Box Killer"]),
("Snare",(7,7,2.5,2.5,1,1,0,.55,150,10000,500,.8,2500,.6,2),1,["Snare Soft Body","Snare Balanced","Snare Tight Crack","Snare Harsh Tamer","Snare Ring Killer"]),
("Rimshot",(7,7,2,2,1,1,.1,.6,300,12000,900,.5,3500,.9,1),1,["Rimshot Soft Click","Rimshot Balanced","Rimshot Tight Snap","Rimshot Bite Tamer","Rimshot Ring Killer"]),
("Clap",(6,6,3,3,0,1,.1,.55,300,12000,800,.4,3500,.9,1),4,["Clap Soft Smooth","Clap Balanced","Clap Tight Snap","Clap Sizzle Tamer","Clap Heavy Clean"]),
("Hat-Hit",(6,5,3,2.5,0,1,.3,.5,1000,18000,2000,.3,8000,.95,4),1,["Hat Soft Air","Hat Balanced","Hat Tight Tick","Hat Sizzle Tamer","Hat Heavy Smooth"]),
("Toms",(7,8,3,3.5,1,1,0,.6,60,3000,200,.8,900,.6,2),3,["Tom Soft Body","Tom Balanced","Tom Tight Punch","Tom Boom Control","Tom Ring Killer"]),
("Percs",(6,6,3,3,0,1,.1,.5,300,14000,900,.4,4500,.85,0),1,["Perc Soft Blend","Perc Balanced","Perc Tight Hit","Perc Bite Tamer","Perc Heavy Control"]),
("Percussion",(5.5,5,4,3.5,0,1,0,.5,150,14000,600,.4,4000,.8,0),2,["Percussion Soft Warm","Percussion Balanced","Percussion Tight Groove","Percussion Presence Tamer","Percussion Heavy Clean"]),
("Shaker",(5,5,3,2.5,0,1,.3,.45,1000,18000,2000,.3,8000,.9,4),1,["Shaker Soft Air","Shaker Balanced","Shaker Tight Grain","Shaker Sizzle Tamer","Shaker Heavy Smooth"]),
("Piano",(5,5,5,4,0,1,0,.5,100,12000,400,.4,3000,.8,0),2,["Piano Soft Velvet","Piano Balanced","Piano Tight Clarity","Piano Presence Tamer","Piano Heavy Clean"]),
("Pad",(5,3,7,6,0,1,0,.45,150,14000,500,.6,3000,.5,2),1,["Pad Soft Cloud","Pad Balanced","Pad Tight Clarity","Pad Mud Control","Pad Heavy Clean"]),
("Synthé",(6.5,5,3.5,3,0,1,.1,.55,300,16000,1000,.35,5000,.95,1),2,["Synth Soft Blend","Synth Balanced","Synth Tight Control","Synth Harsh Tamer","Synth Heavy Clean"]),
("Bass",(6,5,5,4,0,1,-.2,.5,30,3000,120,.8,700,.4,3),2,["Bass Soft Warm","Bass Balanced","Bass Tight Punch","Bass Mud Control","Bass Heavy Clean"]),
("Guitare",(5.5,5,4.5,3.5,0,1,.1,.5,150,12000,500,.4,3500,.85,0),1,["Guitar Soft Warm","Guitar Balanced","Guitar Tight Clean","Guitar Fizz Tamer","Guitar Heavy Control"]),
("Vocal Lead",(6.5,6,4,3,0,1,0,.55,150,10000,500,.4,3500,.9,1),4,["Lead Soft Air","Lead Balanced","Lead Tight Control","Lead Sibilance Tamer","Lead Heavy Rescue"]),
("Vocal Refrain-Chorale",(5.5,3.5,6,5,0,1,0,.5,150,10000,500,.5,2500,.6,2),1,["Chorus Soft Blend","Chorus Balanced","Chorus Tight Stack","Chorus Harsh Tamer","Chorus Heavy Clean"]),
("Mixage",(4,4,6,5,0,1,0,.4,100,16000,500,.4,4000,.75,0),1,["Mix Soft Glue","Mix Balanced","Mix Tight Clean","Mix Harsh Tamer","Mix Heavy Control"]),
("Mastering",(2.5,3,7,6,0,1,.05,.3,80,18000,600,.35,5000,.65,0),1,["Master Soft Touch","Master Balanced","Master Tight Clean","Master Harsh Tamer","Master Surgical"]),
]

def clamp(v,a,b): return max(a,min(b,v))
def fix(r):
    n,c,d,dt,a,rl,h,st,t,sc,lf,hf,f1,l1,f2,l2,fo = r
    d=clamp(d,0,10); dt=clamp(dt,0,10); a=clamp(a,0,10); rl=clamp(rl,0,10)
    t=clamp(t,-1,1); sc=clamp(sc,0,1); l1=clamp(l1,0,1); l2=clamp(l2,0,1)
    lf=clamp(lf,20,1000); f1=clamp(f1,100,2500); f1=max(f1,lf/0.75+1)
    f1=min(f1,2500); f2=clamp(f2,600,12000); f2=max(f2,f1*1.2); f2=min(f2,12000)
    hf=clamp(hf,2000,20000); hf=max(hf,f2/0.8+1); hf=min(hf,20000)
    assert lf<=f1*0.75+1e-6 and f1<f2 and f2<=hf*0.8+1e-6,(n,lf,f1,f2,hf)
    return (n,c,d,dt,a,rl,int(h),st,t,sc,round(lf),round(hf),round(f1),l1,round(f2),l2,fo)

rows=[fix(r) for r in O]
for cat,b,sf,names in C:
    d,dt,a,rl,h,st,t,sc,lf,hf,f1,l1,f2,l2,fo = b
    var=[
     (d-1.8,dt-1,a+1,rl+1,0,st,t,sc-.1,lf,hf,f1,l1,f2,l2,fo),
     (d,dt,a,rl,h,st,t,sc,lf,hf,f1,l1,f2,l2,fo),
     (d+.8,dt+1.5,a-1,rl-.8,1,st,t,sc,lf,hf,f1,l1,f2,l2,fo),
     (d+.5,dt+.5,a,rl,h,st,t+.1,sc,lf,hf,f1,l1,f2,min(1,l2+.1),sf),
     (d+2,dt+2,a-1.5,rl-1,1,st,t,sc+.2,lf,hf,f1,l1,f2,l2,fo)]
    for nm,v in zip(names,var):
        rows.append(fix((nm,cat)+v))

def fmt(x):
    t="%g"%x
    if "." not in t and "e" not in t: t+=".0"
    return t+"f"
out=["#pragma once","#include <iterator>","","namespace osiris","{","struct Preset","{",
"    const char* name; const char* cat;","    float depth, detail, attack, release; int hard;",
"    float stereo, tilt, scale, lowf, highf, f1, l1, f2, l2; int focus;","};","",
"inline constexpr Preset kPresets[] = {"]
for r in rows:
    out.append('    {"%s", "%s", %s},'%(r[0],r[1],", ".join(fmt(float(x)) if i in (2,3,4,5,7,8,9,10,11,12,13,14,15) else str(int(x)) for i,x in enumerate(r) if i>=2)))
out+=["};","inline constexpr int kNumPresets = (int) std::size (kPresets);","} // namespace osiris",""]
open("Source/Presets.h","w",encoding="utf-8").write("\n".join(out))
print(len(rows),"presets")
