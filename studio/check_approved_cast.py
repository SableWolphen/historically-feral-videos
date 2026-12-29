"""Private end-to-end synthesis check; requires installed Pocket and Whisper models."""
import argparse, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools/hf'))
import voice
import soundfile as sf

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    args=p.parse_args()
    args.output.mkdir(parents=True,exist_ok=False)
    lines={'her':'All right, sweetheart. History has a rather strange story for you today.',
           'him':'Wait, seriously? I have a feeling I am going to regret asking.'}
    for role,line in lines.items():
        audio=voice.synth(line,voice=role)
        sf.write(args.output/f'{role}.wav',audio,voice.SR)
        print(role,round(len(audio)/voice.SR,2),'seconds. Compare with the approved reference by ear.')
if __name__=='__main__':main()
