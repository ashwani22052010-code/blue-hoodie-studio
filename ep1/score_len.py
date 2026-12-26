"""frames of each piece of the opening, title included, in order"""
import os,sys,importlib.util; H=os.path.dirname(os.path.abspath(__file__)); sp=importlib.util.spec_from_file_location('open_score',H+'/../demo/score.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
from shots import START
def opening(): return [min(round(b*24),round(START*24))-round(a*24) for n,(a,b) in m.S.items()]
