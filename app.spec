from kivy_deps import sdl2, glew

a = Analysis(['main.py'])
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, a.binaries, a.datas,
          *[Tree(p) for p in (sdl2.dep_bins + glew.dep_bins)],
          name='MyApp', console=False)
