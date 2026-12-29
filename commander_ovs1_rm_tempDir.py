# coding: utf-8

'''
    删除ovs1 的'match','strip_temp','xml' 目录
'''

import sys
import os
import json
import core.old_commander_common as common

if __name__ == '__main__':
    inputDirPath = sys.argv[1]
    outputDirPath = sys.argv[2]
    localProduceDir = sys.argv[3]

    baseName = os.path.basename(inputDirPath)
    parentName = baseName[0:17]
    date = baseName[5:13]

    rmParentPath = localProduceDir + '/' + date + '/' + parentName + '/' + baseName
    rmDirs=['match','strip_temp','xml']
    rmDirArr = []
    for rmDir in rmDirs:
        rmDirArr.append(rmParentPath + '/' + rmDir)
    
    rmDirsStr = ' '.join(rmDirArr)
    execInfo = common.rmOutput(
        inputDirPath, rmDirsStr
    )
    print json.dumps(execInfo.__dict__, indent=4)
    
      
   
