# coding: utf-8

'''
    紧急转移专用
'''

import sys
import os
import json
import shutil
import core.old_commander_common as common

finalDir = '/sg_no_check/00output-yj'

if __name__ == '__main__':
    inputDirPath = sys.argv[1]
    outputDirPath = sys.argv[2]
    if not os.path.exists(inputDirPath):
        raise OSError('资源目录不存在')

    baseName = os.path.basename(inputDirPath)
    date = baseName[5:13]
    srcDir = outputDirPath + '/' + date + '/' + baseName
    dstDir = finalDir + '/' + date
    if not os.path.exists(dstDir):
        os.makedirs(dstDir)
    scripts = ['mv {} {}'.format(srcDir, dstDir)]
    tempFiles = []
    execInfo = common.ExecInfo(
        scripts, tempFiles, dstDir + '/' + baseName
    )
    print json.dumps(execInfo.__dict__, indent=4)
