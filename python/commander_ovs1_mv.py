# coding: utf-8

'''
    OVS1文件转移专用
'''

import sys
import os
import json
import shutil
import core.old_commander_common as common

if __name__ == '__main__':
    inputDirPath = sys.argv[1]
    outputDirPath = sys.argv[2]
    localProduceDir = sys.argv[3]
    if not os.path.exists(inputDirPath):
        raise OSError('资源目录不存在')

    baseName = os.path.basename(inputDirPath)
    parentName = baseName[0:17]
    date = baseName[5:13]
    srcDir = localProduceDir + '/' + date + '/' + parentName + '/' + baseName
    dstDir = outputDirPath + '/' + date + '/' + parentName + '/'
    if not os.path.exists(dstDir):
        os.makedirs(dstDir)
    scripts = ['chmod -Rf 777 {} && mv {} {}'.format(srcDir, srcDir, dstDir)]
    if outputDirPath == localProduceDir:
        scripts = ['echo "Do nothing"']
    tempFiles = []
    execInfo = common.ExecInfo(
        scripts, tempFiles, dstDir + '/' + baseName
    )
    print json.dumps(execInfo.__dict__, indent=4)
