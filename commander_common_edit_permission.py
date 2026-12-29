# coding: utf-8

'''
    meta.xml文件修改命令执行脚本
'''


import os
import json
import core.old_commander_common as common
import io
import sys

if __name__ == '__main__':
    inputDirPath = sys.argv[1]
    outputDirPath = sys.argv[2]
    localProduceDir = sys.argv[3]
    
    baseName = os.path.basename(inputDirPath)
    date = baseName[5:13]
    dataDir = localProduceDir + '/' + date + '/' + baseName
    sourceDirPath =  dataDir = localProduceDir + '/' + date + '/' + baseName
    l1bDir = '{}/{}_L1B'.format(dataDir, baseName)
    if  os.path.exists(l1bDir):
        # 包含L1B的就只设置L1B目录，否则设置整个路径
        dataDir = l1bDir
    execInfo = common.change_permissions_recursive(sourceDirPath,dataDir,0o777)
    print json.dumps(execInfo.__dict__, indent=4)



