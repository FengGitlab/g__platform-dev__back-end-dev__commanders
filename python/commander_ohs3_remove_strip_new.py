# coding: utf-8

'''
    三期高光谱星指令生成器-去条纹
'''

import sys
import os
import json
import core.old_commander_ohs3_new as commander

if __name__ == '__main__':
    inputDirPath = sys.argv[1]
    outputDirPath = sys.argv[2]
    localProduceDir = sys.argv[3]
    if not os.path.exists(inputDirPath):
        raise OSError('资源目录不存在')

    baseName = os.path.basename(inputDirPath)
    date = baseName[5:13]
    execInfo = commander.removeStrip(
        inputDirPath, localProduceDir + '/' + date + '/' + baseName
    )
    print json.dumps(execInfo.__dict__, indent=4)