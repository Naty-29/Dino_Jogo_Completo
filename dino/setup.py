import cx_Freeze

executables = [cx_Freeze.Executable('dino.py')]

cx_Freeze.setup(
    name="jogo do dino",
    options={'build_exe': {'packages':['pygame'],
                           'include_files':['imagens', 'sounds']}},

    executables = executables
    
)