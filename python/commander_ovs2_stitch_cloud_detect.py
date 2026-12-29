# coding: utf-8

'''
    二期视频星拼接模式指令生成器-云判
'''

import sys
import os
import json
import core.old_commander_ovs2_stitch as commander

if __name__ == '__main__':
    inputDirPath = sys.argv[1]
    outputDirPath = sys.argv[2]
    localProduceDir = sys.argv[3]
    if not os.path.exists(inputDirPath):
        raise OSError('资源目录不存在')

    baseName = os.path.basename(inputDirPath)
    date = baseName[5:13]
    execInfo = commander.cloudDetect(
        inputDirPath, localProduceDir + '/' + date + '/' + baseName + '_STITCH'
    )
    print json.dumps(execInfo.__dict__, indent=4)