import sys
import tempfile
import unittest
import shutil
import subprocess
import json
import hashlib
import wave
from pathlib import Path

import numpy as np
from scipy.io import wavfile
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools/hf'))
from expressive_duo import frame,acting_controls,stage_assets,ROLES
from preview_duo import read_turns,preview

class ExpressiveDuoTests(unittest.TestCase):
    def test_both_hosts_stable_and_mouths_isolated(self):
        size=(1280,720)
        quiet=np.asarray(frame(1.3,{},'her','shock',1,.5,size))
        speaking=np.asarray(frame(1.3,{'her':.75,'him':.75},'her','shock',1,.5,size))
        self.assertEqual(quiet.shape,(720,1280,3))
        # Speech influences only female side, never the inactive male.
        self.assertTrue(np.array_equal(quiet[:,700:],speaking[:,700:]))
        self.assertGreater(np.mean(np.abs(quiet[:,:600].astype(float)-speaking[:,:600])),.05)
        # The stage and actor boxes stay the same dimensions and positions.
        parts,bg,ov,masks,wh=stage_assets(*size)
        self.assertEqual(parts[0].size,parts[1].size)
        self.assertEqual(masks[0].size,masks[1].size)
        self.assertEqual(bg.size,size)
    def test_approved_voice_asset_integrity(self):
        folder=ROOT/'tools/hf/voices'
        expected={'her':'7e116d045593af6f0cb9010b6aec642ae9a78228fed168f44be27ecb4d3081e3',
                  'him':'3a1ff1979311d745ff0bc9288b042ce79d1f7fedb5a30864bbd1538a5aca69e5'}
        self.assertEqual({q.stem for q in folder.glob('*.wav')},set(expected))
        for role,sha in expected.items():
            path=folder/(role+'.wav')
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),sha)
            with wave.open(str(path),'rb') as f:
                self.assertEqual((f.getnchannels(),f.getframerate(),f.getsampwidth()),(1,24000,2))
    def test_reaction_easing(self):
        a=acting_controls('him',1.3,0,'her','shock',0,0)
        b=acting_controls('him',1.3,0,'her','shock',.8,.5)
        c=acting_controls('him',1.3,0,'her','shock',3,1)
        self.assertTrue(np.allclose(a,c))
        self.assertGreater(b[0],a[0]+.15)
        self.assertGreater(np.linalg.norm(a-b),.3)
    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'),'FFmpeg unavailable')
    def test_preview_renders_and_validates(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);x=np.sin(np.arange(4800)*.08)*.06
            wavfile.write(p/'a.wav',24000,np.int16(x*32767))
            rows=[{'speaker':'her','wav':'a.wav','gap':.05},{'speaker':'him','wav':'a.wav','expression':'shock','gap':.05}]
            audio,spans,roles,expressions=read_turns(rows,p)
            self.assertEqual(roles,list(ROLES))
            self.assertAlmostEqual(len(audio)/24000,.5)
            with self.assertRaises(ValueError):read_turns(rows[::-1],p)
            out=preview(rows,p/'test.mp4',p,(1280,720))
            metadata=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(out)]))
            video=next(s for s in metadata['streams'] if s['codec_type']=='video')
            self.assertEqual((video['width'],video['height'],video['r_frame_rate']),(1280,720,'30/1'))
            self.assertTrue(any(s['codec_type']=='audio' for s in metadata['streams']))
            with self.assertRaises(FileExistsError):preview(rows,out,p,(1280,720))

if __name__=='__main__':unittest.main()
