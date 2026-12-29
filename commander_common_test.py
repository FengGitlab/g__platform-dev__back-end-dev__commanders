# coding: utf-8

'''
    meta.xml文件修改命令执行脚本
'''

import sys
import os
import json
import core.old_commander_common as common
import io

from os import walk




if __name__ == '__main__':

    inputDirPath = sys.argv[1]
    outputDirPath = sys.argv[2]
    if not os.path.exists(inputDirPath):
        raise OSError('资源目录不存在')
    baseName = os.path.basename(inputDirPath)
    date = baseName[5:13]
    dstDir = outputDirPath + '/' + date + '/' + baseName
    tempFiles = []
    scripts = []
    scripts = ["python /mnt/ground_system/commanders/python/commander_common_test_subit.py {0} {1}".format(inputDirPath,outputDirPath)]
    execInfo = common.ExecInfo(
        scripts, tempFiles, dstDir
    )
    print json.dumps(execInfo.__dict__, indent=4)


