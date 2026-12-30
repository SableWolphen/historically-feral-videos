import json
import tempfile
import unittest
import subprocess
import shutil
import sys
from pathlib import Path
from unittest.mock import patch
import hf_studio as s

class StudioTests(unittest.TestCase):
    def test_tracker(self):
        data=json.loads((s.ROOT/'posting/tracker.json').read_text())
        r=s.audit(data)
        self.assertEqual(r['shorts'],len(data['videos']))
        self.assertEqual(sum(r['coverage']['youtube'].values()),r['shorts'])
        self.assertEqual(r['duplicates'],[])
    def test_duplicate(self):
        a={'n':'1','title':'The Story'}; b={'n':'1','title':'the story!'}
        self.assertEqual(len(s.audit({'videos':[a,b]})['duplicates']),2)
    def test_evidence(self):
        self.assertTrue(s.research_gate({'story_id':'1','claims':[]}))
        sources=[{'url':f'https://{x}.org/a','publisher':x,'excerpt':'test fixture'} for x in ('one','two')]
        r={'story_id':'1','reviewed_by':'reviewer','reviewed_at':'2026-01-01','claims':[{'claim':'fixture','status':'supported','sources':sources}]}
        self.assertEqual(s.research_gate(r),[])
        r['claims'][0]['status']='disputed'
        self.assertTrue(s.research_gate(r))
    def test_recommend_and_monetization(self):
        rec=s.recommend([{'title':'Existing tale'},{'title':'Completely different'}],{'videos':[{'title':'Existing tale'}]})
        self.assertTrue(rec[-1]['possible_duplicate'])
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'revenue.csv';p.write_text('platform,eligibility,revenue,currency,as_of\nyoutube,unknown,,USD,2026-12-29\n')
            self.assertIsNone(s.monetization(p)[0]['revenue'])
    def test_dashboard_escapes(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'a.html'
            s.dashboard({'videos':[{'n':'1','title':'<script>evil</script>'}]},p)
            self.assertIn('&lt;script&gt;evil',p.read_text())
    def test_metrics(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'m.csv';p.write_text('platform,age_days,views,retention_pct\nyoutube,1,20,40\nyoutube,1,30,60\n')
            self.assertEqual(s.metrics(p)[0]['average_retention_pct'],50)
    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'),'ffmpeg unavailable')
    def test_media_fixture(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'input.mp4';o=Path(d)/'out.mp4'
            subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i','color=c=blue:s=320x240:r=24','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t','1','-c:v','libx264','-c:a','aac','-pix_fmt','yuv420p',str(p)],check=True)
            s.export(p,o,'long')
            result=s.media_gate(o,'long')
            self.assertEqual(result['dimensions'],[1920,1080])
            self.assertEqual(result['fps'],30)
            self.assertFalse(result['pass'],'silent fixture must fail')
            with self.assertRaises(ValueError): s.export(p,o,'long')
            s.thumbnails(p,Path(d)/'thumbs')
            self.assertEqual(len(list((Path(d)/'thumbs').glob('*.jpg'))),3)
            s.design_thumbnails(p,Path(d)/'designs','Unbelievable true history')
            self.assertEqual(len(list((Path(d)/'designs').glob('*.jpg'))),3)
    @unittest.skipUnless(__import__('importlib').util.find_spec('PIL') and (__import__('importlib').util.find_spec('cairo') or __import__('importlib').util.find_spec('cairocffi')), 'Cairo/Pillow unavailable')
    def test_new_host_icons(self):
        sys.path.insert(0,str(s.ROOT/'tools/hf'))
        import host_icons as h
        surface=h.cairo.ImageSurface(h.cairo.FORMAT_ARGB32,1920,1080)
        c=h.cairo.Context(surface)
        with patch.dict(__import__('os').environ,{'HF_HOST_ICONS':'1'}):
            h.draw(c,'her','laugh',.8)
            surface.flush()
            self.assertTrue(any(bytes(surface.get_data())))
            original=bytes(surface.get_data())
            h.draw(c,'him','shock',.7)
            surface.flush()
            self.assertNotEqual(original,bytes(surface.get_data()))
    @unittest.skipUnless(__import__('importlib').util.find_spec('cv2') and __import__('importlib').util.find_spec('PIL'),'OpenCV/Pillow unavailable')
    def test_illustrated_motion_is_continuous(self):
        sys.path.insert(0,str(s.ROOT/'tools/hf'))
        import numpy as np
        from host_icons import morph
        from artwork_motion import STEPS,reaction_amount
        for who in ('her','him'):
            m=morph(who)
            frames=[m.frame(i,0).astype(np.float32) for i in range(0,STEPS+1,4)]
            snap=float(np.mean(np.abs(frames[0]-frames[-1])))
            self.assertGreater(snap,.05)
            self.assertTrue(all(float(np.mean(np.abs(b-a)))<snap for a,b in zip(frames,frames[1:])))
            self.assertTrue(np.array_equal(frames[0][-64:],frames[-1][-64:]))
            self.assertFalse(np.array_equal(m.at(.4,0),m.at(.4,.7)))
        self.assertEqual(reaction_amount('shock',0),0)
        self.assertAlmostEqual(reaction_amount('shock',.675),1)
        self.assertAlmostEqual(reaction_amount('shock',1.35),0)
        self.assertEqual(reaction_amount('neutral',.675),0)
    def test_live_host_motion(self):
        sys.path.insert(0,str(s.ROOT/'tools/hf'))
        from host_motion import performance
        a=performance('her',.10,amplitude=.8)
        b=performance('him',.10,amplitude=0)
        self.assertEqual(a['mouth'],.8);self.assertEqual(b['mouth'],0)
        self.assertGreater(a['blink'],b['blink'])
        self.assertNotEqual(a['look'],performance('her',1.0)['look'])
    @unittest.skipUnless(shutil.which('ffmpeg') and __import__('importlib').util.find_spec('soundfile'),'audio dependencies unavailable')
    def test_approved_voice_references(self):
        sys.path.insert(0,str(s.ROOT/'tools/hf'))
        import voice as v
        import soundfile as sf
        self.assertEqual(v.VOICE,'shorts')
        self.assertEqual(set(v.long_voices()),{'her','him'})
        self.assertEqual(v.long_voices()['him'][0],'him')
        for role in ('her','him'):
            a,sr=sf.read(v.REFERENCES/(role+'.wav'))
            self.assertEqual(sr,24000)
            self.assertEqual(a.ndim,1)
            self.assertGreater(len(a),sr*3)
        self.assertNotEqual(v.cache_key('test',1,'her'),v.cache_key('test',1,'him'))
        with self.assertRaises(ValueError): v.synth('test',voice='retired')
        with patch.object(v,'kokoro') as k:
            k.return_value.create.return_value=(__import__('numpy').ones(2400,dtype='float32')*.1,24000)
            v.synth('test'); self.assertEqual(k.return_value.create.call_args.kwargs['voice'],'af_heart')
        import numpy as np, natural
        with patch.object(natural,'synth',return_value=(np.ones(2400,dtype=np.float32)*.1,24000)) as synth:
            v.synth('test',voice='her');v.synth('test',voice='him')
            self.assertEqual([x.args[1] for x in synth.call_args_list],['her','him'])
    @unittest.skipUnless(__import__('importlib').util.find_spec('numpy'),'numpy unavailable')
    def test_mouth_motion_isolated(self):
        sys.path.insert(0,str(s.ROOT/'tools/hf'))
        import numpy as np
        from speech_motion import speaker_envelopes
        a=np.r_[np.ones(24000)*.1,np.zeros(24000),np.ones(24000)*.1]
        env=speaker_envelopes(a,[(0,1),(1,2),(2,3)],['her',None,'him'],30,24000)
        self.assertGreater(env['her'][15],.3);self.assertEqual(env['him'][15],0)
        self.assertLess(env['her'][29],.01)
        self.assertEqual(env['her'][45],0);self.assertEqual(env['him'][45],0)
        self.assertGreater(env['him'][75],.3);self.assertEqual(env['her'][75],0)
    @unittest.skipUnless(__import__('importlib').util.find_spec('numpy') and __import__('importlib').util.find_spec('soundfile'),'voice dependencies unavailable')
    def test_voice_selection_and_cache(self):
        sys.path.insert(0,str(s.ROOT/'tools/hf'))
        import voice as v
        import numpy as np
        with tempfile.TemporaryDirectory() as d, patch.object(v,'synth',return_value=np.ones(2400,dtype=np.float32)*.1) as synth:
            v.narrate(['Test sentence.'],d,voice='her')
            v.narrate(['Test sentence.'],d,voice='him')
            v.narrate(['Test sentence.'],d,voice='her')
            self.assertEqual([x.kwargs['voice'] for x in synth.call_args_list],['her','him'])
            self.assertEqual(len(list(Path(d).glob('*.npy'))),2)
if __name__=='__main__': unittest.main()

