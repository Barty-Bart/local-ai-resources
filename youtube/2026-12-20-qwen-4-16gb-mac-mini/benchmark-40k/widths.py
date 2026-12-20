# Compatibility experiment. Functions only. Original source files were left intact.
def project(config):
 q=config['quantization']
 sections={k:v for k,v in q.items() if '.switch_mlp.'in k}
 assert len(sections)==120
 for layer in range(40):
  for name in ('up_proj','gate_proj','down_proj'):
   item=q[f'model.layers.{layer}.mlp.switch_mlp.{name}']
   assert item==dict(mode='affine',bits=5 if name=='down_proj' else 4,group_size=64)
 return q['model.layers.0.mlp.switch_mlp.down_proj']['bits']

def modify(b,which,bits):
 assert bits==5
 target='"bits": '+('self.bits'if which=='pooled'else'pooled.bits')
 assert b.count(target)==1
 b=b.replace(target,'"bits": ('+str(bits)+' if name == "down_proj" else '+target.split(': ')[1]+')')
 if which=='pooled':
  assert b.count('bits=self.bits')==2
  assert b.count('t.get("down_proj.global_scale"))')==2
  b=b.replace('def _qmm(self, x, w, s, bi, gs=None):','def _qmm(self, x, w, s, bi, gs=None, down=False):')
  b=b.replace('t.get("down_proj.global_scale"))','t.get("down_proj.global_scale"), down=True)')
  b=b.replace('bits=self.bits','bits=('+str(bits)+' if down else self.bits)')
 compile(b,which+'.py','exec')
 return b
