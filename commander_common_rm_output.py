# coding: utf-8

'''
    删除输出目录
'''

import sys
import os
import json
import core.old_commander_common as commander

if __name__ == '__main__':
    inputDirPath = sys.argv[1]
    outputDirPath = sys.argv[2]
    localProduceDir = sys.argv[3]
    
    baseName = os.path.basename(inputDirPath)
    date = baseName[5:13]
    execInfo = commander.rmOutput(
        inputDirPath, localProduceDir + '/' + date + '/' + baseName
    )
    print json.dumps(execInfo.__dict__, indent=4)
