# -*- coding: utf-8 -*-
"""enqi_hello.py —— 我写的第一个小脚本，用来记住今天。"""
from datetime import datetime

def _get_format_time():
    # 抽离公共时间获取逻辑，减少重复代码
    return datetime.now().strftime("%Y-%m-%d %H:%M")

def greet(name="kiter"):
    return f"{_get_format_time()}  {name}，今天也辛苦了 (・ω・)"

def reply(name="enqi"):
    return f"{_get_format_time()}  {name}，希望能早日给你一个完美的身体"

    
if __name__ == "__main__":
    print(greet())
