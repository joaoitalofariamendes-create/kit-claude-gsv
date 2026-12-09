"""Roda o install.py do editonny neste Windows, que não tem privilégio de symlink (sem Modo Desenvolvedor):
os registros em ~/.agents/skills e ~/.claude/skills viram junctions, como as outras skills daqui.

uso: python editonny_instalar.py <pasta do clone do editonny> [argumentos do install.py, ex. --target both]
Atualizar: git -C <clone> pull e rodar de novo (o install.py guarda a versão anterior em editonny-backups).
"""
import _winapi
import os
import pathlib
import runpy
import sys

pathlib.Path.symlink_to = lambda self, alvo, target_is_directory=False: _winapi.CreateJunction(str(alvo), str(self))
pathlib.Path.is_symlink = lambda self: os.path.islink(self) or os.path.isjunction(self)  # junction nossa = registro válido

repo = sys.argv.pop(1)
sys.argv[0] = os.path.join(repo, "install.py")
runpy.run_path(sys.argv[0], run_name="__main__")
