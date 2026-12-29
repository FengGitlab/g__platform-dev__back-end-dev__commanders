# coding: utf-8

'''
    一期视频星凝视拍摄模式指令生成器-L1生产
'''

import sys
import os
import json
import core.old_commander_ovs1_video as commander
import config.config_temp as config_temp

if __name__ == '__main__':
    inputDirPath = sys.argv[1]
    outputDirPath = sys.argv[2]
    if not os.path.exists(inputDirPath):
        raise OSError('资源目录不存在')
    if config_temp.loca_dir:
        outputDirPath = config_temp.loca_dir

    baseName = os.path.basename(inputDirPath)
    parentName = baseName[0:17]
    date = baseName[5:13]
    execInfo = commander.l1bProduce(
        inputDirPath, outputDirPath + '/' + date + '/' + parentName + '/' + baseName
    )
    print json.dumps(execInfo.__dict__, indent=4)