'''
Author: Qiang Fu
Date: 2024-08-14 10:40:13
LastEditors: Please set LastEditors
LastEditTime: 2024-08-14 11:18:50
Description: 
'''
# -*- coding: utf-8 -*-
import os
import sys
import json
from core.sat_height_monitor import sys_command
from core.old_commander_common import ExecInfo


if __name__ == '__main__':
    
    inputDirPath = sys.argv[1]
    outputDirPath = sys.argv[2]
    localProduceDir = sys.argv[3]

    [alt, diff] = sys_command(data=inputDirPath)
    
    scripts = []
    scripts.append("'echo xxx" )
    tempFiles = []   
    execInfo= ExecInfo(scripts, tempFiles, inputDirPath)
    print(json.dumps(execInfo.__dict__, indent=4))